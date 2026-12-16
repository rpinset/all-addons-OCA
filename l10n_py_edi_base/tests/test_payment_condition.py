# Copyright 2026 Tiago Chaves
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import fields
from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install", "l10n_py")
class TestPaymentCondition(TransactionCase):
    """Payment condition must be built from the computed due dates.

    `account.payment.term.line.days` does not exist since 17.0, so reading it
    made every invoice with payment terms fail.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.ref("base.main_company")
        cls.country_py = cls.env.ref("base.py")
        cls.company.write(
            {
                "country_id": cls.country_py.id,
                "account_fiscal_country_id": cls.country_py.id,
            }
        )
        cls.partner = cls.env["res.partner"].create(
            {"name": "Cliente plazo", "country_id": cls.country_py.id}
        )
        cls.journal = cls.env["account.journal"].create(
            {"name": "Ventas plazo", "type": "sale", "code": "VPLZ"}
        )
        cls.term_one = cls.env["account.payment.term"].create(
            {
                "name": "30 días",
                "line_ids": [
                    (0, 0, {"value": "percent", "value_amount": 100.0, "nb_days": 30})
                ],
            }
        )
        cls.term_two = cls.env["account.payment.term"].create(
            {
                "name": "50/50 a 30 y 60 días",
                "line_ids": [
                    (0, 0, {"value": "percent", "value_amount": 50.0, "nb_days": 30}),
                    (0, 0, {"value": "percent", "value_amount": 50.0, "nb_days": 60}),
                ],
            }
        )

    def _make_invoice(self, term=None):
        return self.env["account.move"].create(
            {
                "move_type": "out_invoice",
                "partner_id": self.partner.id,
                "journal_id": self.journal.id,
                "invoice_date": fields.Date.to_date("2026-01-15"),
                "invoice_payment_term_id": term.id if term else False,
                "invoice_line_ids": [
                    (0, 0, {"name": "Servicio", "quantity": 1, "price_unit": 100.0})
                ],
            }
        )

    def _assert_cuota_uses_amount_currency(self, move):
        condition = move._prepare_payment_condition()
        cuota = condition["credito"]["infoCuotas"][0]
        term_line = move.line_ids.filtered(
            lambda line: line.display_type == "payment_term"
        )[:1]
        self.assertTrue(term_line)
        self.assertEqual(cuota["moneda"], move.currency_id.name)
        self.assertAlmostEqual(cuota["monto"], abs(term_line.amount_currency), 2)
        self.assertNotAlmostEqual(
            cuota["monto"],
            abs(term_line.balance),
            2,
            "Instalment must not use company-currency balance",
        )

    def test_cash_invoice(self):
        """Sin plazo, la condición es contado."""
        condition = self._make_invoice()._prepare_payment_condition()
        self.assertEqual(condition["tipo"], 1)
        self.assertIn("entregas", condition)
        self.assertNotIn("credito", condition)

    def test_single_instalment(self):
        """Un solo vencimiento: tipo 1 (plazo), plazo de 30 días."""
        condition = self._make_invoice(self.term_one)._prepare_payment_condition()
        self.assertEqual(condition["tipo"], 2)
        self.assertEqual(condition["credito"]["tipo"], 1)
        self.assertEqual(condition["credito"]["cuotas"], 1)
        self.assertEqual(condition["credito"]["plazo"], "30 días")
        self.assertEqual(
            condition["credito"]["infoCuotas"][0]["vencimiento"], "2026-02-14"
        )

    def test_foreign_currency_amount_eur(self):
        """Invoice in EUR when the company already operates in USD (CI)."""
        eur = self.env.ref("base.EUR")
        eur.active = True
        if self.company.currency_id == eur:
            self.skipTest("Company already operates in EUR")
        self.env["res.currency.rate"].create(
            {"currency_id": eur.id, "name": "2026-01-01", "rate": 2.0}
        )
        move = self.env["account.move"].create(
            {
                "move_type": "out_invoice",
                "partner_id": self.partner.id,
                "journal_id": self.journal.id,
                "currency_id": eur.id,
                "invoice_date": fields.Date.to_date("2026-01-15"),
                "invoice_payment_term_id": self.term_one.id,
                "invoice_line_ids": [
                    (0, 0, {"name": "Servicio", "quantity": 1, "price_unit": 100.0})
                ],
            }
        )
        self._assert_cuota_uses_amount_currency(move)

    def test_foreign_currency_amount_pyg_company(self):
        """Company created in PYG, invoice in USD: still amount_currency."""
        pyg = self.env.ref("base.PYG")
        pyg.active = True
        usd = self.env.ref("base.USD")
        usd.active = True
        company = self.env["res.company"].create(
            {
                "name": "PYG payment-condition Co",
                "country_id": self.country_py.id,
                "account_fiscal_country_id": self.country_py.id,
                "currency_id": pyg.id,
            }
        )
        self.env.user.write({"company_ids": [(4, company.id)]})
        env = self.env(context=dict(self.env.context, allowed_company_ids=company.ids))
        env["account.chart.template"].try_loading("py", company, install_demo=False)
        env["res.currency.rate"].create(
            {
                "currency_id": usd.id,
                "name": "2026-01-01",
                "rate": 0.00013,
                "company_id": company.id,
            }
        )
        partner = env["res.partner"].create(
            {
                "name": "Cliente PYG",
                "country_id": self.country_py.id,
                "company_id": company.id,
            }
        )
        journal = env["account.journal"].create(
            {
                "name": "Ventas PYG",
                "type": "sale",
                "code": "VPYG",
                "company_id": company.id,
            }
        )
        term = env["account.payment.term"].create(
            {
                "name": "30 días PYG Co",
                "company_id": company.id,
                "line_ids": [
                    (0, 0, {"value": "percent", "value_amount": 100.0, "nb_days": 30})
                ],
            }
        )
        move = env["account.move"].create(
            {
                "move_type": "out_invoice",
                "partner_id": partner.id,
                "journal_id": journal.id,
                "company_id": company.id,
                "currency_id": usd.id,
                "invoice_date": fields.Date.to_date("2026-01-15"),
                "invoice_payment_term_id": term.id,
                "invoice_line_ids": [
                    (0, 0, {"name": "Servicio", "quantity": 1, "price_unit": 100.0})
                ],
            }
        )
        self._assert_cuota_uses_amount_currency(move)

    def test_several_instalments(self):
        """Dos vencimientos: tipo 2 (cuotas) y un importe por cuota."""
        condition = self._make_invoice(self.term_two)._prepare_payment_condition()
        self.assertEqual(condition["credito"]["tipo"], 2)
        self.assertEqual(condition["credito"]["cuotas"], 2)
        self.assertEqual(
            [cuota["vencimiento"] for cuota in condition["credito"]["infoCuotas"]],
            ["2026-02-14", "2026-03-16"],
        )
        self.assertEqual(
            [round(cuota["monto"], 2) for cuota in condition["credito"]["infoCuotas"]],
            [50.0, 50.0],
        )
