# Copyright 2026 Camptocamp SA
# @author Simone Orsi <simahawk@gmail.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests.common import TransactionCase


class TestQueueJobChannel(TransactionCase):
    def test_channel(self):
        """The WMS channel is `root.edi.wms`."""
        channel = self.env.ref("edi_wms_queue_oca.queue_job_channel_edi_wms")
        self.assertEqual(channel.complete_name, "root.edi.wms")
