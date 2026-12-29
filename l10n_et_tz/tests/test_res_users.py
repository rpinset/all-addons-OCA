# Copyright (C) 2022 Trevi Software (https://trevi.et)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from odoo.tests import TransactionCase


class TestResUsers(TransactionCase):
    def test_default_partner_timezone(self):
        partner = self.env["res.partner"].create({"name": "Ethiopian Partner"})
        self.assertEqual(partner.tz, "Africa/Addis_Ababa")

    def test_default_user_timezone(self):
        user = self.env["res.users"].create({"name": "John", "login": "john"})
        self.assertEqual(user.tz, "Africa/Addis_Ababa")

    def test_admin_timezone(self):
        admin = self.env.ref("base.user_admin")
        self.assertEqual(admin.tz, "Africa/Addis_Ababa")

    def test_root_timezone(self):
        root = self.env.ref("base.user_root")
        self.assertEqual(root.tz, "Africa/Addis_Ababa")
