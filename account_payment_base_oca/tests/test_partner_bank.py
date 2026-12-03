# Copyright 2026 Akretion France (https://www.akretion.com/)
# @author: Alexis de Lattre <alexis.delattre@akretion.com>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase


class TestResPartnerBank(TransactionCase):
    def test_bank_bic(self):
        partner = self.env["res.partner"].create({"name": "Test Lambda partner"})
        bank_account = self.env["res.partner.bank"].create(
            {
                "account_number": "TEST1242874938",
                "partner_id": partner.id,
                "bank_bic": "QNTOFRP1XXX",
            }
        )
        with self.assertRaises(ValidationError):
            bank_account.write({"bank_bic": "INVALID_BIC"})
