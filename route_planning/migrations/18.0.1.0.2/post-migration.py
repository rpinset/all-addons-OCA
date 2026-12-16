# Copyright 2026 Tecnativa - Carlos Lopez
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    """The record rule is defined with noupdate, so it is not updated from the XML."""
    env = api.Environment(cr, SUPERUSER_ID, {})
    env.ref("route_planning.route_checkpoint_user_rule").domain_force = (
        "['|', ('message_partner_ids', 'in', [user.partner_id.id]), "
        "('route_id.message_partner_ids', 'in', [user.partner_id.id])]"
    )
