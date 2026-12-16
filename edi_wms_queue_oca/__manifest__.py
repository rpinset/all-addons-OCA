# Copyright 2026 Camptocamp SA
# @author Simone Orsi <simahawk@gmail.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "EDI WMS Queue",
    "summary": "Queue job channel for the exchanges with a WMS",
    "version": "19.0.1.0.0",
    "category": "EDI",
    "author": "Camptocamp, Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/edi-framework-wms",
    "license": "AGPL-3",
    "maintainers": ["simahawk"],
    "depends": [
        "edi_queue_oca",
        "edi_wms_oca",
        "queue_job",
    ],
    "data": [
        "data/queue_job_channel.xml",
    ],
    "auto_install": True,
}
