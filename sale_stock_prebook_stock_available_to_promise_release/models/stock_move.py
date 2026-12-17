# Copyright 2023 Michael Tietz (MT Software) <mtietz@mt-software.de>
# Copyright 2026 Jacques-Etienne Baudoux (BCIM) <je@bcim.be>
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).
from odoo import api, fields, models
from odoo.osv import expression


class StockMove(models.Model):
    _inherit = "stock.move"

    used_for_sale_reservation = fields.Boolean(
        index=True,
    )

    @api.depends("used_for_sale_reservation")
    def _compute_has_available_to_promise(self):
        res = super()._compute_has_available_to_promise()
        for move in self:
            if move.used_for_sale_reservation:
                move.has_available_to_promise = True
        return res

    def _search_has_available_to_promise(self, operator, value):
        domain = super()._search_has_available_to_promise(operator, value)
        agg = (
            expression.AND
            if operator in expression.NEGATIVE_TERM_OPERATORS
            else expression.OR
        )
        domain = agg([[("used_for_sale_reservation", operator, value)], domain])
        return domain

    def _previous_promised_qty_sql_moves_before_matches(self):
        match_sql = super()._previous_promised_qty_sql_moves_before_matches()
        coalesce = (
            "COALESCE(m.used_for_sale_reservation, False) = "
            "COALESCE(move.need_release, False)"
        )
        res = f"""
        (
            {match_sql}
            OR
            {coalesce}
        )
        """
        return res

    def _previous_promised_qty_sql_moves_no_release(self):
        sql_no_release = super()._previous_promised_qty_sql_moves_no_release()
        return f"""
        (
            {sql_no_release}
        )
        AND (
            m.used_for_sale_reservation IS false OR m.used_for_sale_reservation IS NULL
        )"""
