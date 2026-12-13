# Copyright 2026 Lambda IS DOOEL
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from datetime import date, timedelta
from unittest import mock

import requests
from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.tests import tagged
from odoo.tools import mute_logger

from odoo.addons.account.tests.common import AccountTestInvoicingCommon

_module_ns = "odoo.addons.l10n_mk_currency_rate_update"
_file_ns = _module_ns + ".models.res_currency_rate_provider_nbrm"

# Middle rates (MKD per unit) from the NBRM exchange rate list of 08.11.2026
_RATES = {
    "EUR": 61.4996,
    "USD": 55.0825,
    "GBP": 73.7273,
    "CHF": 67.2641,
    "RSD": 0.523,
}


def _parse_nbrm_date(value):
    day, month, year = (int(part) for part in value.split("."))
    return date(year, month, day)


def _nbrm_rate(code, day):
    """The middle rate of ``code`` in the list for ``day``, different each day"""
    return _RATES[code] + day.day / 100


_requests = []
# The last day NBRM has published a list for
_published = {"until": date.max}


def _fake_get(url, params=None, timeout=None):
    """NBRM-like JSON with a list for every day of the requested range, so that
    the tests do not depend on the NBRM web service."""
    _requests.append(params)
    day = _parse_nbrm_date(params["StartDate"])
    last_day = min(_parse_nbrm_date(params["EndDate"]), _published["until"])
    rows = []
    while day <= last_day:
        for code in _RATES:
            rows.append(
                {
                    "datum": f"{day.isoformat()}T00:00:00",
                    # Formed on the previous day, applies to "datum"
                    "datum_f": f"{(day - timedelta(days=1)).isoformat()}T00:00:00",
                    "oznaka": code,
                    "nomin": 1,
                    "sreden": _nbrm_rate(code, day),
                }
            )
        day += timedelta(days=1)
    response = mock.Mock()
    response.json.return_value = rows
    response.status_code = 200
    if not rows:
        # NBRM answers 404 when it has no list in the range
        response.status_code = 404
        response.raise_for_status.side_effect = requests.HTTPError(
            "404 Client Error: Not Found"
        )
    return response


