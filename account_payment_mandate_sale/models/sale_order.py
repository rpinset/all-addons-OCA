# Copyright 2014-2022 Akretion (Alexis de Lattre <alexis.delattre@akretion.com>)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    mandate_id = fields.Many2one(
        "account.banking.mandate",
        compute="_compute_mandate_id",
        string="Direct Debit Mandate",
        ondelete="restrict",
        check_company=True,
        readonly=False,
        store=True,
        tracking=True,
        # field 'commercial_partner_invoice_id' is defined in the
        # module sale_commercial_partner from OCA/sale-workflow
        domain="[('partner_id', '=', commercial_partner_invoice_id), "
        "('state', 'in', ('draft', 'valid', 'final')), "
        "('company_id', '=', company_id)]",
    )
    mandate_required = fields.Boolean(
        related="preferred_payment_method_line_id.payment_method_id.mandate_required",
    )

    def _prepare_invoice(self):
        """Copy mandate from sale order to invoice"""
        vals = super()._prepare_invoice()
        if self.mandate_id:
            vals["mandate_id"] = self.mandate_id.id
        return vals

    @api.depends("partner_invoice_id", "preferred_payment_method_line_id", "company_id")
    def _compute_mandate_id(self):
        for order in self:
            pay_method = order.preferred_payment_method_line_id
            if (
                order.partner_invoice_id
                and pay_method
                and pay_method.payment_method_id.mandate_required
            ):
                order.mandate_id = order.with_company(
                    order.company_id.id
                ).partner_invoice_id.valid_mandate_id
            else:
                order.mandate_id = False

    def _get_invoice_grouping_keys(self) -> list:
        keys = super()._get_invoice_grouping_keys()
        keys.append("mandate_id")
        return keys
