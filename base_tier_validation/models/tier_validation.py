# Copyright 2017-19 ForgeFlow S.L. (https://www.forgeflow.com)
# Copyright 2024 Moduon Team (https://www.moduon.team)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import logging
from ast import literal_eval

from lxml import etree
from psycopg2.extensions import AsIs

from odoo import api, fields, models
from odoo.api import NewId
from odoo.exceptions import ValidationError
from odoo.fields import Domain
from odoo.tools import SQL
from odoo.tools.misc import frozendict

_logger = logging.getLogger(__name__)

BASE_EXCEPTION_FIELDS = [
    "message_follower_ids",
    "access_token",
    "message_main_attachment_id",
]


class TierValidation(models.AbstractModel):
    _name = "tier.validation"
    _description = "Tier Validation (abstract)"

    _tier_validation_buttons_xpath = "/form/header/button[last()]"
    _tier_validation_manual_config = True
    _tier_validation_state_field_is_computed = False
    _tier_validation_company_field = "company_id"

    _state_field = "state"
    _state_from = ["draft"]
    _state_to = ["confirmed"]
    _cancel_state = "cancel"

    review_ids = fields.One2many(
        comodel_name="tier.review",
        inverse_name="res_id",
        string="Validations",
        domain=lambda self: [("model", "=", self._name)],
        bypass_search_access=True,
    )
    to_validate_message = fields.Html(compute="_compute_to_validate_message")
    validated_message = fields.Html(compute="_compute_validated_message")
    need_validation = fields.Boolean(compute="_compute_need_validation")
    rejected_message = fields.Html(compute="_compute_rejected_message")
    validation_status = fields.Selection(
        selection=[
            ("no", "Without validation"),
            ("waiting", "Waiting"),
            ("pending", "Pending"),
            ("rejected", "Rejected"),
            ("validated", "Validated"),
        ],
        default="no",
        compute="_compute_validation_status",
        store=True,
    )
    reviewer_ids = fields.Many2many(
        string="Reviewers",
        comodel_name="res.users",
        compute="_compute_reviewer_ids",
        search="_search_reviewer_ids",
    )
    can_review = fields.Boolean(
        compute="_compute_can_review", search="_search_can_review"
    )
    has_comment = fields.Boolean(
        compute="_compute_has_comment",
        help="If set, Allow the reviewer to leave a comment on the review.",
    )
    next_review = fields.Char(compute="_compute_next_review")
    hide_reviews = fields.Boolean(compute="_compute_hide_reviews")

    @api.depends_context("uid")
    @api.depends(
        "review_ids.has_comment", "review_ids.reviewer_ids", "review_ids.status"
    )
    def _compute_has_comment(self):
        for rec in self:
            has_comment = rec.review_ids.filtered(
                lambda r: (
                    r.status in ("waiting", "pending")
                    and self.env.user in r.reviewer_ids
                )
            ).mapped("has_comment")
            rec.has_comment = True in has_comment

    def _get_sequences_to_approve(self, user):
        all_reviews = self.review_ids.filtered(
            lambda r: r.status in ("waiting", "pending")
        )
        my_reviews = all_reviews.filtered(lambda r: user in r.reviewer_ids)
        # Include all my_reviews with approve_sequence = False
        sequences = my_reviews.filtered(lambda r: not r.approve_sequence).mapped(
            "sequence"
        )
        # Include only my_reviews with approve_sequence = True
        approve_sequences = my_reviews.filtered("approve_sequence").mapped("sequence")
        if approve_sequences:
            my_sequence = min(approve_sequences)
            min_sequence = min(all_reviews.mapped("sequence"))
            if my_sequence <= min_sequence:
                sequences.append(my_sequence)
        return sequences

    @api.depends_context("uid")
    @api.depends(
        "review_ids.approve_sequence",
        "review_ids.reviewer_ids",
        "review_ids.sequence",
        "review_ids.status",
    )
    def _compute_can_review(self):
        # ``_get_sequences_to_approve`` filters ``review_ids`` and then reads
        # ``reviewer_ids`` on what is left. ``filtered`` returns a recordset
        # whose prefetch set is narrowed to the records it kept, so that read
        # is issued one document at a time -- one query per pending review,
        # every time the systray recounts. Read the relation once, for the
        # whole batch, before the loop narrows anything.
        self.review_ids.mapped("reviewer_ids")
        for rec in self:
            rec.can_review = rec._get_sequences_to_approve(self.env.user)

    @api.model
    def _search_can_review(self, operator, value):
        domain = Domain(
            "review_ids",
            "any",
            [
                ("reviewer_ids", "=", self.env.user.id),
                ("status", "in", ["pending", "waiting"]),
                ("can_review", "=", True),
            ],
        ) & Domain("validation_status", "!=", "rejected")
        res_ids = (
            self.with_context(active_test=False)
            .search(domain)
            .filtered("can_review")
            .ids
        )
        return Domain("id", "in", res_ids)

    @api.depends("review_ids", "review_ids.reviewer_ids", "review_ids.status")
    def _compute_reviewer_ids(self):
        for rec in self:
            rec.reviewer_ids = rec.review_ids.filtered(
                lambda r: r.status in ("waiting", "pending")
            ).mapped("reviewer_ids")

    @api.model
    def _search_reviewer_ids(self, operator, value):
        model_operator = "in"
        # For `reviewer_ids = False`, this search method must return records
        # that have not started a validation process. We do that by searching
        # for existing reviews and then returning records whose ids are not in
        # those review `res_id`s. In Odoo 19, the ORM normalizes this domain
        # before it reaches the custom search method as `reviewer_ids in [False]`.
        search_without_validation = operator == "=" and value in ("[]", False)
        if operator == "in":
            try:
                values = list(value)
            except TypeError:
                values = []
            search_without_validation = values == [False]
        if search_without_validation:
            # Search for records that have not yet been through a validation
            # process.
            operator, value = "!=", False
            model_operator = "not in"
        reviews_query = self.env["tier.review"]._search(
            Domain("model", "=", self._name)
            & Domain("reviewer_ids", operator, value)
            & Domain("can_review", "=", True)
        )
        return Domain(
            "id", model_operator, reviews_query.subselect(SQL("DISTINCT res_id"))
        )

    def _get_to_validate_message_name(self):
        return self._description

    def _get_to_validate_message(self):
        """Build the contextual "needs to be validated" banner body.

        When at least one review has reached ``pending`` and carries a
        ``todo_by`` label (i.e. the assignee is known -- a user, a group
        or a field-based reviewer), surface it inline so the reader can
        see at a glance *who* is expected to act next, not just *that*
        action is needed.

        Falls back to the model-name phrasing -- "This Sale Order needs
        to be validated" -- when no pending review is available yet
        (defensive: e.g. the ``waiting`` edge state, or downstream code
        that calls this on a fresh record).
        """
        icon = '<i class="oi oi-lg" data-icon="info"></i>'
        pending = self.review_ids.filtered(lambda r: r.status == "pending")[:1]
        if pending and pending.todo_by:
            return self.env._(
                "%(icon)s Pending validation by %(todo_by)s",
                icon=icon,
                todo_by=pending.todo_by,
            )
        return self.env._(
            "%(icon)s This %(model_name)s needs to be validated",
            icon=icon,
            model_name=self._get_to_validate_message_name(),
        )

    def _get_validated_message(self):
        msg = f"""<i class="oi" data-icon="check"></i> {
            self.env._("Operation has been <b>validated</b>!")
        }"""
        return self.validation_status == "validated" and msg or ""

    def _get_rejected_message(self):
        msg = f"""<i class="oi" data-icon="close"></i> {
            self.env._("Operation has been <b>rejected</b>.")
        }"""
        return self.validation_status == "rejected" and msg or ""

    @api.depends("validation_status", "review_ids.status", "review_ids.todo_by")
    def _compute_to_validate_message(self):
        for rec in self:
            rec.to_validate_message = rec._get_to_validate_message()

    def _validated_states(self):
        """Override for different validation policy."""
        return ["approved"]

    @api.depends("validation_status")
    def _compute_validated_message(self):
        for rec in self:
            rec.validated_message = rec._get_validated_message()

    def _rejected_states(self):
        """Override for different rejected policy."""
        return ["rejected"]

    @api.depends("validation_status")
    def _compute_rejected_message(self):
        for rec in self:
            rec.rejected_message = rec._get_rejected_message()

    @api.depends("review_ids", "review_ids.status")
    def _compute_validation_status(self):
        validated_states = self._validated_states()
        rejected_states = self._rejected_states()
        for item in self:
            reviews = item.review_ids
            any_rejected = any(reviews.filtered(lambda x: x.status in rejected_states))
            any_pending = any(reviews.filtered(lambda x: x.status == "pending"))
            any_waiting = any(item.review_ids.filtered(lambda x: x.status == "waiting"))
            if reviews and all(x.status in validated_states for x in reviews):
                item.validation_status = "validated"
            elif any_rejected:
                item.validation_status = "rejected"
            elif any_pending:
                item.validation_status = "pending"
            elif any_waiting:
                item.validation_status = "waiting"
            else:
                item.validation_status = "no"

    def _compute_next_review(self):
        for rec in self:
            review = rec.review_ids.sorted("sequence").filtered(
                lambda x: x.status == "pending"
            )[:1]
            rec.next_review = self.env._("Next: %s", review.name) if review else False

    def _compute_hide_reviews(self):
        for rec in self:
            rec.hide_reviews = rec[self._state_field] not in self._state_from

    def _compute_need_validation(self):
        for rec in self:
            if isinstance(rec.id, NewId):
                rec.need_validation = False
                continue
            tiers = (
                self.env["tier.definition"]
                .with_context(active_test=True)
                .search(
                    Domain("model", "=", self._name)
                    & Domain("company_id", "in", [False] + rec._get_company().ids)
                )
            )
            valid_tiers = any(rec.evaluate_tier(tier) for tier in tiers)
            rec.need_validation = (
                not rec.review_ids and valid_tiers and rec._check_state_from_condition()
            )

    def evaluate_tier(self, tier):
        if tier.definition_domain:
            domain = literal_eval(tier.definition_domain)
            return self.filtered_domain(domain)
        else:
            return self

    def _get_exception_fields(self, extra_domain=None):
        """Return Tier Validation Exception field names that matchs custom domain."""
        domain = (
            Domain("model_name", "=", self._name)
            & Domain("company_id", "in", [False] + self._get_company().ids)
            & (
                Domain("group_ids.all_user_ids", "in", self.env.user.ids)
                | Domain("group_ids", "=", False)
            )
        )
        if extra_domain:
            domain &= Domain(extra_domain)
        return (
            self.env["tier.validation.exception"]
            .sudo()
            .with_context(active_test=True)
            .search(domain)
            .mapped("field_ids.name")
        )

    @api.model
    def _get_validation_exceptions(self, extra_domain=None, add_base_exceptions=True):
        """Return Tier Validation Exception field names that matchs custom domain."""
        exception_fields = self._get_exception_fields(extra_domain=extra_domain)
        if add_base_exceptions:
            exception_fields += BASE_EXCEPTION_FIELDS
        return list(set(exception_fields))

    @api.model
    def _get_all_validation_exceptions(self):
        """Extend for more field exceptions to be written when on the entire
        validation process."""
        return self._get_validation_exceptions()

    @api.model
    def _get_under_validation_exceptions(self):
        """Extend for more field exceptions to be written under validation."""
        return self._get_validation_exceptions(
            extra_domain=Domain("allowed_to_write_under_validation", "=", True)
        )

    @api.model
    def _get_after_validation_exceptions(self):
        """Extend for more field exceptions to be written after validation."""
        return self._get_validation_exceptions(
            extra_domain=Domain("allowed_to_write_after_validation", "=", True)
        )

    def _check_allow_write_under_validation(self, vals):
        """Allow to add exceptions for fields that are allowed to be written
        or for reviewers for all fields, even when the record is under
        validation."""
        if (
            all(self.review_ids.mapped("definition_id.allow_write_for_reviewer"))
            and self.env.user in self.reviewer_ids
        ):
            return True
        exceptions = self._get_under_validation_exceptions()
        for val in vals:
            if val not in exceptions:
                return False
        return True

    def _check_allow_write_after_validation(self, vals):
        """Allow to add exceptions for fields that are allowed to be written
        even when the record is after validation."""
        exceptions = self._get_after_validation_exceptions()
        for val in vals:
            if val not in exceptions:
                return False
        return True

    def _get_fields_to_write_validation(self, vals, records_exception_function):
        """Not allowed fields to write when validation depending
        on the given function."""
        exceptions = records_exception_function()
        not_allowed_fields = []
        for val in vals:
            if val not in exceptions:
                not_allowed_fields.append(val)

        not_allowed_field_names, allowed_field_names = [], []
        for fld_name, fld_data in self.fields_get(
            not_allowed_fields + exceptions
        ).items():
            if fld_name in not_allowed_fields:
                not_allowed_field_names.append(fld_data["string"])
            else:
                allowed_field_names.append(fld_data["string"])
        return allowed_field_names, not_allowed_field_names

    def _check_tier_state_transition(self, vals):
        """
        Check we are in origin state and not destination state
        """
        self.ensure_one()
        return getattr(self, self._state_field) in self._state_from and vals.get(
            self._state_field
        ) not in (self._state_to + [self._cancel_state])

    def write(self, vals):
        self._tier_validation_check_state_on_write(vals)
        self._tier_validation_check_write_allowed(vals)
        self._tier_validation_check_write_remove_reviews(vals)
        return super().write(vals)

    def _write_multi(self, vals_list):
        for rec, vals in zip(self, vals_list, strict=False):
            if rec._tier_validation_state_field_is_computed:
                rec._tier_validation_check_state_on_write(vals)
                rec._tier_validation_check_write_remove_reviews(vals)
        return super()._write_multi(vals_list)

    def _tier_validation_get_current_state_value(self):
        """Get the current value from the cache or the database.

        If the field is set in a computed method, the value in the cache will
        already be the updated value, so we need to revert to the raw data.
        """
        self.ensure_one()
        if self._tier_validation_state_field_is_computed and isinstance(self.id, int):
            self.env.cr.execute(
                SQL(
                    "select %(field)s from %(table)s where id = %(res_id)s",
                    field=AsIs(self._state_field),
                    table=AsIs(self._table),
                    res_id=self.id,
                )
            )
            rows = self.env.cr.fetchall()
            if rows:
                return rows[0][0]
        return self[self._state_field]

    def _tier_validation_check_state_on_write(self, vals):
        for rec in self:
            if rec._check_state_conditions(vals):
                if rec.need_validation:
                    # try to validate operation
                    reviews = rec.request_validation()
                    rec._validate_tier(reviews)
                    if rec.validation_status != "validated":
                        pending_reviews = reviews.filtered(
                            lambda r: r.status == "pending"
                        ).mapped("name")
                        raise ValidationError(
                            self.env._(
                                "This action needs to be validated for at least "
                                "one record. Reviews pending:\n - %s "
                                "\nPlease request a validation.",
                                "\n - ".join(pending_reviews),
                            )
                        )
                if rec.review_ids and rec.validation_status != "validated":
                    raise ValidationError(
                        self.env._(
                            "A validation process is still open for at least "
                            "one record."
                        )
                    )

    def _tier_validation_check_write_allowed(self, vals):
        for rec in self:
            # Write under validation
            if (
                rec.review_ids
                and rec._check_tier_state_transition(vals)
                and not rec._check_allow_write_under_validation(vals)
                and not rec.env.context.get("skip_validation_check")
            ):
                (
                    allowed_fields,
                    not_allowed_fields,
                ) = rec._get_fields_to_write_validation(
                    vals, rec._get_under_validation_exceptions
                )
                not_allowed_fields_str = "\n- ".join(not_allowed_fields)
                allowed_fields_str = "\n- ".join(allowed_fields)
                raise ValidationError(
                    self.env._(
                        "You are not allowed to write those fields under validation.\n"
                        "- %(not_allowed_fields_str)s\n\n"
                        "Only those fields can be modified:\n- %(allowed_fields_str)s",
                        not_allowed_fields_str=not_allowed_fields_str,
                        allowed_fields_str=allowed_fields_str,
                    )
                )

            # Write after validation. Check only if Tier Validation Exception is created
            if (
                rec._get_validation_exceptions(add_base_exceptions=False)
                and rec.validation_status == "validated"
                and rec._tier_validation_get_current_state_value()
                in (self._state_to + [self._cancel_state])
                and not rec._check_allow_write_after_validation(vals)
                and not rec.env.context.get("skip_validation_check")
            ):
                (
                    allowed_fields,
                    not_allowed_fields,
                ) = rec._get_fields_to_write_validation(
                    vals, rec._get_after_validation_exceptions
                )
                not_allowed_fields_str = "\n- ".join(not_allowed_fields)
                allowed_fields_str = "\n- ".join(allowed_fields)
                raise ValidationError(
                    self.env._(
                        "You are not allowed to write those fields after validation.\n"
                        "- %(not_allowed_fields_str)s\n\n"
                        "Only those fields can be modified:\n- %(allowed_fields_str)s",
                        not_allowed_fields_str=not_allowed_fields_str,
                        allowed_fields_str=allowed_fields_str,
                    )
                )

    def _tier_validation_check_write_remove_reviews(self, vals):
        for rec in self:
            if rec._allow_to_remove_reviews(vals):
                if rec.review_ids.filtered(
                    lambda r: r.status in ("waiting", "pending")
                ):
                    rec._update_counter({"review_deleted": True})
                rec.mapped("review_ids").unlink()

    def _allow_to_remove_reviews(self, values):
        """Method for deciding whether the elimination of revisions is necessary."""
        self.ensure_one()
        state_to = values.get(self._state_field)
        if not state_to:
            return False
        state_from = self._tier_validation_get_current_state_value()
        # If you change to _cancel_state
        if state_to in (self._cancel_state):
            return True
        # If it is changed to _state_from and it was not in _state_from
        return state_to in self._state_from and state_from not in self._state_from

    def _check_state_from_condition(self):
        return self.env.context.get("skip_check_state_condition") or (
            self._state_field in self._fields
            and self._tier_validation_get_current_state_value() in self._state_from
        )

    def _check_state_conditions(self, vals):
        self.ensure_one()
        return (
            self._check_state_from_condition()
            and vals.get(self._state_field) in self._state_to
        )

    def _validate_tier(self, tiers=False):
        self.ensure_one()
        tier_reviews = tiers or self.review_ids
        waiting_reviews = tier_reviews.filtered(
            lambda r: (
                r.status == "waiting"
                or r.approve_sequence_bypass
                and self.env.user in r.reviewer_ids
            )
        )
        if waiting_reviews:
            waiting_reviews.write(
                {
                    "status": "pending",
                }
            )

        # Only approve consecutive pending reviews (by sequence) for the
        # current user. Stop at the first review not assigned to the user,
        # so intermediate reviewers are not skipped.
        sorted_pending = tier_reviews.filtered(lambda r: r.status == "pending").sorted(
            "sequence"
        )
        user_reviews = self.env["tier.review"]
        for review in sorted_pending:
            if self.env.user in review.reviewer_ids:
                user_reviews |= review
            else:
                break

        user_reviews.write(
            {
                "status": "approved",
                "done_by": self.env.user.id,
                "reviewed_date": fields.Datetime.now(),
            }
        )
        reviews_to_notify = user_reviews.filtered(
            lambda r: r.definition_id.notify_on_accepted
        )
        # We need to notify all pending users if there is approve sequence
        if tier_reviews and any(review.approve_sequence for review in tier_reviews):
            reviews_to_notify = self.review_ids.filtered(
                lambda r: (
                    r.status in ("waiting", "pending")
                    and r.definition_id.notify_on_accepted
                )
            )
            # If there are approve sequence, only the following should be
            # considered to notify
            if reviews_to_notify and any(
                review.approve_sequence for review in reviews_to_notify
            ):
                reviews_to_notify = reviews_to_notify.filtered(
                    lambda x: x.approve_sequence
                )[0]
        if reviews_to_notify:
            self._subscribe_reviewers(
                reviews_to_notify.mapped("reviewer_ids").mapped("partner_id").ids,
                self._get_accepted_notification_subtype(),
            )
            for review in reviews_to_notify:
                rec = self.env[review.model].browse(review.res_id)
                rec._notify_accepted_reviews()

    def _subscribe_reviewers(self, partner_ids, subtype_xmlid):
        """Subscribe the partners to a tier validation subtype.

        With ``subtype_ids``, ``message_subscribe`` replaces the subtypes of
        the partners who already follow the record, which would unsubscribe
        them from its discussion. Keep the subtypes they already follow.
        """
        if not hasattr(self, "message_subscribe"):
            return
        subtype = self.env.ref(subtype_xmlid)
        for rec in self:
            for partner_id in partner_ids:
                follower = rec.message_follower_ids.filtered(
                    lambda f, p=partner_id: f.partner_id.id == p
                )
                rec.message_subscribe(
                    partner_ids=[partner_id],
                    subtype_ids=(follower.subtype_ids | subtype).ids,
                )

    def _get_requested_notification_subtype(self):
        return "base_tier_validation.mt_tier_validation_requested"

    def _get_accepted_notification_subtype(self):
        return "base_tier_validation.mt_tier_validation_accepted"

    def _get_rejected_notification_subtype(self):
        return "base_tier_validation.mt_tier_validation_rejected"

    def _get_restarted_notification_subtype(self):
        return "base_tier_validation.mt_tier_validation_restarted"

    def _notify_accepted_reviews(self):
        post = "message_post"
        if hasattr(self, post):
            # Notify state change
            getattr(self.sudo(), post)(
                subtype_xmlid=self._get_accepted_notification_subtype(),
                body=self._notify_accepted_reviews_body(),
            )

    def _notify_accepted_reviews_body(self):
        has_comment = self.review_ids.filtered(
            lambda r: (self.env.user in r.reviewer_ids) and r.comment
        )
        if has_comment:
            comment = has_comment.mapped("comment")[0]
            return self.env._("A review was accepted. (%s)", comment)
        return self.env._("A review was accepted")

    def _add_comment(self, validate_reject, reviews):
        wizard = self.env.ref("base_tier_validation.view_comment_wizard")
        return {
            "name": self.env._("Comment"),
            "type": "ir.actions.act_window",
            "view_mode": "form",
            "res_model": "comment.wizard",
            "views": [(wizard.id, "form")],
            "view_id": wizard.id,
            "target": "new",
            "context": {
                "default_res_id": self.id,
                "default_res_model": self._name,
                "default_review_ids": reviews.ids,
                "default_validate_reject": validate_reject,
            },
        }

    def validate_tier(self):
        self.ensure_one()
        sequences = self._get_sequences_to_approve(self.env.user)
        reviews = self.review_ids.filtered(
            lambda x: x.sequence in sequences or x.approve_sequence_bypass
        )
        if self.has_comment:
            user_reviews = reviews.filtered(
                lambda r: (
                    (
                        r.status == "pending"
                        or (r.approve_sequence_bypass and r.status != "approved")
                    )
                    and (self.env.user in r.reviewer_ids)
                )
            )
            action = self._add_comment("validate", user_reviews)
            action["context"]["default_comment"] = (
                user_reviews[:1].definition_id.comment_approve_default or ""
            )
            return action
        self._validate_tier(reviews)
        self._update_counter({"review_deleted": True})

    def reject_tier(self):
        self.ensure_one()
        sequences = self._get_sequences_to_approve(self.env.user)
        reviews = self.review_ids.filtered(lambda x: x.sequence in sequences)
        if self.has_comment:
            return self._add_comment("reject", reviews)
        self._rejected_tier(reviews)
        self._update_counter({"review_deleted": True})

    def _notify_rejected_review_body(self):
        has_comment = self.review_ids.filtered(
            lambda r: (self.env.user in r.reviewer_ids) and r.comment
        )
        if has_comment:
            comment = has_comment.mapped("comment")[0]
            return self.env._(
                "A review was rejected by %(user)s. (%(comment)s)",
                user=self.env.user.name,
                comment=comment,
            )
        return self.env._("A review was rejected by %s.", self.env.user.name)

    def _notify_rejected_review(self):
        post = "message_post"
        if hasattr(self, post):
            # Notify state change
            getattr(self.sudo(), post)(
                subtype_xmlid=self._get_rejected_notification_subtype(),
                body=self._notify_rejected_review_body(),
            )

    def _rejected_tier(self, tiers=False):
        self.ensure_one()
        tier_reviews = tiers or self.review_ids
        user_reviews = tier_reviews.filtered(
            lambda r: (
                r.status in ("waiting", "pending") and self.env.user in r.reviewer_ids
            )
        )
        user_reviews.write(
            {
                "status": "rejected",
                "done_by": self.env.user.id,
                "reviewed_date": fields.Datetime.now(),
            }
        )

        reviews_to_notify = user_reviews.filtered(
            lambda r: r.definition_id.notify_on_rejected
        )
        # We need to notify all pending users if there is approve sequence
        if tier_reviews and any(review.approve_sequence for review in tier_reviews):
            # If there are waiting reviews that should be approved sequentially,
            # they must be marked as canceled
            waiting_reviews = self.review_ids.filtered(
                lambda r: r.status == "waiting" and r.approve_sequence
            )
            if waiting_reviews:
                waiting_reviews.write({"status": "cancel"})
            reviews_to_notify = self.review_ids.filtered(
                lambda r: r.status == "pending" and r.definition_id.notify_on_rejected
            )
            # If there are approve sequence, only the following should be
            # considered to notify
            if reviews_to_notify and any(
                review.approve_sequence for review in reviews_to_notify
            ):
                reviews_to_notify = reviews_to_notify.filtered(
                    lambda x: x.approve_sequence
                )[0]
        if reviews_to_notify:
            self._subscribe_reviewers(
                reviews_to_notify.mapped("reviewer_ids").mapped("partner_id").ids,
                self._get_rejected_notification_subtype(),
            )
            for review in reviews_to_notify:
                rec = self.env[review.model].browse(review.res_id)
                rec._notify_rejected_review()

    def _notify_created_review_body(self):
        return self.env._(
            "A record to be reviewed has been created by %s.",
            self.env.user.name,
        )

    def _notify_requested_review_body(self, tier_reviews=None):
        """Chatter body for a tier reaching ``pending``.

        Sources the requester from the review's ``requested_by`` rather
        than ``env.user`` -- on second-and-later tier promotions
        ``env.user`` is the previous-tier *approver*, which is the wrong
        person to attribute the request to.

        Names the assignee(s) in the body so the recipient sees at a
        glance that the message is meant for them (chatter notifications
        do not render the "Notified to" pill, so the body has to carry
        that information itself). Reuses ``tier.review.todo_by`` so the
        wording is consistent with the Reviews table and handles every
        review type out of the box -- individual user, group, or field.
        """
        if tier_reviews:
            requester = tier_reviews[:1].requested_by or self.env.user
            assignees = ", ".join(
                filter(None, tier_reviews.mapped("todo_by"))
            ) or self.env._("the assigned reviewer")
            return self.env._(
                "Review pending for %(assignees)s, requested by %(requester)s.",
                assignees=assignees,
                requester=requester.display_name,
            )
        return self.env._(
            "A review has been requested by %s.", self.env.user.display_name
        )

    def _notify_review_requested(self, tier_reviews):
        """method to notify when tier validation is created"""
        subscribe = "message_subscribe"
        post = "message_post"
        if hasattr(self, post) and hasattr(self, subscribe):
            for rec in self.sudo():
                users_to_notify = tier_reviews.filtered(
                    lambda r, x=rec: (
                        r.definition_id.notify_on_create and r.res_id == x.id
                    )
                ).mapped("reviewer_ids")
                # Subscribe reviewers and notify
                if len(users_to_notify) > 0:
                    rec._subscribe_reviewers(
                        users_to_notify.mapped("partner_id").ids,
                        self._get_requested_notification_subtype(),
                    )
                    getattr(rec, post)(
                        subtype_xmlid=self._get_requested_notification_subtype(),
                        body=rec._notify_created_review_body(),
                    )

    def _prepare_tier_review_vals(self, definition, sequence):
        return {
            "model": self._name,
            "res_id": self.id,
            "definition_id": definition.id,
            "requested_by": self.env.uid,
            "sequence": sequence,
        }

    @api.model
    def _get_company(self):
        company_id = self.env.company
        if (
            self
            and self._tier_validation_company_field in self.env[self._name]
            and self[self._tier_validation_company_field]
        ):
            company_id = self[self._tier_validation_company_field]
        return company_id

    def request_validation(self):
        td_obj = self.env["tier.definition"]
        tr_obj = self.env["tier.review"]
        vals_list = []
        for rec in self:
            if rec._check_state_from_condition() and rec.need_validation:
                tier_definitions = td_obj.search(
                    Domain("model", "=", self._name)
                    & Domain("company_id", "in", [False] + rec._get_company().ids),
                    order="sequence desc",
                )
                sequence = 0
                for td in tier_definitions:
                    if rec.evaluate_tier(td):
                        sequence += 1
                        vals_list.append(rec._prepare_tier_review_vals(td, sequence))
        created_trs = tr_obj.create(vals_list)
        # ``request_validation`` creates all reviews as ``waiting``. Promote the
        # available one(s) to ``pending`` immediately so the workflow can move
        # forward without an external trigger. Without this, when the user
        # asking for validation is not themself the first reviewer (and no
        # ``notify_on_create`` definition is present), reviews would stay in
        # ``waiting`` indefinitely and no reviewer would be notified.
        created_trs._update_review_status()
        self._warn_reviewers_lacking_access(created_trs)
        # Notify the reviewers, whether or not the requester is one of them.
        if created_trs:
            self._update_counter({"review_created": True})
        self._notify_review_requested(created_trs)
        return created_trs

    def _warn_reviewers_lacking_access(self, reviews):
        """Post a chatter message + server warning if any of the reviewers
        assigned to ``reviews`` cannot read the validated record.

        Without this, a reviewer who cannot see the document makes the
        workflow stall silently: the review exists, but the reviewer can't
        open the document and so can't act on it. The chatter message makes
        the misconfiguration visible to the requester.

        Checked on the record itself, so record rules count as well as
        access rights.
        """
        for rec in self:
            rec_reviews = reviews.filtered(lambda r, rec=rec: r.res_id == rec.id)
            no_access = rec_reviews.reviewer_ids.filtered(
                lambda user, rec=rec: not rec._reviewer_can_read(user)
            )
            if not no_access:
                continue
            _logger.warning(
                "Tier validation requested on %s(%s) but reviewer(s) %s "
                "cannot read it; the workflow will stall until they get "
                "access or are replaced.",
                rec._name,
                rec.id,
                no_access.mapped("login"),
            )
            if hasattr(rec, "message_post"):
                rec.sudo().message_post(
                    body=self.env._(
                        "Tier validation was requested but the following "
                        "reviewer(s) may not be able to read this document "
                        "and so cannot act on it: %(reviewers)s. The "
                        "workflow will remain pending until they get "
                        "access or are replaced.",
                        reviewers=", ".join(no_access.mapped("display_name")),
                    )
                )

    def _reviewer_can_read(self, user):
        """Whether ``user`` can read this record, in any of their companies."""
        self.ensure_one()
        return (
            self.with_context(allowed_company_ids=user.sudo().company_ids.ids)
            .with_user(user)
            .has_access("read")
        )

    def _notify_restarted_review_body(self):
        return self.env._("The review has been reset by %s.", self.env.user.name)

    def _notify_restarted_review(self):
        post = "message_post"
        if hasattr(self, post):
            getattr(self.sudo(), post)(
                subtype_xmlid=self._get_restarted_notification_subtype(),
                body=self._notify_restarted_review_body(),
            )

    def restart_validation(self):
        for rec in self:
            partners_to_notify_ids = False
            if getattr(rec, self._state_field) in self._state_from:
                to_update_counter = (
                    rec.mapped("review_ids").filtered(
                        lambda a: a.status in ("waiting", "pending")
                    )
                    and True
                    or False
                )
                reviews_to_notify = rec.review_ids.filtered(
                    lambda r: r.definition_id.notify_on_restarted
                )
                if reviews_to_notify:
                    partners_to_notify_ids = (
                        reviews_to_notify.mapped("reviewer_ids")
                        .mapped("partner_id")
                        .ids
                    )
                # Before the unlink, while the reviewers are still known; the
                # notification itself is only sent at commit.
                if to_update_counter:
                    rec._update_counter({"review_deleted": True})
                rec.mapped("review_ids").unlink()
            if partners_to_notify_ids:
                reviews_to_notify = rec.review_ids.filtered(
                    lambda r: r.definition_id.notify_on_restarted
                )
                rec._subscribe_reviewers(
                    partners_to_notify_ids,
                    self._get_restarted_notification_subtype(),
                )
                rec._notify_restarted_review()

    @api.model
    def _update_counter(self, review_counter):
        self.review_ids._update_review_status()
        channel = "base.tier.validation/updated"
        # Notify the reviewers whose pending count actually changes, not the
        # acting user. Sending the delta to ``self.env.user`` made unrelated
        # users' systray counters drift (even negative) whenever someone acted
        # on a tier-validated record without being one of its reviewers. When
        # the reviews are already gone (deletions), fall back to the acting
        # user. The client recomputes the absolute count on receipt, so the
        # exact audience only affects how promptly a reviewer sees the update.
        partners = self.review_ids.mapped("reviewer_ids.partner_id")
        if not partners:
            partners = self.env.user.partner_id
        # Send once per partner per transaction: approving a batch of documents
        # must trigger one systray recount per reviewer, not one per document.
        precommit = self.env.cr.precommit
        pending = precommit.data.get("base_tier_validation.counter")
        if pending is None:
            pending = precommit.data["base_tier_validation.counter"] = {
                "partner_ids": set(),
                "message": {},
            }

            @precommit.add
            def send_counter():
                values = precommit.data.pop("base_tier_validation.counter")
                for partner in self.env["res.partner"].browse(values["partner_ids"]):
                    partner._bus_send(channel, values["message"])

        pending["partner_ids"].update(partners.ids)
        pending["message"].update(review_counter)

    def unlink(self):
        self.mapped("review_ids").unlink()
        return super().unlink()

    def _add_tier_validation_buttons(self, node, params):
        str_element = self.env["ir.qweb"]._render(
            "base_tier_validation.tier_validation_buttons", params
        )
        new_node = etree.fromstring(str_element)
        return new_node

    def _add_tier_validation_label(self, node, params):
        str_element = self.env["ir.qweb"]._render(
            "base_tier_validation.tier_validation_label", params
        )
        new_node = etree.fromstring(str_element)
        return new_node

    def _add_tier_validation_reviews(self, node, params):
        str_element = self.env["ir.qweb"]._render(
            "base_tier_validation.tier_validation_reviews", params
        )
        new_node = etree.fromstring(str_element)
        return new_node

    def _get_tier_validation_readonly_domain(self):
        return "validation_status not in ('no', False)"

    @api.model
    def get_view(self, view_id=None, view_type="form", **options):
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        View = self.env["ir.ui.view"]
        if view_type == "form" and not self._tier_validation_manual_config:
            doc = etree.XML(res["arch"])
            params = {}
            all_models = res["models"].copy()  # {modelname(str) ➔ fields(tuple)}
            for node in doc.xpath(self._tier_validation_buttons_xpath):
                # By default, after the last button of the header
                # _add_tier_validation_buttons process
                new_node = self._add_tier_validation_buttons(node, params)
                new_arch, new_models = View.postprocess_and_fields(new_node, self._name)
                new_node = etree.fromstring(new_arch)
                for new_element in new_node:
                    node.addnext(new_element)
                _merge_view_fields(all_models, new_models)
            for node in doc.xpath("/form/sheet"):
                # _add_tier_validation_label process
                new_node = self._add_tier_validation_label(node, params)
                new_arch, new_models = View.postprocess_and_fields(new_node, self._name)
                new_node = etree.fromstring(new_arch)
                for new_element in new_node:
                    node.addprevious(new_element)
                _merge_view_fields(all_models, new_models)
                # _add_tier_validation_reviews process
                new_node = self._add_tier_validation_reviews(node, params)
                new_arch, new_models = View.postprocess_and_fields(new_node, self._name)
                new_node = etree.fromstring(new_arch)
                node.append(new_node)
                _merge_view_fields(all_models, new_models)
            excepted_fields = self._get_all_validation_exceptions()
            all_fields = self.fields_get(attributes=("readonly",))
            # The readonly modifier added below relies on validation_status.
            # That field node is brought in by the tier validation buttons
            # snippet, inserted on _tier_validation_buttons_xpath (the label
            # only refers to the field in its invisible modifiers): on views
            # without such an insertion point (eg. the small partner form
            # views), the field is missing from the view while the modifier is
            # still added, and the client can not evaluate it.
            if not doc.xpath(
                "//field[@name='validation_status'][not(ancestor::field)]"
            ):
                new_node = etree.fromstring(
                    '<div><field name="validation_status" invisible="1"/></div>'
                )
                new_arch, new_models = View.postprocess_and_fields(new_node, self._name)
                new_node = etree.fromstring(new_arch)
                for new_element in new_node:
                    doc.append(new_element)
                _merge_view_fields(all_models, new_models)
            for node in doc.xpath("//field[@name][not(ancestor::field)]"):
                field_name = node.attrib.get("name")
                if field_name in excepted_fields:
                    continue
                new_r_modifier = self._get_tier_validation_readonly_domain()
                old_r_modifier = node.attrib.get("readonly")
                if old_r_modifier:
                    new_r_modifier = f"({old_r_modifier}) or ({new_r_modifier})"
                elif all_fields.get(field_name, {}).get("readonly"):
                    # don't set dynamic readonly attribute for fields
                    # marked readonly in the ORM (ie computed fields)
                    # if the view doesn't set one
                    continue
                node.attrib["readonly"] = new_r_modifier
            res["arch"] = etree.tostring(doc)
            res["models"] = frozendict(all_models)
        return res

    def _notify_review_available(self, tier_reviews):
        """method to notify when reaching pending"""
        subscribe = "message_subscribe"
        post = "message_post"
        if hasattr(self, post) and hasattr(self, subscribe):
            for rec in self.sudo():
                users_to_notify = tier_reviews.filtered(
                    lambda r, x=rec: (
                        r.definition_id.notify_on_pending and r.res_id == x.id
                    )
                ).mapped("reviewer_ids")
                # Subscribe reviewers to the tier-validation-requested
                # subtype explicitly, otherwise ``message_post`` below would
                # route to no one (the subtype is ``default=False``). Only
                # post the message when at least one reviewer wants to be
                # notified -- mirroring ``_notify_review_requested``.
                if not users_to_notify:
                    continue
                rec._subscribe_reviewers(
                    users_to_notify.mapped("partner_id").ids,
                    self._get_requested_notification_subtype(),
                )
                rec.message_post(
                    subtype_xmlid=self._get_requested_notification_subtype(),
                    body=rec._notify_requested_review_body(tier_reviews),
                )


def _merge_view_fields(all_models: dict, new_models: dict):
    """Merge new_models into all_models. Both are {modelname(str) ➔ fields(tuple)}."""
    for model, view_fields in new_models.items():
        if model in all_models:
            all_models[model] = tuple(set(all_models[model]) | set(view_fields))
        else:
            all_models[model] = tuple(view_fields)
