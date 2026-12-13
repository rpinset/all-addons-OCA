# Copyright 2026 Tiago Chaves
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo.exceptions import UserError
from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install", "l10n_py")
class TestCustomerDocType(TransactionCase):
    """SIFEN `iTipIDRec` must not reuse the module's internal keys.

    The partner selection is 1 Cédula, 2 Pasaporte, 3 Carnet de residencia,
    4 Innominado; SIFEN is 1 Cédula, 2 Pasaporte, 3 Cédula extranjera,
    4 Carnet de residencia, 5 Innominado.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.country_py = cls.env.ref("base.py")
        cls.country_ar = cls.env.ref("base.ar")
        cls.pyg = cls.env.ref("base.PYG")
        cls.company = cls.env.ref("base.main_company")
        cls.company.write(
            {
                "country_id": cls.country_py.id,
                "account_fiscal_country_id": cls.country_py.id,
                "currency_id": cls.pyg.id,
            }
        )
        cls.journal = cls.env["account.journal"].create(
            {"name": "Ventas doc", "type": "sale", "code": "VDOC"}
        )

    def _partner(self, doc_type, **extra):
        vals = {
            "name": extra.pop("name", "Cliente sin nombre"),
            "country_id": extra.pop("country_id", self.country_py.id),
            "l10n_py_taxpayer_type": "2",
            "l10n_py_doc_type": doc_type,
        }
        vals.update(extra)
        return self.env["res.partner"].create(vals)

    def _move_for(
        self, doc_type, price_unit=100.0, doc_type_code=None, **partner_extra
    ):
        partner = self._partner(doc_type, **partner_extra)
        vals = {
            "move_type": "out_invoice",
            "partner_id": partner.id,
            "journal_id": self.journal.id,
            "currency_id": self.pyg.id,
            "invoice_line_ids": [
                (0, 0, {"name": "Servicio", "quantity": 1, "price_unit": price_unit})
            ],
        }
        move = self.env["account.move"].create(vals)
        if doc_type_code:
            latam = self.env["l10n_latam.document.type"].search(
                [("country_id", "=", self.country_py.id), ("code", "=", doc_type_code)],
                limit=1,
            )
            if not latam:
                latam = self.env["l10n_latam.document.type"].create(
                    {
                        "name": f"Tipo {doc_type_code}",
                        "code": doc_type_code,
                        "country_id": self.country_py.id,
                        "internal_type": "invoice",
                    }
                )
            move.l10n_latam_document_type_id = latam
        return move

    def _error_text(self, move):
        with self.assertRaises(UserError) as err:
            move._validate_edi_data()
        return err.exception.args[0]

    def test_cedula(self):
        data = self._move_for("1", l10n_py_doc_number="123")._prepare_customer_data()
        self.assertEqual(data["documentoTipo"], 1)
        self.assertEqual(data["documentoTipoDescripcion"], "Cédula paraguaya")

    def test_pasaporte(self):
        self.assertEqual(
            self._move_for("2", l10n_py_doc_number="A1")._prepare_customer_data()[
                "documentoTipo"
            ],
            2,
        )

    def test_carnet_residencia(self):
        """El carnet es 4, no 3 (que en SIFEN es cédula extranjera)."""
        self.assertEqual(
            self._move_for("3", l10n_py_doc_number="9")._prepare_customer_data()[
                "documentoTipo"
            ],
            4,
        )

    def test_innominado(self):
        """El innominado es 5, no 4 (que en SIFEN es carnet)."""
        data = self._move_for("4")._prepare_customer_data()
        self.assertEqual(data["documentoTipo"], 5)
        self.assertEqual(data["documentoTipoDescripcion"], "Innominado")
        self.assertEqual(data["documentoNumero"], "0")

    def test_innominado_fills_number_and_name(self):
        data = self._move_for("4", name="   ")._prepare_customer_data()
        self.assertEqual(data["documentoNumero"], "0")
        self.assertEqual(data["razonSocial"], "Sin Nombre")
        self.assertNotIn("direccion", data)

    def test_innominado_without_street_or_number_not_blocked_on_b2c(self):
        move = self._move_for("4")
        msg = self._error_text(move)
        self.assertNotIn("número de documento de identidad", msg)
        self.assertNotIn("dDirRec", msg)

    def test_street_required_for_b2f(self):
        move = self._move_for(
            "1", l10n_py_doc_number="123", country_id=self.country_ar.id
        )
        self.assertIn("dDirRec", self._error_text(move))

    def test_street_required_for_nre(self):
        move = self._move_for("4", doc_type_code="7")
        self.assertIn("dDirRec", self._error_text(move))

    def test_innominado_rejected_over_nomination_threshold(self):
        move = self._move_for("4", price_unit=8_000_000, l10n_py_doc_number="0")
        self.assertIn("Innominado", self._error_text(move))

    def test_identified_non_taxpayer_allowed_over_threshold(self):
        move = self._move_for(
            "1", price_unit=8_000_000, l10n_py_doc_number="1234567", street="Calle 1"
        )
        msg = self._error_text(move)
        self.assertNotIn("Innominado", msg)
