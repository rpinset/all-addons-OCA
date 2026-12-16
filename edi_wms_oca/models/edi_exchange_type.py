# Copyright 2026 Camptocamp SA
# @author Simone Orsi <simahawk@gmail.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class EDIExchangeType(models.Model):
    _inherit = "edi.exchange.type"

    wms_enabled = fields.Boolean(
        string="WMS Enabled",
        compute="_compute_wms_enabled",
        help="The exchange type is with a warehouse management system: the WMS "
        "options apply to it.",
    )

    @api.depends("backend_id.wms_enabled", "backend_type_id.wms")
    def _compute_wms_enabled(self):
        """Enable the WMS options on the exchange types of a WMS backend.

        Without a backend, it follows the backend type.
        """
        for exchange_type in self:
            if exchange_type.backend_id:
                exchange_type.wms_enabled = exchange_type.backend_id.wms_enabled
            else:
                exchange_type.wms_enabled = exchange_type.backend_type_id.wms
