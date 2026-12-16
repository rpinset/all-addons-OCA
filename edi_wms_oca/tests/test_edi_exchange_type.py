# Copyright 2026 Camptocamp SA
# @author Simone Orsi <simahawk@gmail.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests.common import TransactionCase


class TestEdiExchangeType(TransactionCase):
    """The exchange types of a WMS backend are WMS enabled."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.wms_type = cls.env["edi.backend.type"].create(
            {"name": "Test WMS", "code": "test_edi_wms_oca_type_wms", "wms": True}
        )
        cls.other_type = cls.env["edi.backend.type"].create(
            {"name": "Test Other", "code": "test_edi_wms_oca_type_other"}
        )
        cls.sender_model = cls.env["ir.model"].search(
            [("is_edi_sender", "=", True)], limit=1
        )
        cls.backend = cls.env["edi.backend"].create(
            {"name": "Test WMS", "backend_type_id": cls.wms_type.id}
        )

    def _create_exchange_type(self, **values):
        return self.env["edi.exchange.type"].create(
            {
                "name": "Test",
                "code": "test_edi_wms_oca_exchange",
                "direction": "output",
                "send_model_id": self.sender_model.id,
                **values,
            }
        )

    def test_wms_enabled_from_backend(self):
        """An exchange type of a WMS enabled backend is WMS enabled."""
        exchange_type = self._create_exchange_type(
            backend_id=self.backend.id, backend_type_id=self.wms_type.id
        )
        self.assertTrue(exchange_type.wms_enabled)

    def test_wms_enabled_from_backend_type(self):
        """Without a backend, the exchange type follows its backend type."""
        self.assertTrue(
            self._create_exchange_type(backend_type_id=self.wms_type.id).wms_enabled
        )
        self.assertFalse(
            self._create_exchange_type(
                code="test_edi_wms_oca_exchange_other",
                backend_type_id=self.other_type.id,
            ).wms_enabled
        )

    def test_wms_enabled_follows_type(self):
        """Flagging the backend type as WMS enables its exchange types."""
        exchange_type = self._create_exchange_type(
            backend_id=self.backend.id, backend_type_id=self.wms_type.id
        )
        self.wms_type.wms = False
        self.assertFalse(exchange_type.wms_enabled)