@tagged("post_install", "-at_install")
class TestCurrencyRateUpdateNBRM(AccountTestInvoicingCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.startClassPatcher(mock.patch(_file_ns + ".requests.get", _fake_get))

        cls.CurrencyRate = cls.env["res.currency.rate"]
        cls.CurrencyRateProvider = cls.env["res.currency.rate.provider"]

        cls.today = fields.Date.today()
        cls.mkd_currency = cls.env.ref("base.MKD")
        cls.eur_currency = cls.env.ref("base.EUR")
        cls.usd_currency = cls.env.ref("base.USD")
        (cls.mkd_currency | cls.eur_currency | cls.usd_currency).active = True
        cls.company = cls.env["res.company"].create(
            {"name": "Test company", "currency_id": cls.mkd_currency.id}
        )
        cls.env.user.company_ids += cls.company
        cls.env.user.company_id = cls.company
        cls.nbrm_provider = cls.CurrencyRateProvider.create(
            {
                "service": "NBRM",
                "company_id": cls.company.id,
                "currency_ids": [
                    (4, cls.eur_currency.id),
                    (4, cls.usd_currency.id),
                    (4, cls.mkd_currency.id),
                ],
            }
        )
        cls.CurrencyRate.search([]).unlink()

    def setUp(self):
        super().setUp()
        _requests.clear()
        _published["until"] = date.max

    def _rate(self, currency, rate_date):
        return self.CurrencyRate.search(
            [
                ("company_id", "=", self.company.id),
                ("currency_id", "=", currency.id),
                ("name", "=", rate_date),
            ]
        )

    def test_supported_currencies(self):
        supported = self.nbrm_provider._get_supported_currencies()
        for code in ("MKD", "EUR", "USD", "RSD"):
            self.assertIn(code, supported)
        self.assertIn(self.usd_currency, self.nbrm_provider.available_currency_ids)

    def test_update_mkd_company(self):
        rate_date = date(2026, 11, 8)
        list_date = rate_date + timedelta(days=1)
        self.nbrm_provider._update(rate_date, rate_date)

        # The list for the next day is requested and stored on rate_date
        self.assertEqual(_requests[0]["StartDate"], "09.11.2026")
        self.assertEqual(_requests[0]["EndDate"], "09.11.2026")
        usd_rate = self._rate(self.usd_currency, rate_date)
        self.assertEqual(len(usd_rate), 1)
        self.assertAlmostEqual(usd_rate.rate, 1 / _nbrm_rate("USD", list_date))
        self.assertAlmostEqual(
            self._rate(self.eur_currency, rate_date).rate,
            1 / _nbrm_rate("EUR", list_date),
        )
        self.assertFalse(self._rate(self.usd_currency, list_date))
        self.assertFalse(self._rate(self.mkd_currency, rate_date))

    def test_update_eur_company(self):
        self.company.currency_id = self.eur_currency
        rate_date = date(2026, 11, 8)
        list_date = rate_date + timedelta(days=1)
        self.nbrm_provider._update(rate_date, rate_date)

        self.assertAlmostEqual(
            self._rate(self.usd_currency, rate_date).rate,
            _nbrm_rate("EUR", list_date) / _nbrm_rate("USD", list_date),
        )
        self.assertAlmostEqual(
            self._rate(self.mkd_currency, rate_date).rate,
            _nbrm_rate("EUR", list_date),
        )
        self.assertFalse(self._rate(self.eur_currency, rate_date))

    def test_conversion_uses_list_of_the_day(self):
        day = date(2026, 11, 8)
        self.nbrm_provider._update(day - timedelta(days=2), day)

        for conversion_date in (day - timedelta(days=1), day):
            self.assertAlmostEqual(
                self.usd_currency._convert(
                    100, self.mkd_currency, self.company, conversion_date, round=False
                ),
                100 * _nbrm_rate("USD", conversion_date),
            )

    def test_other_company_not_affected(self):
        other_company = self.env["res.company"].create(
            {"name": "Other company", "currency_id": self.eur_currency.id}
        )
        day = date(2026, 11, 8)
        self.CurrencyRate.create(
            {
                "company_id": other_company.id,
                "currency_id": self.usd_currency.id,
                "name": day,
                "rate": 1.1,
            }
        )
        self.nbrm_provider._update(day - timedelta(days=2), day + timedelta(days=2))

        self.assertAlmostEqual(
            self.eur_currency._convert(
                100,
                self.usd_currency,
                other_company,
                day + timedelta(days=1),
                round=False,
            ),
            110,
        )

    def test_update_month(self):
        date_from = self.today - relativedelta(months=1)
        self.nbrm_provider._update(date_from, self.today)

        rates = self.CurrencyRate.search(
            [
                ("company_id", "=", self.company.id),
                ("currency_id", "=", self.usd_currency.id),
            ]
        )
        self.assertEqual(len(rates), (self.today - date_from).days + 1)
        self.assertEqual(
            _requests[0]["EndDate"],
            (self.today + timedelta(days=1)).strftime("%d.%m.%Y"),
        )

    def test_update_scheduled(self):
        self.company.currency_rates_autoupdate = True
        self.nbrm_provider.interval_type = "days"
        self.nbrm_provider.interval_number = 1
        self.nbrm_provider.last_successful_run = self.today - relativedelta(days=3)
        self.nbrm_provider._scheduled_update()

        # The list for tomorrow is published, so it is stored on today
        self.assertEqual(self.nbrm_provider.last_successful_run, self.today)
        self.assertAlmostEqual(
            self._rate(self.usd_currency, self.today).rate,
            1 / _nbrm_rate("USD", self.today + timedelta(days=1)),
        )

    def test_update_before_publication(self):
        # The list for tomorrow is not published yet
        _published["until"] = self.today
        messages = self.nbrm_provider.message_ids
        self.nbrm_provider._update(self.today, self.today)

        self.assertFalse(
            self.CurrencyRate.search([("company_id", "=", self.company.id)])
        )
        self.assertEqual(self.nbrm_provider.message_ids, messages)

    def test_update_scheduled_before_publication(self):
        yesterday = self.today - timedelta(days=1)
        self.company.currency_rates_autoupdate = True
        self.nbrm_provider.interval_type = "days"
        self.nbrm_provider.interval_number = 1
        self.nbrm_provider.last_successful_run = self.today - relativedelta(days=3)
        _published["until"] = self.today
        self.nbrm_provider._scheduled_update()

        # The list for today is stored on yesterday
        self.assertEqual(self.nbrm_provider.last_successful_run, yesterday)
        self.assertAlmostEqual(
            self._rate(self.usd_currency, yesterday).rate,
            1 / _nbrm_rate("USD", self.today),
        )
        self.assertFalse(self._rate(self.usd_currency, self.today))

        # Once the list for tomorrow is published, the next run gets it
        _published["until"] = self.today + timedelta(days=1)
        self.nbrm_provider._scheduled_update()

        self.assertEqual(self.nbrm_provider.last_successful_run, self.today)
        self.assertAlmostEqual(
            self._rate(self.usd_currency, self.today).rate,
            1 / _nbrm_rate("USD", self.today + timedelta(days=1)),
        )

    @mute_logger("odoo.addons.currency_rate_update.models.res_currency_rate_provider")
    def test_unsupported_base_currency(self):
        self.company.currency_id = self.env.ref("base.JPY")
        self.env.ref("base.JPY").active = True
        messages = self.nbrm_provider.message_ids
        self.nbrm_provider._update(self.today, self.today)

        self.assertFalse(
            self.CurrencyRate.search([("company_id", "=", self.company.id)])
        )
        self.assertGreater(len(self.nbrm_provider.message_ids), len(messages))
