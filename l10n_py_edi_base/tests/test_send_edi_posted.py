from lxml import etree

from odoo.exceptions import UserError
from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install", "l10n_py")
class TestSendEdiPosted(TransactionCase):
    """Draft invoices must not be transmitted (fallback number)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.ref("base.main_company")
        cls.company.country_id = cls.env.ref("base.py")
        cls.partner = cls.env["res.partner"].create({"name": "Send posted"})

    def test_action_send_edi_rejects_draft(self):
        invoice = self.env["account.move"].create(
            {
                "move_type": "out_invoice",
                "partner_id": self.partner.id,
            }
        )
        self.assertEqual(invoice.state, "draft")
        with self.assertRaises(UserError) as err:
            invoice.action_send_edi()
        self.assertIn("publicadas", str(err.exception))

    def test_send_button_hidden_on_draft(self):
        arch = self.env.ref("l10n_py_edi_base.view_move_form_edi").arch
        buttons = etree.fromstring(arch).xpath("//button[@name='action_send_edi']")
        self.assertTrue(buttons)
        self.assertIn("state != 'posted'", buttons[0].get("invisible") or "")

    def test_action_send_edi_rejects_posted_without_number(self):
        invoice = self.env["account.move"].create(
            {
                "move_type": "out_invoice",
                "partner_id": self.partner.id,
            }
        )
        invoice.state = "posted"
        invoice.l10n_py_invoice_number = False
        with self.assertRaises(UserError) as err:
            invoice.action_send_edi()
        self.assertIn("número de documento", str(err.exception))
