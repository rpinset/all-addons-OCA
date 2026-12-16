# Merged READMEs

## From OCA/OpenUpgrade

![Test OpenUpgrade Migration](https://github.com/OCA/OpenUpgrade/actions/workflows/test.yml/badge.svg?branch=14.0)
![pre-commit](https://github.com/OCA/OpenUpgrade/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)

<!-- /!\ do not modify above this line -->

![OpenUpgrade logo](https://oca.github.io/OpenUpgrade/_images/OpenUpgrade.png)
# Tools to upgrade Odoo instances from a major version to another

This <a href="https://odoo-community.org">OCA</a> project aims to provide an
Open Source upgrade path for <a href="https://github.com/odoo/odoo">Odoo</a> from one
major Odoo version to the next one.

It is hosted at <a href="https://github.com/oca/openupgrade">GitHub</a>.

For documentation, see <a href="https://oca.github.io/OpenUpgrade">here</a> including:

- [introduction](https://oca.github.io/OpenUpgrade/intro.html)
- [migration process](https://oca.github.io/OpenUpgrade/migration_details.html)
- [module coverage](https://oca.github.io/OpenUpgrade/status.html)
- [development](https://oca.github.io/OpenUpgrade/development.html)
- and much more ...

<!-- /!\ do not modify below this line -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

----

OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-analytic


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-analytic&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-analytic/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-analytic/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-analytic/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-analytic/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-analytic/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-analytic)
[![Translation Status](https://translation.odoo-community.org/widgets/account-analytic-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-analytic-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# account-analytic

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_analytic_distribution_required](account_analytic_distribution_required/) | 14.0.1.0.0 |  | Account Analytic Distribution Required
[account_analytic_no_lines](account_analytic_no_lines/) | 14.0.1.0.0 |  | Hide analytics lines and disable their generation from a move line.
[account_analytic_parent](account_analytic_parent/) | 14.0.1.0.1 |  | This module reintroduces the hierarchy to the analytic accounts.
[account_analytic_required](account_analytic_required/) | 14.0.1.0.3 |  | Account Analytic Required
[account_analytic_sequence](account_analytic_sequence/) | 14.0.1.0.1 |  | Restore the analytic account sequence
[account_analytic_tag_default](account_analytic_tag_default/) | 14.0.1.0.0 |  | Set default tags on analytic accounts.
[account_analytic_wip](account_analytic_wip/) | 14.0.3.0.3 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Track and report WIP and Variances based on Analytic Items
[account_move_update_analytic](account_move_update_analytic/) | 14.0.1.0.1 |  | This module allows the user to update analytic on posted moves
[analytic_activity_based_cost](analytic_activity_based_cost/) | 14.0.4.1.0 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Assign overhead costs to activities, using Analytic Items
[analytic_base_department](analytic_base_department/) | 14.0.1.0.0 |  | Add relationshet between Analytic and Department
[analytic_partner](analytic_partner/) | 14.0.1.0.0 |  | Search and group analytic entries by partner
[analytic_partner_hr_timesheet](analytic_partner_hr_timesheet/) | 14.0.1.0.0 |  | Classify HR activities by partner
[analytic_tag_dimension](analytic_tag_dimension/) | 14.0.1.0.1 |  | Group Analytic Entries by Dimensions
[analytic_tag_dimension_enhanced](analytic_tag_dimension_enhanced/) | 14.0.1.1.2 |  | Analytic Accounts Dimensions Enhanced
[mrp_analytic](mrp_analytic/) | 14.0.1.1.0 |  | Adds the analytic account to the production order
[mrp_analytic_child_mo](mrp_analytic_child_mo/) | 14.0.1.0.1 |  | Carry the Manufacturing Order Analytic Account to the generated Manufacturing Orders
[mrp_analytic_sale_project](mrp_analytic_sale_project/) | 14.0.1.0.0 |  | Carry the Sales Order Analytic Account to the generated Manufacturing Orders
[pos_analytic_by_config](pos_analytic_by_config/) | 14.0.1.0.0 |  | Use analytic account defined on POS configuration for POS orders
[procurement_mto_analytic](procurement_mto_analytic/) | 14.0.1.0.0 |  | This module sets analytic account in purchase order line from sale order analytic account
[product_analytic](product_analytic/) | 14.0.1.1.0 |  | Add analytic account on products and product categories
[product_analytic_purchase](product_analytic_purchase/) | 14.0.1.0.1 |  | Glue module between purchase and product_analytic
[product_analytic_sale](product_analytic_sale/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Glue module between sale and product_analytic
[purchase_analytic](purchase_analytic/) | 14.0.3.0.0 |  | Purchase Analytic
[purchase_request_analytic](purchase_request_analytic/) | 14.0.1.0.0 |  | Purchase Request Analytic
[purchase_stock_analytic](purchase_stock_analytic/) | 14.0.1.0.0 |  | Copies the analytic account of the purchase order item to the stock move
[sale_stock_analytic](sale_stock_analytic/) | 14.0.1.0.0 |  | Copies the analytic account of the sale order and the analytic tags of the sale order line to the stock move
[stock_analytic](stock_analytic/) | 14.0.2.1.2 |  | Adds an analytic account and analytic tags in stock move
[stock_inventory_analytic](stock_inventory_analytic/) | 14.0.1.0.3 |  | Stock Inventory Analytic
[stock_picking_analytic](stock_picking_analytic/) | 14.0.1.0.0 |  | Allows to define the analytic account on picking level
[stock_warehouse_analytic](stock_warehouse_analytic/) | 14.0.1.0.0 |  | Allows to mention an analytic account on warehouse level

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-budgeting


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-budgeting&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/account-budgeting.svg?branch=14.0)](https://travis-ci.com/OCA/account-budgeting)
[![codecov](https://codecov.io/gh/OCA/account-budgeting/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-budgeting)
[![Translation Status](https://translation.odoo-community.org/widgets/account-budgeting-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-budgeting-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# account-budgeting

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_budget_oca](account_budget_oca/) | 14.0.1.0.1 |  | Budgets Management

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-closing


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-closing&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-closing/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-closing/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-closing/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-closing/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-closing/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-closing)
[![Translation Status](https://translation.odoo-community.org/widgets/account-closing-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-closing-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# account-closing

Odoo Accountant closing tools

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_cutoff_accrual_picking](account_cutoff_accrual_picking/) | 14.0.2.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Accrued and prepaid expense/revenue from pickings
[account_cutoff_accrual_subscription](account_cutoff_accrual_subscription/) | 14.0.2.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Accrued expenses based on subscriptions
[account_cutoff_base](account_cutoff_base/) | 14.0.2.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Base module for Account Cut-offs
[account_cutoff_start_end_dates](account_cutoff_start_end_dates/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Cutoffs based on start/end dates
[account_fiscal_year_closing](account_fiscal_year_closing/) | 14.0.1.0.4 |  | Generic fiscal year closing wizard
[account_invoice_start_end_dates](account_invoice_start_end_dates/) | 14.0.1.3.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Adds start/end dates on invoice/move lines
[account_invoice_start_end_dates_move](account_invoice_start_end_dates_move/) | 14.0.1.0.0 |  | Add the possibility to choose start and end dates on account invoice.
[account_move_cutoff](account_move_cutoff/) | 14.0.0.1.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Account move Cut-offs, manage Deferred Revenues/Expenses
[account_multicurrency_revaluation](account_multicurrency_revaluation/) | 14.0.2.0.2 |  | Manage revaluation for multicurrency environment

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-consolidation


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-consolidation&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-consolidation/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-consolidation/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-consolidation/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-consolidation/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-consolidation/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-consolidation)
[![Translation Status](https://translation.odoo-community.org/widgets/account-consolidation-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-consolidation-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Account Consolidation

Account Consolidation

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_consolidation_oca](account_consolidation_oca/) | 14.0.1.0.0 |  | Account Consolidation

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-financial-reporting


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# account-financial-reporting
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-financial-reporting&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-financial-reporting/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-financial-reporting/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-financial-reporting/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-financial-reporting/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-financial-reporting/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-financial-reporting)
[![Translation Status](https://translation.odoo-community.org/widgets/account-financial-reporting-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-financial-reporting-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_financial_report](account_financial_report/) | 14.0.3.14.3 |  | OCA Financial Reports
[account_move_line_report_xls](account_move_line_report_xls/) | 14.0.1.0.1 |  | Journal Items Excel export
[account_tax_balance](account_tax_balance/) | 14.0.1.2.8 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Compute tax balances based on date range
[mis_builder_cash_flow](mis_builder_cash_flow/) | 14.0.1.0.5 | <a href='https://github.com/jjscarafia'><img src='https://github.com/jjscarafia.png' width='32' height='32' style='border-radius:50%;' alt='jjscarafia'/></a> | MIS Builder Cash Flow
[mis_template_financial_report](mis_template_financial_report/) | 14.0.1.1.1 | <a href='https://github.com/hbrunn'><img src='https://github.com/hbrunn.png' width='32' height='32' style='border-radius:50%;' alt='hbrunn'/></a> | Profit & Loss / Balance sheet MIS templates
[partner_statement](partner_statement/) | 14.0.1.9.1 | <a href='https://github.com/MiquelRForgeFlow'><img src='https://github.com/MiquelRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='MiquelRForgeFlow'/></a> | OCA Financial Reports
[portal_partner_statement](portal_partner_statement/) | 14.0.1.0.0 |  | Download OCA Financial Reports from portal

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-financial-tools


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-financial-tools&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-financial-tools/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-financial-tools/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-financial-tools/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-financial-tools/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-financial-tools/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-financial-tools)
[![Translation Status](https://translation.odoo-community.org/widgets/account-financial-tools-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-financial-tools-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Account financial Tools for Odoo

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_account_constraint_code](account_account_constraint_code/) | 14.0.1.0.0 |  | Forbid modification of code when account move line linked to the account
[account_asset_batch_compute](account_asset_batch_compute/) | 14.0.1.0.0 |  | Add the possibility to compute assets in batch
[account_asset_compute_batch](account_asset_compute_batch/) | 14.0.1.0.1 |  | Assets - Compute Depre. in Batch
[account_asset_from_expense](account_asset_from_expense/) | 14.0.1.0.0 |  | Assets from Expenses
[account_asset_low_value](account_asset_low_value/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Assets Management - Low Value Asset
[account_asset_management](account_asset_management/) | 14.0.3.1.4 |  | Assets Management
[account_asset_management_menu](account_asset_management_menu/) | 14.0.1.0.0 |  | Assets Management Menu
[account_asset_number](account_asset_number/) | 14.0.1.0.0 |  | Assets Number
[account_asset_stock_move](account_asset_stock_move/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Assets Management - Create asset during stock move
[account_asset_transfer](account_asset_transfer/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Asset Transfer from AUC to Asset
[account_balance_line](account_balance_line/) | 14.0.1.1.0 |  | Display balance totals in move line view
[account_cash_deposit](account_cash_deposit/) | 14.0.1.3.0 |  | Manage cash deposits and cash orders
[account_chart_update](account_chart_update/) | 14.0.2.1.2 |  | Wizard to update a company's account chart from a template
[account_check_deposit](account_check_deposit/) | 14.0.1.5.0 |  | Manage deposit of checks to the bank
[account_cost_center](account_cost_center/) | 14.0.1.0.0 |  | Cost center information for invoice lines
[account_fiscal_month](account_fiscal_month/) | 14.0.1.0.0 |  | Provide a fiscal month date range type
[account_fiscal_position_vat_check](account_fiscal_position_vat_check/) | 14.0.1.2.0 |  | Check VAT on invoice validation
[account_fiscal_year](account_fiscal_year/) | 14.0.1.2.1 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Create Account Fiscal Year
[account_invoice_constraint_chronology](account_invoice_constraint_chronology/) | 14.0.1.0.0 |  | Account Invoice Constraint Chronology
[account_journal_general_sequence](account_journal_general_sequence/) | 14.0.1.1.0 | <a href='https://github.com/yajo'><img src='https://github.com/yajo.png' width='32' height='32' style='border-radius:50%;' alt='yajo'/></a> | Add configurable sequence to account moves, per journal
[account_journal_lock_date](account_journal_lock_date/) | 14.0.2.0.1 |  | Lock each journal independently
[account_loan](account_loan/) | 14.0.1.2.0 |  | Account Loan management
[account_lock_date_update](account_lock_date_update/) | 14.0.2.0.0 |  | Allow an Account adviser to update locking date without having access to all technical settings
[account_lock_to_date](account_lock_to_date/) | 14.0.1.0.1 |  | Allows to set an account lock date in the future.
[account_menu](account_menu/) | 14.0.1.2.2 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Adds missing menu entries for Account module
[account_move_budget](account_move_budget/) | 14.0.1.0.1 |  | Create Accounting Budgets
[account_move_default_journal](account_move_default_journal/) | 14.0.1.0.0 |  | Configure a default journal for new account moves
[account_move_fiscal_month](account_move_fiscal_month/) | 14.0.1.0.0 |  | Display the fiscal month on journal entries/item
[account_move_fiscal_year](account_move_fiscal_year/) | 14.0.1.0.1 |  | Display the fiscal year on journal entries/item
[account_move_force_removal](account_move_force_removal/) | 14.0.1.0.1 |  | Allow force removal account moves
[account_move_line_check_number](account_move_line_check_number/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Add the check number in the journal items
[account_move_line_landed_cost_info](account_move_line_landed_cost_info/) | 14.0.1.0.0 |  | Introduces the landed cost adjustment lines to the journal items
[account_move_line_menu](account_move_line_menu/) | 14.0.1.0.0 |  | Adds a Journal Items menu
[account_move_line_purchase_info](account_move_line_purchase_info/) | 14.0.1.1.0 |  | Introduces the purchase order line to the journal items
[account_move_line_repair_info](account_move_line_repair_info/) | 14.0.1.0.0 |  | Introduces the repair order to the journal items
[account_move_line_sale_info](account_move_line_sale_info/) | 14.0.1.0.4 |  | Introduces the purchase order line to the journal items
[account_move_line_tax_editable](account_move_line_tax_editable/) | 14.0.2.0.0 |  | Allows to edit taxes on non-posted account move lines
[account_move_line_used_currency](account_move_line_used_currency/) | 14.0.1.0.0 |  | Account Move Line Amount Currency
[account_move_name_sequence](account_move_name_sequence/) | 14.0.1.4.5 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> <a href='https://github.com/moylop260'><img src='https://github.com/moylop260.png' width='32' height='32' style='border-radius:50%;' alt='moylop260'/></a> <a href='https://github.com/luisg123v'><img src='https://github.com/luisg123v.png' width='32' height='32' style='border-radius:50%;' alt='luisg123v'/></a> | Generate journal entry number from sequence
[account_move_print](account_move_print/) | 14.0.1.0.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> | Adds the option to print Journal Entries
[account_move_reversal_choose_method](account_move_reversal_choose_method/) | 14.0.1.0.0 |  | Let's choose the Credit Method when adding a credit note to a journal entry.
[account_move_template](account_move_template/) | 14.0.1.1.2 |  | Templates for recurring Journal Entries
[account_move_transfer_partner](account_move_transfer_partner/) | 14.0.1.0.1 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Automation to translate amount due from many partners to one partner
[account_netting](account_netting/) | 14.0.1.0.1 |  | Compensate AR/AP accounts from the same partner
[account_no_default](account_no_default/) | 14.0.1.0.0 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Remove default expense account for vendor bills journal
[account_partner_required](account_partner_required/) | 14.0.1.0.0 |  | Adds an option 'partner policy' on account types
[account_reconcile_show_boolean](account_reconcile_show_boolean/) | 14.0.1.0.0 | <a href='https://github.com/remi-filament'><img src='https://github.com/remi-filament.png' width='32' height='32' style='border-radius:50%;' alt='remi-filament'/></a> | Allows to create reconciliable accounts by showing boolean on form view
[account_sequence_option](account_sequence_option/) | 14.0.1.0.2 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Manage sequence options for account.move, i.e., invoice, bill, entry
[account_spread_cost_revenue](account_spread_cost_revenue/) | 14.0.1.0.1 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> | Spread costs and revenues over a custom period
[account_spread_cost_revenue_enhanced](account_spread_cost_revenue_enhanced/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Extra feature for account spread cost/revenue
[account_template_active](account_template_active/) | 14.0.1.0.0 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Allow to disable / enable account template items (tax, fiscal position, account)
[base_vat_optional_vies](base_vat_optional_vies/) | 14.0.2.1.0 |  | Optional validation of VAT via VIES
[product_category_tax](product_category_tax/) | 14.0.1.1.1 |  | Configure taxes in the product category
[stock_account_prepare_anglo_saxon_out_lines_hook](stock_account_prepare_anglo_saxon_out_lines_hook/) | 14.0.1.0.5 |  | Modify when and how anglo saxon journal items are created

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-fiscal-rule


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# account-fiscal-rule
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-fiscal-rule&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-fiscal-rule/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-fiscal-rule/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-fiscal-rule/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-fiscal-rule/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-fiscal-rule/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-fiscal-rule)
[![Translation Status](https://translation.odoo-community.org/widgets/account-fiscal-rule-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-fiscal-rule-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_avatax_exemption](account_avatax_exemption/) | 14.0.3.0.1 |  | This application allows you to add exemptions to Avatax
[account_avatax_exemption_base](account_avatax_exemption_base/) | 14.0.1.1.1 |  | This application allows you to add exemptions base to Avatax
[account_avatax_oca](account_avatax_oca/) | 14.0.4.0.4 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Compute Sales Tax using the Avalara Avatax Service
[account_avatax_repair_oca](account_avatax_repair_oca/) | 14.0.1.0.0 |  | Repair Orders with automatic Tax application using Avatax
[account_avatax_sale_oca](account_avatax_sale_oca/) | 14.0.2.0.0 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Sales Orders with automatic Tax application using Avatax
[account_avatax_website_sale](account_avatax_website_sale/) | 14.0.2.0.0 | <a href='https://github.com/cybernexus'><img src='https://github.com/cybernexus.png' width='32' height='32' style='border-radius:50%;' alt='cybernexus'/></a> | Ecommerce Sales Orders require tax recalculation prior to payment.
[account_fiscal_position_autodetect_optional_vies](account_fiscal_position_autodetect_optional_vies/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Account Fiscal Position Autodetect optional VIES
[account_fiscal_position_partner_type](account_fiscal_position_partner_type/) | 14.0.1.0.0 |  | Account Fiscal Position Partner Type
[account_multi_vat](account_multi_vat/) | 14.0.1.0.1 | <a href='https://github.com/ThomasBinsfeld'><img src='https://github.com/ThomasBinsfeld.png' width='32' height='32' style='border-radius:50%;' alt='ThomasBinsfeld'/></a> | Allows setting multiple VAT numbers on any partner and select the right one depending on the fiscal position and delivery address of the invoice.
[account_product_fiscal_classification](account_product_fiscal_classification/) | 14.0.1.1.0 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Simplify taxes management for products
[account_product_fiscal_classification_test](account_product_fiscal_classification_test/) | 14.0.1.0.0 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | tests account_product_fiscal_classification module
[l10n_eu_oss](l10n_eu_oss/) | 14.0.1.3.0 |  | L10n EU OSS

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-invoice-reporting


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-invoice-reporting&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-invoice-reporting/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-invoice-reporting/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-invoice-reporting/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-invoice-reporting/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-invoice-reporting/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-invoice-reporting)
[![Translation Status](https://translation.odoo-community.org/widgets/account-invoice-reporting-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-invoice-reporting-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# account-invoice-reporting

Account invoice reports and dashboards

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_comment_template](account_comment_template/) | 14.0.2.0.0 |  | Comments templates on invoice documents
[account_invoice_line_report](account_invoice_line_report/) | 14.0.1.0.0 |  | New view to manage invoice lines information
[account_invoice_line_sale_line_position](account_invoice_line_sale_line_position/) | 14.0.1.0.0 |  | Adds the related sale line position on invoice line.
[account_invoice_production_lot](account_invoice_production_lot/) | 14.0.1.0.1 |  | Display delivered serial numbers in invoice
[account_invoice_report_due_list](account_invoice_report_due_list/) | 14.0.2.0.0 |  | Show multiple due data in invoice
[account_invoice_report_grouped_by_picking](account_invoice_report_grouped_by_picking/) | 14.0.1.2.0 |  | Print invoice lines grouped by picking
[account_invoice_report_grouped_by_picking_sale_mrp](account_invoice_report_grouped_by_picking_sale_mrp/) | 14.0.1.0.1 |  | Take into account BoM kits in invoice report grouped by picking
[account_invoice_report_hide_line](account_invoice_report_hide_line/) | 14.0.1.0.0 | <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Hide invoice lines from the PDF report if the unit price is 0
[account_invoice_report_utm_campaign](account_invoice_report_utm_campaign/) | 14.0.1.0.0 | <a href='https://github.com/nayatec'><img src='https://github.com/nayatec.png' width='32' height='32' style='border-radius:50%;' alt='nayatec'/></a> | Add the Campaign, Medium, and Source fields to the Invoice Analysis report.
[partner_time_to_pay](partner_time_to_pay/) | 14.0.1.0.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Add receivables and payables statistics to partners

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-invoicing


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Account invoicing
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-invoicing&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-invoicing/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-invoicing/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-invoicing/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-invoicing/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-invoicing/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-invoicing)
[![Translation Status](https://translation.odoo-community.org/widgets/account-invoicing-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-invoicing-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

This project aims to deal with modules related to account invoicing

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_billing](account_billing/) | 14.0.1.0.3 | <a href='https://github.com/Saran440'><img src='https://github.com/Saran440.png' width='32' height='32' style='border-radius:50%;' alt='Saran440'/></a> | Group invoice as billing before payment
[account_global_discount](account_global_discount/) | 14.0.1.1.0 |  | Account Global Discount
[account_invoice_alternate_payer](account_invoice_alternate_payer/) | 14.0.1.0.1 |  | Set a alternate payor/payee in invoices
[account_invoice_auto_send_by_email](account_invoice_auto_send_by_email/) | 14.0.1.0.1 |  | Invoice with the email transmit method are send automatically.
[account_invoice_base_invoicing_mode](account_invoice_base_invoicing_mode/) | 14.0.1.2.2 |  | Base module for handling multiple invoicing mode
[account_invoice_block_payment](account_invoice_block_payment/) | 14.0.1.0.0 |  | Module to block payment of invoices
[account_invoice_blocking](account_invoice_blocking/) | 14.0.1.0.1 |  | Set a blocking (No Follow-up) flag on invoices
[account_invoice_change_currency](account_invoice_change_currency/) | 14.0.2.0.0 | <a href='https://github.com/luisg123v'><img src='https://github.com/luisg123v.png' width='32' height='32' style='border-radius:50%;' alt='luisg123v'/></a> | Allows to change currency of Invoice by wizard
[account_invoice_check_picking_date](account_invoice_check_picking_date/) | 14.0.1.0.0 | <a href='https://github.com/carlosdauden'><img src='https://github.com/carlosdauden.png' width='32' height='32' style='border-radius:50%;' alt='carlosdauden'/></a> | Check if date of pickings match with invoice date
[account_invoice_check_total](account_invoice_check_total/) | 14.0.1.0.2 |  | Check if the verification total is equal to the bill's total
[account_invoice_date_due](account_invoice_date_due/) | 14.0.1.0.1 | <a href='https://github.com/luisg123v'><img src='https://github.com/luisg123v.png' width='32' height='32' style='border-radius:50%;' alt='luisg123v'/></a> <a href='https://github.com/joao-p-marques'><img src='https://github.com/joao-p-marques.png' width='32' height='32' style='border-radius:50%;' alt='joao-p-marques'/></a> | Update Invoice's Due Date
[account_invoice_discount_display_amount](account_invoice_discount_display_amount/) | 14.0.1.0.0 |  | Show total discount applied and total without discount on invoices.
[account_invoice_fiscal_position_update](account_invoice_fiscal_position_update/) | 14.0.1.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Changing the fiscal position of an invoice will auto-update invoice lines
[account_invoice_fixed_discount](account_invoice_fixed_discount/) | 14.0.1.0.4 |  | Allows to apply fixed amount discounts in invoices.
[account_invoice_force_number](account_invoice_force_number/) | 14.0.1.0.1 |  | Allows to force invoice numbering on specific invoices
[account_invoice_google_document_ai](account_invoice_google_document_ai/) | 14.0.1.0.0 |  | Allows to import data from document using Google Document AI
[account_invoice_google_document_ai_purchase](account_invoice_google_document_ai_purchase/) | 14.0.1.0.0 |  | Integration with purchase
[account_invoice_line_description](account_invoice_line_description/) | 14.0.1.0.1 |  | Account invoice line description
[account_invoice_line_sequence](account_invoice_line_sequence/) | 14.0.1.0.1 |  | Adds sequence field on invoice lines to manage its order.
[account_invoice_mass_sending](account_invoice_mass_sending/) | 14.0.2.0.1 | <a href='https://github.com/jguenat'><img src='https://github.com/jguenat.png' width='32' height='32' style='border-radius:50%;' alt='jguenat'/></a> | This addon adds a mass sending feature on invoices.
[account_invoice_merge](account_invoice_merge/) | 14.0.1.0.1 |  | Merge invoices in draft
[account_invoice_mode_at_shipping](account_invoice_mode_at_shipping/) | 14.0.1.2.0 |  | Create invoices automatically when goods are shipped.
[account_invoice_mode_daily](account_invoice_mode_daily/) | 14.0.1.0.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Create invoices automatically on a daily basis.
[account_invoice_mode_monthly](account_invoice_mode_monthly/) | 14.0.1.2.0 |  | Create invoices automatically on a monthly basis.
[account_invoice_mode_weekly](account_invoice_mode_weekly/) | 14.0.1.2.0 |  | Create invoices automatically on a weekly basis.
[account_invoice_origin_link](account_invoice_origin_link/) | 14.0.1.0.0 | <a href='https://github.com/GuillemCForgeFlow'><img src='https://github.com/GuillemCForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='GuillemCForgeFlow'/></a> | Add clickable link in invoice source document.
[account_invoice_partner](account_invoice_partner/) | 14.0.1.0.0 |  | Replace the partner by an invoice contact if found
[account_invoice_payment_retention](account_invoice_payment_retention/) | 14.0.1.2.0 |  | Account Invoice Payment Retention
[account_invoice_pricelist](account_invoice_pricelist/) | 14.0.1.1.0 |  | Add partner pricelist on invoices
[account_invoice_pricelist_sale](account_invoice_pricelist_sale/) | 14.0.1.0.0 |  | Module to fill pricelist from sales order in invoice.
[account_invoice_purchase_picking_selection](account_invoice_purchase_picking_selection/) | 14.0.1.0.1 |  | Autocomplete invoices lines by selecting the receptions originating from a purchase order.
[account_invoice_qr_code_sepa_payconiq](account_invoice_qr_code_sepa_payconiq/) | 14.0.1.0.0 |  | Allows to generate a qr code for Payconiq provider containing the url
[account_invoice_refund_line_selection](account_invoice_refund_line_selection/) | 14.0.1.0.3 |  | This module allows the user to refund specific lines in a invoice
[account_invoice_refund_link](account_invoice_refund_link/) | 14.0.1.0.5 |  | Show links between refunds and their originator invoices
[account_invoice_refund_reason](account_invoice_refund_reason/) | 14.0.1.1.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Account Invoice Refund Reason.
[account_invoice_refund_reason_skip_anglo_saxon](account_invoice_refund_reason_skip_anglo_saxon/) | 14.0.1.0.0 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Account Invoice Refund Reason.
[account_invoice_refund_reinvoice](account_invoice_refund_reinvoice/) | 14.0.1.0.0 |  | Allow to Reinvoice a Refund
[account_invoice_restrict_linked_so](account_invoice_restrict_linked_so/) | 14.0.1.0.1 |  | Restricts editing the Product, Quantity and Unit Price columns for invoice lines that originated in Sales Orders.
[account_invoice_sale_origin_link](account_invoice_sale_origin_link/) | 14.0.1.0.0 | <a href='https://github.com/GuillemCForgeFlow'><img src='https://github.com/GuillemCForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='GuillemCForgeFlow'/></a> | Add link to the Sale Order in invoice source document.
[account_invoice_search_by_reference](account_invoice_search_by_reference/) | 14.0.1.0.0 |  | Account invoice search by reference
[account_invoice_section_picking](account_invoice_section_picking/) | 14.0.1.0.0 |  | Extension of Acccount Invoice Section Sale Order to allow grouping of invoice lines according to delivery picking.
[account_invoice_section_sale_order](account_invoice_section_sale_order/) | 14.0.1.3.2 |  | For invoices targetting multiple sale order addsections with sale order name.
[account_invoice_supplier_ref_unique](account_invoice_supplier_ref_unique/) | 14.0.1.0.0 |  | Checks that supplier invoices are not entered twice
[account_invoice_supplier_self_invoice](account_invoice_supplier_self_invoice/) | 14.0.2.0.7 |  | Purchase Self Invoice
[account_invoice_supplierinfo_update](account_invoice_supplierinfo_update/) | 14.0.1.0.1 |  | In the supplier invoice, automatically updates all products whose unit price on the line is different from the supplier price
[account_invoice_supplierinfo_update_discount](account_invoice_supplierinfo_update_discount/) | 14.0.1.0.0 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | In the supplier invoice, automatically update all products whose discount on the line is different from the supplier discount
[account_invoice_tax_note](account_invoice_tax_note/) | 14.0.1.0.0 |  | Print tax notes on customer invoices
[account_invoice_tax_required](account_invoice_tax_required/) | 14.0.1.0.1 |  | This module adds functional a check on invoice to force user to set tax on invoice line.
[account_invoice_transmit_method](account_invoice_transmit_method/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Configure invoice transmit method (email, post, portal, ...)
[account_invoice_tree_currency](account_invoice_tree_currency/) | 14.0.1.0.0 |  | Show currencies in the invoice tree view
[account_invoice_triple_discount](account_invoice_triple_discount/) | 14.0.1.1.3 |  | Manage triple discount on invoice lines
[account_invoice_validation_queued](account_invoice_validation_queued/) | 14.0.1.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Enqueue account invoice validation
[account_invoice_view_payment](account_invoice_view_payment/) | 14.0.1.1.0 |  | Access to the payment from an invoice
[account_invoice_warn_message](account_invoice_warn_message/) | 14.0.1.0.0 |  | Add a popup warning on invoice to ensure warning is populated
[account_mail_autosubscribe](account_mail_autosubscribe/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Automatically subscribe partners to their company's invoices
[account_menu_invoice_refund](account_menu_invoice_refund/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | New invoice menu that combine invoices and refunds
[account_move_exception](account_move_exception/) | 14.0.1.0.0 |  | Custom exceptions on account move
[account_move_line_accounting_description](account_move_line_accounting_description/) | 14.0.1.0.1 |  | Adds an 'accounting description' on products
[account_move_line_accounting_description_purchase](account_move_line_accounting_description_purchase/) | 14.0.1.0.0 |  | Consider accounting description when invoicing purchase order
[account_move_line_accounting_description_sale](account_move_line_accounting_description_sale/) | 14.0.1.0.0 |  | Consider accounting description when invoicing sale order
[account_move_original_partner](account_move_original_partner/) | 14.0.1.0.0 |  | Display original customers when creating invoices from multiple sale orders.
[account_move_post_block](account_move_post_block/) | 14.0.1.0.1 |  | Account Move Post Block
[account_move_propagate_ref](account_move_propagate_ref/) | 14.0.1.0.1 |  | Propagate ref when reversing and recreating an accounting move
[account_move_substate](account_move_substate/) | 14.0.1.0.0 |  | Account Move Sub State
[account_move_tier_validation](account_move_tier_validation/) | 14.0.1.1.0 |  | Extends the functionality of Account Moves to support a tier validation process.
[account_move_tier_validation_approver](account_move_tier_validation_approver/) | 14.0.1.0.0 |  | Account Move Tier Validation Approver
[account_move_tier_validation_forward](account_move_tier_validation_forward/) | 14.0.1.0.0 |  | Account Move Tier Validation - Forward Option
[account_receipt_base](account_receipt_base/) | 14.0.1.0.0 |  | Base fields and methods for better Receipts Management.
[account_receipt_journal](account_receipt_journal/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Define and use journals dedicated to receipts
[account_receipt_print](account_receipt_print/) | 14.0.1.0.1 |  | Enable printing in sale and purchase receipts
[account_receipt_sale](account_receipt_sale/) | 14.0.1.0.1 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Generate receipts from sale orders
[account_refund_payment_term](account_refund_payment_term/) | 14.0.1.0.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Dedicated payment terms used for refunds
[accounting_partner_category](accounting_partner_category/) | 14.0.1.0.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Add tags on partner to helps accountant to select journal entries easley based on dedicated partner category
[product_supplierinfo_for_customer_invoice](product_supplierinfo_for_customer_invoice/) | 14.0.1.0.0 |  | Based on product_customer_code, this module loads in every account invoice the customer code defined in the product
[purchase_stock_picking_return_invoicing](purchase_stock_picking_return_invoicing/) | 14.0.1.2.1 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> <a href='https://github.com/MiquelRForgeFlow'><img src='https://github.com/MiquelRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='MiquelRForgeFlow'/></a> | Add an option to refund returned pickings
[sale_line_refund_to_invoice_qty](sale_line_refund_to_invoice_qty/) | 14.0.2.1.0 |  | Allow deciding whether refunded quantity should be considered as quantity to reinvoice
[sale_line_refund_to_invoice_qty_skip_anglo_saxon](sale_line_refund_to_invoice_qty_skip_anglo_saxon/) | 14.0.1.0.0 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Sale Line Refund To Invoice Qty skip anglo saxon.
[sale_order_invoicing_grouping_criteria](sale_order_invoicing_grouping_criteria/) | 14.0.1.0.1 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Sales order invoicing grouping criteria
[sale_order_invoicing_qty_percentage](sale_order_invoicing_qty_percentage/) | 14.0.1.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Sales order invoicing by percentage of the quantity
[sale_order_invoicing_queued](sale_order_invoicing_queued/) | 14.0.1.0.0 |  | Enqueue sales order invoicing
[sale_stock_picking_invoicing](sale_stock_picking_invoicing/) | 14.0.1.0.1 | <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | Sales Stock Picking Invocing
[sale_timesheet_invoice_description](sale_timesheet_invoice_description/) | 14.0.1.0.0 |  | Add timesheet details in invoice line
[stock_picking_invoicing](stock_picking_invoicing/) | 14.0.1.0.6 |  | Stock Picking Invoicing
[stock_picking_invoicing_incoterm](stock_picking_invoicing_incoterm/) | 14.0.1.0.0 |  | Stock Picking Invoicing Incoterm

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-payment


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-payment&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-payment/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-payment/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-payment/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-payment/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-payment/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-payment)
[![Translation Status](https://translation.odoo-community.org/widgets/account-payment-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-payment-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Odoo account payment modules

This project includes modules that handle payment related tasks

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_cash_discount_base](account_cash_discount_base/) | 14.0.1.0.0 |  | Account Cash Discount Base
[account_cash_discount_payment](account_cash_discount_payment/) | 14.0.1.0.2 |  | Account Cash Discount Payment
[account_cash_discount_reconcile_write_off](account_cash_discount_reconcile_write_off/) | 14.0.1.0.0 |  | Account Cash Discount Reconciliation Write off display
[account_cash_discount_write_off](account_cash_discount_write_off/) | 14.0.1.0.0 |  | Create an automatic writeoff for payment with discount on the payment order confirmation
[account_cash_invoice](account_cash_invoice/) | 14.0.1.3.0 |  | Pay and receive invoices from bank statements
[account_check_date](account_check_date/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Add check date on payment for check printing
[account_check_payee](account_check_payee/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Add payee on payment for check printing
[account_check_printing_report_base](account_check_printing_report_base/) | 14.0.1.0.0 |  | Account Check Printing Report Base
[account_check_printing_report_sslm102](account_check_printing_report_sslm102/) | 14.0.1.0.1 |  | Allows you to print SSLM102 lined checks.
[account_due_list](account_due_list/) | 14.0.1.2.0 |  | List of open credits and debits, with due date
[account_due_list_aging_comment](account_due_list_aging_comment/) | 14.0.1.0.0 |  | Account Due List Aging Comment
[account_due_list_days_overdue](account_due_list_days_overdue/) | 14.0.1.0.0 |  | Payments Due list days overdue
[account_due_list_edit_inline](account_due_list_edit_inline/) | 14.0.1.0.0 |  | Account List Inline Edit
[account_due_list_payment](account_due_list_payment/) | 14.0.1.0.1 |  | Allows you to make payments directly from the due list view
[account_due_list_payment_mode](account_due_list_payment_mode/) | 14.0.1.0.0 |  | Payment Due List Payment Mode
[account_financial_discount](account_financial_discount/) | 14.0.1.0.1 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Handle financial discounts for early payments
[account_payment_batch_process](account_payment_batch_process/) | 14.0.1.2.0 |  | Account Batch Payments Processing for Customers Invoices and Supplier Invoices
[account_payment_batch_process_discount](account_payment_batch_process_discount/) | 14.0.1.0.1 | <a href='https://github.com/mgosai'><img src='https://github.com/mgosai.png' width='32' height='32' style='border-radius:50%;' alt='mgosai'/></a> | Discount on batch payments
[account_payment_credit_card](account_payment_credit_card/) | 14.0.1.0.2 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Add support for credit card payments
[account_payment_line](account_payment_line/) | 14.0.1.0.0 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Payment Counterpart Lines
[account_payment_line_import](account_payment_line_import/) | 14.0.1.0.0 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Payment Counterpart Lines Import XLSX
[account_payment_multi_deduction](account_payment_multi_deduction/) | 14.0.1.1.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Payment Register with Multiple Deduction
[account_payment_paired_internal_transfer](account_payment_paired_internal_transfer/) | 14.0.1.0.1 |  | Crete internal transfers in one move.
[account_payment_promissory_note](account_payment_promissory_note/) | 14.0.1.0.0 |  | Account Payment Promissory Note
[account_payment_register_keep_amount](account_payment_register_keep_amount/) | 14.0.1.0.0 |  | Keep set amount during Payment registration.
[account_payment_return](account_payment_return/) | 14.0.1.0.8 |  | Manage the return of your payments
[account_payment_return_import](account_payment_return_import/) | 14.0.1.0.2 |  | This module adds a generic wizard to import payment returnfile formats. Is only the base to be extended by anothermodules
[account_payment_return_import_iso20022](account_payment_return_import_iso20022/) | 14.0.2.0.1 |  | This addon allows to import payment returns from ISO 20022 files like PAIN or CAMT.
[account_payment_term_discount](account_payment_term_discount/) | 14.0.1.1.7 | <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Account Payment Terms Discount
[account_payment_term_extension](account_payment_term_extension/) | 14.0.1.0.3 |  | Adds rounding, months, weeks and multiple payment days properties on payment term lines
[account_payment_term_partner_holiday](account_payment_term_partner_holiday/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Account Payment Term Partner Holiday
[account_payment_terminal](account_payment_terminal/) | 14.0.1.0.0 | <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | This addon allows to pay invoices using payment terminal
[account_payment_view_check_number](account_payment_view_check_number/) | 14.0.1.0.0 |  | Account Payment View Check Number
[account_payment_widget_amount](account_payment_widget_amount/) | 14.0.1.0.1 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Extends the payment widget to be able to choose the payment amount
[partner_aging](partner_aging/) | 14.0.1.0.4 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> | Aging as a view - invoices and credits
[partner_restrict_payment_acquirer](partner_restrict_payment_acquirer/) | 14.0.1.0.0 | <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Partner Restrict Payment Acquirer
[product_restrict_payment_acquirer](product_restrict_payment_acquirer/) | 14.0.1.0.0 | <a href='https://github.com/bearnard21'><img src='https://github.com/bearnard21.png' width='32' height='32' style='border-radius:50%;' alt='bearnard21'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Product Restrict Payment Acquirer

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/account-reconcile


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/account-reconcile&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/account-reconcile/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-reconcile/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/account-reconcile/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/account-reconcile/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/account-reconcile/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/account-reconcile)
[![Translation Status](https://translation.odoo-community.org/widgets/account-reconcile-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/account-reconcile-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# account-reconcile

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_bank_statement_reopen_skip_undo_reconciliation](account_bank_statement_reopen_skip_undo_reconciliation/) | 14.0.1.0.0 |  | When reopening a bank statement it will respect the reconciled entries.
[account_in_payment](account_in_payment/) | 14.0.1.0.0 |  | This module enables in-payment mode for your accounting
[account_mass_reconcile](account_mass_reconcile/) | 14.0.1.1.2 |  | Account Mass Reconcile
[account_mass_reconcile_as_job](account_mass_reconcile_as_job/) | 14.0.1.1.2 |  | Account Mass Reconcile as Jobs
[account_mass_reconcile_by_mrp_production](account_mass_reconcile_by_mrp_production/) | 14.0.1.0.0 |  | Allows to reconcile based on the MO line
[account_mass_reconcile_by_purchase_line](account_mass_reconcile_by_purchase_line/) | 14.0.1.0.0 |  | Allows to reconcile based on the PO line
[account_mass_reconcile_by_sale_line](account_mass_reconcile_by_sale_line/) | 14.0.1.0.0 |  | Allows to reconcile based on the SO line
[account_mass_reconcile_ref_deep_search](account_mass_reconcile_ref_deep_search/) | 14.0.1.0.0 |  | Mass Reconcile Ref Deep Search
[account_move_base_import](account_move_base_import/) | 14.0.1.0.1 |  | Journal Entry base import
[account_move_line_reconcile_manual](account_move_line_reconcile_manual/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Manually reconcile Journal Items
[account_move_reconcile_helper](account_move_reconcile_helper/) | 14.0.1.0.0 |  | Provides tools to facilitate reconciliation
[account_partner_reconcile](account_partner_reconcile/) | 14.0.1.0.1 |  | Account Partner Reconcile
[account_reconcile_exclude_account](account_reconcile_exclude_account/) | 14.0.1.0.0 | <a href='https://github.com/SirPyTech'><img src='https://github.com/SirPyTech.png' width='32' height='32' style='border-radius:50%;' alt='SirPyTech'/></a> | Allow to exclude journal items of specific accounts during reconciliation
[account_reconcile_model_strict_match_amount](account_reconcile_model_strict_match_amount/) | 14.0.1.0.0 |  | Restrict reconciliation propositions to matching amount parameter
[account_reconcile_payment_order](account_reconcile_payment_order/) | 14.0.2.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Automatically propose all lines generated from payment orders
[account_reconcile_reconciliation_date](account_reconcile_reconciliation_date/) | 14.0.1.0.1 |  | Track Reconciliation Date of Payments and Invoices
[account_reconcile_restrict_partner_mismatch](account_reconcile_restrict_partner_mismatch/) | 14.0.1.0.0 |  | Restrict reconciliation on receivable and payable accounts to the same partner
[account_reconciliation_widget](account_reconciliation_widget/) | 14.0.2.0.8 |  | Account reconciliation widget
[account_reconciliation_widget_limit_aml](account_reconciliation_widget_limit_aml/) | 14.0.1.0.0 |  | Filter all account move lines in reconciliation view
[bank_statement_check_number](bank_statement_check_number/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Add the check number in the bank statements

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/apps-store


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/apps-store&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/apps-store.svg?branch=14.0)](https://travis-ci.com/OCA/apps-store)
[![codecov](https://codecov.io/gh/OCA/apps-store/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/apps-store)
[![Translation Status](https://translation.odoo-community.org/widgets/apps-store-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/apps-store-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# apps-store

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[apps_download](apps_download/) | 14.0.1.0.1 |  | Product Download for Appstore
[apps_product_creator](apps_product_creator/) | 14.0.1.1.0 |  | Create a product variant (by version) for every module found in the Github repositories
[website_apps_store](website_apps_store/) | 14.0.1.3.1 |  | Website Apps Store

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/bank-payment


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# OCA banking payment addons for Odoo
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/bank-payment&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/bank-payment/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/bank-payment/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/bank-payment/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/bank-payment/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/bank-payment/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/bank-payment)
[![Translation Status](https://translation.odoo-community.org/widgets/bank-payment-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/bank-payment-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

This project focus on payment interface

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_banking_mandate](account_banking_mandate/) | 14.0.2.1.0 |  | Banking mandates
[account_banking_mandate_contact](account_banking_mandate_contact/) | 14.0.1.0.0 |  | Assign specific banking mandates in contact level
[account_banking_mandate_sale](account_banking_mandate_sale/) | 14.0.1.0.0 |  | Adds mandates on sale orders
[account_banking_pain_base](account_banking_pain_base/) | 14.0.2.1.3 |  | Base module for PAIN file generation
[account_banking_sepa_credit_transfer](account_banking_sepa_credit_transfer/) | 14.0.2.0.6 |  | Create SEPA XML files for Credit Transfers
[account_banking_sepa_direct_debit](account_banking_sepa_direct_debit/) | 14.0.2.1.3 |  | Create SEPA files for Direct Debit
[account_invoice_select_for_payment](account_invoice_select_for_payment/) | 14.0.1.1.0 |  | Account Invoice Select for Payment
[account_payment_mode](account_payment_mode/) | 14.0.1.1.0 |  | Account Payment Mode
[account_payment_mode_default_account](account_payment_mode_default_account/) | 14.0.1.0.0 |  | Set Receivable or Payable account according to payment mode
[account_payment_order](account_payment_order/) | 14.0.2.5.7 |  | Account Payment Order
[account_payment_order_grouped_output](account_payment_order_grouped_output/) | 14.0.1.0.2 |  | Account Payment Order - Generate grouped moves
[account_payment_order_lock_draft](account_payment_order_lock_draft/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> <a href='https://github.com/kaynnan'><img src='https://github.com/kaynnan.png' width='32' height='32' style='border-radius:50%;' alt='kaynnan'/></a> | Account Payment Order Lock Draft
[account_payment_order_notification](account_payment_order_notification/) | 14.0.1.6.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Account Payment Order Notification
[account_payment_order_return](account_payment_order_return/) | 14.0.1.0.2 |  | Account Payment Order Return
[account_payment_order_sequence_payment_mode](account_payment_order_sequence_payment_mode/) | 14.0.1.0.0 |  | Account Payment Order Sequence Payment Mode
[account_payment_order_tier_validation](account_payment_order_tier_validation/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Extends the functionality of Payment Orders to support a tier validation process.
[account_payment_order_vendor_email](account_payment_order_vendor_email/) | 14.0.2.0.0 |  | Account Payment Order Email
[account_payment_partner](account_payment_partner/) | 14.0.1.7.3 |  | Adds payment mode on partners and invoices
[account_payment_purchase](account_payment_purchase/) | 14.0.1.0.5 |  | Adds Bank Account and Payment Mode on Purchase Orders
[account_payment_purchase_stock](account_payment_purchase_stock/) | 14.0.1.0.1 |  | Integrate Account Payment Purchase with Stock
[account_payment_sale](account_payment_sale/) | 14.0.1.1.1 |  | Adds payment mode on sale orders

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/bank-statement-import


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# OCA bank statement import modules for Odoo
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/bank-statement-import&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/bank-statement-import/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/bank-statement-import/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/bank-statement-import/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/bank-statement-import/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/bank-statement-import/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/bank-statement-import)
[![Translation Status](https://translation.odoo-community.org/widgets/bank-statement-import-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/bank-statement-import-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

This repository hosts additionnal parsers and import features for bank statements.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_statement_import](account_statement_import/) | 14.0.3.3.3 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Import Statement Files
[account_statement_import_base](account_statement_import_base/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Base module for Bank Statement Import
[account_statement_import_camt](account_statement_import_camt/) | 14.0.1.2.1 |  | CAMT Format Bank Statements Import
[account_statement_import_camt54](account_statement_import_camt54/) | 14.0.1.1.0 |  | Bank Account Camt54 Import
[account_statement_import_file_reconciliation_widget](account_statement_import_file_reconciliation_widget/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Import Statement Files and Go Direct to Reconciliation
[account_statement_import_move_line](account_statement_import_move_line/) | 14.0.1.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Import journal items into bank statement
[account_statement_import_ofx](account_statement_import_ofx/) | 14.0.1.0.0 |  | Import OFX Bank Statement
[account_statement_import_ofx_by_acctid](account_statement_import_ofx_by_acctid/) | 14.0.1.0.0 |  | Import OFX Bank Statement by ACCTID
[account_statement_import_online](account_statement_import_online/) | 14.0.4.0.0 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Online bank statements update
[account_statement_import_online_paypal](account_statement_import_online_paypal/) | 14.0.1.0.1 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Online bank statements for PayPal.com
[account_statement_import_online_ponto](account_statement_import_online_ponto/) | 14.0.2.0.0 |  | Online Bank Statements: MyPonto.com
[account_statement_import_online_ponto_ing](account_statement_import_online_ponto_ing/) | 14.0.1.0.0 |  | Online Bank Statements: MyPonto.com ING customization
[account_statement_import_online_wise](account_statement_import_online_wise/) | 14.0.1.0.2 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Online bank statements for Wise.com (TransferWise.com)
[account_statement_import_paypal](account_statement_import_paypal/) | 14.0.1.0.1 |  | Import PayPal CSV files as Bank Statements in Odoo
[account_statement_import_sftp](account_statement_import_sftp/) | 14.0.1.0.0 | <a href='https://github.com/OCA'><img src='https://github.com/OCA.png' width='32' height='32' style='border-radius:50%;' alt='OCA'/></a> | Import bank statement from an SFTP server
[account_statement_import_txt_xlsx](account_statement_import_txt_xlsx/) | 14.0.3.2.1 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Import TXT/CSV or XLSX files as Bank Statements in Odoo

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/brand


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/brand&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/brand/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/brand/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/brand/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/brand/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/brand/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/brand)
[![Translation Status](https://translation.odoo-community.org/widgets/brand-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/brand-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# brand

Manage brands in Odoo

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_brand](account_brand/) | 14.0.1.0.2 | <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | Send branded invoices and refunds
[analytic_brand](analytic_brand/) | 14.0.1.0.0 | <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | This addon associate an analytic account to a brand that will be used as a default value where the brand is used if the analytic accounting is activated
[brand](brand/) | 14.0.1.0.3 | <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | This is a base addon for brand modules. It adds the brand object and its menu and define an abstract model to be inherited from branded objects
[brand_external_report_layout](brand_external_report_layout/) | 14.0.1.0.2 | <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | This module allows you to have a different layout by brand for your external reports.
[contract_brand](contract_brand/) | 14.0.1.0.1 | <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | This module allows you to manage branded contracts. It adds a brand field on the contract and propagate the value on the invoices.
[product_brand](product_brand/) | 14.0.1.1.3 |  | Product Brand Manager
[product_brand_multicompany](product_brand_multicompany/) | 14.0.1.0.0 |  | Define rules product brand's visibility by company
[product_brand_purchase](product_brand_purchase/) | 14.0.1.0.0 |  | This module allows to work with product_brand in purchase reports.
[product_brand_social_responsibility](product_brand_social_responsibility/) | 14.0.1.1.1 |  | Provide CSR info on brands.
[product_brand_tag](product_brand_tag/) | 14.0.1.1.1 |  | Add tags to product brand
[product_brand_tag_secondary](product_brand_tag_secondary/) | 14.0.1.0.0 |  | Add secondary tags to product brand for a second level of categorization.
[sale_brand](sale_brand/) | 14.0.1.0.2 | <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | Send branded sales orders

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/business-requirement


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/business-requirement&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/business-requirement/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/business-requirement/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/business-requirement/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/business-requirement/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/business-requirement/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/business-requirement)
[![Translation Status](https://translation.odoo-community.org/widgets/business-requirement-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/business-requirement-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# business-requirement

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[business_requirement](business_requirement/) | 14.0.1.2.1 |  | Manage the Business Requirements (stories, scenarios, gaps and test cases) for your customers
[business_requirement_crm](business_requirement_crm/) | 14.0.1.0.0 |  | Convert Leads to Business Requirement
[business_requirement_deliverable](business_requirement_deliverable/) | 14.0.1.1.1 |  | Manage the Business Requirement Deliverables for your customers
[business_requirement_sale](business_requirement_sale/) | 14.0.1.0.0 |  | Convert Business Requirement into Sales Orders
[business_requirement_sale_timesheet](business_requirement_sale_timesheet/) | 14.0.1.0.0 |  | Business Requirement Sale Timesheet

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/calendar


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/calendar&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/calendar/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/calendar/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/calendar/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/calendar/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/calendar/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/calendar)
[![Translation Status](https://translation.odoo-community.org/widgets/calendar-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/calendar-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Calendar modules for Odoo

Modules that extend Odoo calendar management tools

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[calendar_partner_color](calendar_partner_color/) | 14.0.0.1.0 | <a href='https://github.com/hparfr'><img src='https://github.com/hparfr.png' width='32' height='32' style='border-radius:50%;' alt='hparfr'/></a> | Adapt calendar color based on partner's color
[resource_booking](resource_booking/) | 14.0.1.3.4 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Manage appointments and resource booking

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/commission


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# commission
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/commission&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/commission/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/commission/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/commission/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/commission/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/commission/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/commission)
[![Translation Status](https://translation.odoo-community.org/widgets/commission-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/commission-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Comission modules

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[hr_commission](hr_commission/) | 14.0.1.0.0 |  | HR commissions
[sale_commission](sale_commission/) | 14.0.1.10.2 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Sales commissions
[sale_commission_advance](sale_commission_advance/) | 14.0.1.0.0 | <a href='https://github.com/ilyasprogrammer'><img src='https://github.com/ilyasprogrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasprogrammer'/></a> | Down payment invoice commission
[sale_commission_agent_restrict](sale_commission_agent_restrict/) | 14.0.2.0.2 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> | Sales Commissions Agent Restrict
[sale_commission_check_deposit](sale_commission_check_deposit/) | 14.0.1.0.2 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Sales commission check deposit
[sale_commission_delegated_partner](sale_commission_delegated_partner/) | 14.0.1.0.1 |  | Allow to delegate the invoices of agent to a delegate partner
[sale_commission_formula](sale_commission_formula/) | 14.0.1.0.0 |  | Sale commissions computed by formulas
[sale_commission_geo_assign](sale_commission_geo_assign/) | 14.0.1.1.3 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Assign agents to partners according to their location
[sale_commission_geo_assign_product_domain](sale_commission_geo_assign_product_domain/) | 14.0.1.3.2 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Bridge module between sale_commission_product_criteria_domain and sale_commission_geo_assign
[sale_commission_partial_settlement](sale_commission_partial_settlement/) | 14.0.2.0.1 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Sales commissions based on paid amount
[sale_commission_pricelist](sale_commission_pricelist/) | 14.0.1.0.0 |  | Sales commissions by pricelist
[sale_commission_product_criteria](sale_commission_product_criteria/) | 14.0.1.2.0 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Advanced commissions rules
[sale_commission_product_criteria_discount](sale_commission_product_criteria_discount/) | 14.0.1.0.3 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Advanced commissions rules with discount
[sale_commission_product_criteria_domain](sale_commission_product_criteria_domain/) | 14.0.1.1.0 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Sale Commission Product Criteria Domain
[sale_commission_queued](sale_commission_queued/) | 14.0.1.1.1 | <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> | Sales commissions queued
[sale_commission_salesman](sale_commission_salesman/) | 14.0.1.0.1 |  | Sales commissions from salesman
[sale_commission_settlement_report](sale_commission_settlement_report/) | 14.0.1.0.0 | <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Settings to customize the settlement report
[sale_quick_commission](sale_quick_commission/) | 14.0.1.0.0 |  | Makes modules compatible

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/community-data-files


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/community-data-files&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/community-data-files/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/community-data-files/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/community-data-files/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/community-data-files/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/community-data-files/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/community-data-files)
[![Translation Status](https://translation.odoo-community.org/widgets/community-data-files-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/community-data-files-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Community Data Files

This project is a collection of Odoo modules containing various data files that are too big to fit the official addons or the other Community projects.

Such data files may include for example tax tables, lists of ZIP codes, official activity nomenclatures...

This project is the continuation of OpenERP-Nomenclatures, which had a narrower scope limited to only official files provided by government agencies.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_payment_unece](account_payment_unece/) | 14.0.1.0.0 |  | UNECE nomenclature for the payment methods
[account_tax_unece](account_tax_unece/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | UNECE nomenclature for taxes
[base_bank_from_iban](base_bank_from_iban/) | 14.0.1.0.2 |  | Bank from IBAN
[base_currency_iso_4217](base_currency_iso_4217/) | 14.0.1.0.0 |  | Adds numeric code and full name to currencies, following the ISO 4217 specification
[base_iso3166](base_iso3166/) | 14.0.1.0.1 |  | ISO 3166
[base_unece](base_unece/) | 14.0.1.1.0 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Base module for UNECE code lists
[l10n_eu_nace](l10n_eu_nace/) | 14.0.1.0.1 |  | European NACE partner categories
[l10n_eu_product_adr](l10n_eu_product_adr/) | 14.0.1.1.0 |  | Allows to set appropriate danger class and components
[l10n_eu_product_adr_dangerous_goods](l10n_eu_product_adr_dangerous_goods/) | 14.0.1.0.0 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | l10n Eu Product Adr Dangerous Goods
[product_fao_fishing](product_fao_fishing/) | 14.0.1.0.1 |  | Set fishing areas and capture technology
[uom_unece](uom_unece/) | 14.0.1.0.0 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | UNECE nomenclature for the units of measure

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/connector


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/connector&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/connector/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/connector/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/connector/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/connector)
[![Translation Status](https://translation.odoo-community.org/widgets/connector-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/connector-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# connector

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[component](component/) | 14.0.1.2.0 | <a href='https://github.com/guewen'><img src='https://github.com/guewen.png' width='32' height='32' style='border-radius:50%;' alt='guewen'/></a> | Add capabilities to register and use decoupled components, as an alternative to model classes
[component_event](component_event/) | 14.0.1.0.4 |  | Components Events
[connector](connector/) | 14.0.1.1.4 |  | Connector
[connector_base_product](connector_base_product/) | 14.0.1.0.0 |  | Connector Base Product
[test_component](test_component/) | 14.0.1.0.0 | <a href='https://github.com/guewen'><img src='https://github.com/guewen.png' width='32' height='32' style='border-radius:50%;' alt='guewen'/></a> | Automated tests for Components, do not install.
[test_connector](test_connector/) | 14.0.1.0.0 |  | Automated tests for Connector, do not install.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/connector-cmis


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/connector-cmis&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/connector-cmis/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector-cmis/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/connector-cmis/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector-cmis/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/connector-cmis/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/connector-cmis)
[![Translation Status](https://translation.odoo-community.org/widgets/connector-cmis-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/connector-cmis-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# CMIS Connector

Integration with an external CMIS

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[cmis](cmis/) | 14.0.1.0.1 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Connect Odoo with a CMIS server

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/connector-ecommerce


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/connector-ecommerce&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/connector-ecommerce.svg?branch=14.0)](https://travis-ci.com/OCA/connector-ecommerce)
[![codecov](https://codecov.io/gh/OCA/connector-ecommerce/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/connector-ecommerce)
[![Translation Status](https://translation.odoo-community.org/widgets/connector-ecommerce-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/connector-ecommerce-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# connector-ecommerce

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[connector_ecommerce](connector_ecommerce/) | 14.0.1.0.2 |  | Connector for E-Commerce

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/connector-interfaces


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/connector-interfaces&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/connector-interfaces/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector-interfaces/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/connector-interfaces/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector-interfaces/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/connector-interfaces/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/connector-interfaces)
[![Translation Status](https://translation.odoo-community.org/widgets/connector-interfaces-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/connector-interfaces-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Odoo connector interfaces

Additionl tools for connecting external services and manage import/export of data

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[connector_importer](connector_importer/) | 14.0.2.8.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | This module takes care of import sessions.
[connector_importer_demo](connector_importer_demo/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Demo module for Connector Importer.
[connector_importer_product](connector_importer_product/) | 14.0.2.3.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Ease definition of product imports using `connector_importer`.
[connector_importer_source_sftp](connector_importer_source_sftp/) | 14.0.1.1.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Add import source capable of loading files from SFTP.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/connector-prestashop


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/connector-prestashop&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/connector-prestashop/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector-prestashop/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/connector-prestashop/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector-prestashop/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/connector-prestashop/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/connector-prestashop)
[![Translation Status](https://translation.odoo-community.org/widgets/connector-prestashop-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/connector-prestashop-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# connector-prestashop

Module around Prestashop

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[connector_prestashop](connector_prestashop/) | 14.0.2.0.2 |  | PrestaShop-Odoo connector
[connector_prestashop_environment](connector_prestashop_environment/) | 14.0.1.0.0 |  | Connector Prestashop Environment

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/connector-telephony


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/connector-telephony&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/connector-telephony/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector-telephony/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/connector-telephony/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/connector-telephony/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/connector-telephony/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/connector-telephony)
[![Translation Status](https://translation.odoo-community.org/widgets/connector-telephony-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/connector-telephony-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# connector-telephony

Tools for telephony services and phone number rendering

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[asterisk_click2dial](asterisk_click2dial/) | 14.0.2.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Asterisk-Odoo connector
[base_phone](base_phone/) | 14.0.1.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Validate phone numbers
[connector_voicent](connector_voicent/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Connect Odoo with Voicent
[crm_phone](crm_phone/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Improve phone support in CRM
[event_phone](event_phone/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Validate phone numbers in Events
[hr_phone](hr_phone/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Validate phone numbers in HR
[hr_recruitment_phone](hr_recruitment_phone/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Validate phone numbers in HR Recruitment
[sms_no_alter_body](sms_no_alter_body/) | 14.0.1.0.0 |  | Avoid sms formatting between html and text
[sms_no_automatic_delete](sms_no_automatic_delete/) | 14.0.1.1.0 |  | Avoid automatic delete of sended sms
[sms_ovh_http](sms_ovh_http/) | 14.0.1.0.3 | <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> | Send sms using ovh http API

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/contract


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/contract&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/contract/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/contract/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/contract/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/contract/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/contract/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/contract)
[![Translation Status](https://translation.odoo-community.org/widgets/contract-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/contract-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# contract

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[agreement](agreement/) | 14.0.1.1.1 | <a href='https://github.com/ygol'><img src='https://github.com/ygol.png' width='32' height='32' style='border-radius:50%;' alt='ygol'/></a> <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Adds an agreement object
[agreement_account](agreement_account/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Agreement on invoices
[agreement_legal](agreement_legal/) | 14.0.2.4.3 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/ygol'><img src='https://github.com/ygol.png' width='32' height='32' style='border-radius:50%;' alt='ygol'/></a> | Manage Agreements, LOI and Contracts
[agreement_legal_sale](agreement_legal_sale/) | 14.0.1.0.1 | <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Create an agreement when the sale order is confirmed
[agreement_maintenance](agreement_maintenance/) | 14.0.1.2.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage maintenance agreements and contracts
[agreement_mrp](agreement_mrp/) | 14.0.1.0.0 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Link manufacturing orders to an agreement
[agreement_project](agreement_project/) | 14.0.1.0.0 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> <a href='https://github.com/ygol'><img src='https://github.com/ygol.png' width='32' height='32' style='border-radius:50%;' alt='ygol'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Link projects to an agreement
[agreement_repair](agreement_repair/) | 14.0.1.0.0 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Link repair orders to an agreement
[agreement_sale](agreement_sale/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Agreement on sales
[agreement_serviceprofile](agreement_serviceprofile/) | 14.0.1.1.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Adds an Agreement Service Profile object
[agreement_stock](agreement_stock/) | 14.0.1.0.1 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Link picking to an agreement
[agreement_tier_validation](agreement_tier_validation/) | 14.0.1.0.1 |  | Extends the functionality of Agreement to support a tier validation process.
[contract](contract/) | 14.0.2.14.1 |  | Recurring - Contracts Management
[contract_delivery_zone](contract_delivery_zone/) | 14.0.1.0.0 |  | Allows to remind the delivery zone defined on the partner on contract level.
[contract_invoice_start_end_dates](contract_invoice_start_end_dates/) | 14.0.1.0.0 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> | Contract Invoice Start End Dates
[contract_mandate](contract_mandate/) | 14.0.1.0.1 |  | Mandate in contracts and their invoices
[contract_payment_mode](contract_payment_mode/) | 14.0.1.1.2 |  | Payment mode in contracts and their invoices
[contract_queue_job](contract_queue_job/) | 14.0.1.0.0 | <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> <a href='https://github.com/BurkhalterY'><img src='https://github.com/BurkhalterY.png' width='32' height='32' style='border-radius:50%;' alt='BurkhalterY'/></a> | This addon make contract invoicing cron plan each contract in a job instead of creating all invoices in one transaction
[contract_sale](contract_sale/) | 14.0.1.2.0 |  | Contract from Sale
[contract_sale_generation](contract_sale_generation/) | 14.0.1.0.2 |  | Contracts Management - Recurring Sales
[contract_sale_tag](contract_sale_tag/) | 14.0.1.0.1 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to transmit contract tags to sale order (through sale_generation)
[contract_split](contract_split/) | 14.0.1.0.0 |  | Split contract
[contract_update_last_date_invoiced](contract_update_last_date_invoiced/) | 14.0.1.0.0 |  | This module allows to update the last date invoiced if invoices are deleted.
[contract_variable_qty_prorated](contract_variable_qty_prorated/) | 14.0.1.0.0 | <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | This module adds a formula to compute prorated quantity to invoice as extension of the module contract_variable_quantity
[contract_variable_quantity](contract_variable_quantity/) | 14.0.1.0.0 |  | Variable quantity in contract recurrent invoicing
[product_contract](product_contract/) | 14.0.1.2.0 | <a href='https://github.com/sbejaoui'><img src='https://github.com/sbejaoui.png' width='32' height='32' style='border-radius:50%;' alt='sbejaoui'/></a> | Recurring - Product Contract
[subscription_oca](subscription_oca/) | 14.0.2.0.0 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Generate recurring invoices.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/cooperative


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/cooperative&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/cooperative/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/cooperative/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/cooperative/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/cooperative/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/cooperative/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/cooperative)
[![Translation Status](https://translation.odoo-community.org/widgets/cooperative-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/cooperative-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Cooperative

Modules related to a cooperative registry (subscribtion requests, share transfer, ...).

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[cooperator](cooperator/) | 14.0.2.1.1 |  | Manage your cooperators
[cooperator_portal](cooperator_portal/) | 14.0.1.0.2 |  | Show cooperator information in the website portal
[cooperator_website](cooperator_website/) | 14.0.1.1.4 |  | This module adds the cooperator subscription form allowing to subscribe for shares online.
[l10n_be_cooperator](l10n_be_cooperator/) | 14.0.1.2.7 |  | Cooperators Belgium Localization
[l10n_be_cooperator_national_number](l10n_be_cooperator_national_number/) | 14.0.1.1.0 |  | Ask for Belgian National Number in Cooperative Subscription Request.
[l10n_be_cooperator_portal](l10n_be_cooperator_portal/) | 14.0.1.0.0 |  | Give access to Tax Shelter Report in the portal.
[l10n_es_cooperator](l10n_es_cooperator/) | 14.0.0.1.3 |  | Cooperator localization for Spain

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/credit-control


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/credit-control&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/credit-control/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/credit-control/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/credit-control/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/credit-control/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/credit-control/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/credit-control)
[![Translation Status](https://translation.odoo-community.org/widgets/credit-control-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/credit-control-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# credit-control

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_credit_control](account_credit_control/) | 14.0.1.5.0 |  | Account Credit Control
[account_financial_risk](account_financial_risk/) | 14.0.2.2.2 | <a href='https://github.com/carlosdauden'><img src='https://github.com/carlosdauden.png' width='32' height='32' style='border-radius:50%;' alt='carlosdauden'/></a> | Manage customer risk
[account_invoice_overdue_reminder](account_invoice_overdue_reminder/) | 14.0.1.5.2 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Simple mail/letter/phone overdue customer invoice reminder
[account_invoice_overdue_warn](account_invoice_overdue_warn/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Show warning on customer form view if it has overdue invoices
[account_invoice_overdue_warn_sale](account_invoice_overdue_warn_sale/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Show overdue warning on sale order form view
[account_payment_return_financial_risk](account_payment_return_financial_risk/) | 14.0.1.0.0 |  | Partner Payment Return Risk
[partner_risk_insurance](partner_risk_insurance/) | 14.0.1.1.0 | <a href='https://github.com/Daniel-CA'><img src='https://github.com/Daniel-CA.png' width='32' height='32' style='border-radius:50%;' alt='Daniel-CA'/></a> <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> <a href='https://github.com/omar7r'><img src='https://github.com/omar7r.png' width='32' height='32' style='border-radius:50%;' alt='omar7r'/></a> <a href='https://github.com/Tardo'><img src='https://github.com/Tardo.png' width='32' height='32' style='border-radius:50%;' alt='Tardo'/></a> | Risk insurance partner information
[partner_risk_insurance_security](partner_risk_insurance_security/) | 14.0.1.0.0 | <a href='https://github.com/toita86'><img src='https://github.com/toita86.png' width='32' height='32' style='border-radius:50%;' alt='toita86'/></a> | Risk insurance partner information are accessible onlybeing part of the Full Access to Credit Policy State group
[sale_financial_risk](sale_financial_risk/) | 14.0.1.3.1 |  | Manage partner risk in sales orders
[sale_financial_risk_info](sale_financial_risk_info/) | 14.0.1.1.0 |  | Adds risk consumption info in sales orders.
[stock_financial_risk](stock_financial_risk/) | 14.0.1.0.1 |  | Manage partner risk in stock moves

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/crm


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/crm&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/crm/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/crm/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/crm/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/crm/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/crm/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/crm)
[![Translation Status](https://translation.odoo-community.org/widgets/crm-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/crm-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# crm

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[crm_claim](crm_claim/) | 14.0.1.1.0 |  | Track your customers/vendors claims and grievances.
[crm_claim_code](crm_claim_code/) | 14.0.1.0.0 |  | Sequential Code for Claims
[crm_claim_type](crm_claim_type/) | 14.0.1.0.0 |  | Claim types for CRM
[crm_industry](crm_industry/) | 14.0.1.0.0 |  | Link leads/opportunities to industries
[crm_l10n_eu_nace](crm_l10n_eu_nace/) | 14.0.1.0.0 |  | European NACE categories in CRM
[crm_lead_code](crm_lead_code/) | 14.0.1.0.0 |  | Sequential Code for Leads / Opportunities
[crm_lead_currency](crm_lead_currency/) | 14.0.1.0.1 | <a href='https://github.com/luisg123v'><img src='https://github.com/luisg123v.png' width='32' height='32' style='border-radius:50%;' alt='luisg123v'/></a> | On leads/opportunities, add the amount in the customer's currency.
[crm_lead_firstname](crm_lead_firstname/) | 14.0.1.0.2 |  | Specify split names for contacts in leads
[crm_lead_search_archive](crm_lead_search_archive/) | 14.0.1.0.1 | <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Add a filter to search both in active/archive lead
[crm_lead_vat](crm_lead_vat/) | 14.0.1.1.0 |  | Add VAT field to leads
[crm_location](crm_location/) | 14.0.1.0.0 |  | CRM location
[crm_location_nuts](crm_location_nuts/) | 14.0.1.0.1 |  | NUTS Regions in CRM
[crm_phone_extension](crm_phone_extension/) | 14.0.1.0.1 | <a href='https://github.com/bizzappdev'><img src='https://github.com/bizzappdev.png' width='32' height='32' style='border-radius:50%;' alt='bizzappdev'/></a> | CRM Phone Number Extension
[crm_phonecall](crm_phonecall/) | 14.0.1.1.0 |  | CRM Phone Calls
[crm_phonecall_summary_predefined](crm_phonecall_summary_predefined/) | 14.0.1.0.0 |  | Allows to choose from a defined summary list
[crm_project](crm_project/) | 14.0.1.1.0 |  | Create Tasks from Leads/Opportunities
[crm_security_group](crm_security_group/) | 14.0.1.1.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Add new group in Sales to show only CRM
[crm_stage_probability](crm_stage_probability/) | 14.0.1.0.0 |  | Define fixed probability on the stages
[marketing_crm_partner](marketing_crm_partner/) | 14.0.1.0.1 |  | Copy tracking fields from leads to partners

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/crowdfunding


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/crowdfunding&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/crowdfunding/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/crowdfunding/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/crowdfunding/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/crowdfunding/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/crowdfunding/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/crowdfunding)
[![Translation Status](https://translation.odoo-community.org/widgets/crowdfunding-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/crowdfunding-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# crowdfunding

crowdfunding

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[crowdfunding](crowdfunding/) | 14.0.1.3.1 | <a href='https://github.com/hbrunn'><img src='https://github.com/hbrunn.png' width='32' height='32' style='border-radius:50%;' alt='hbrunn'/></a> | Turn Odoo into a platform for crowdfunding
[crowdfunding_claim](crowdfunding_claim/) | 14.0.1.1.0 | <a href='https://github.com/hbrunn'><img src='https://github.com/hbrunn.png' width='32' height='32' style='border-radius:50%;' alt='hbrunn'/></a> | Allow portal users to claim challenges
[crowdfunding_demo](crowdfunding_demo/) | 14.0.1.0.1 | <a href='https://github.com/hbrunn'><img src='https://github.com/hbrunn.png' width='32' height='32' style='border-radius:50%;' alt='hbrunn'/></a> | Installs demo data to have crowdfunding up and running on runbot
[crowdfunding_public_pledge](crowdfunding_public_pledge/) | 14.0.1.0.0 | <a href='https://github.com/hbrunn'><img src='https://github.com/hbrunn.png' width='32' height='32' style='border-radius:50%;' alt='hbrunn'/></a> | Allow users to mark their pledges as public

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/currency


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/currency&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/currency/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/currency/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/currency/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/currency/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/currency/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/currency)
[![Translation Status](https://translation.odoo-community.org/widgets/currency-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/currency-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# currency

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_cryptocurrency](account_cryptocurrency/) | 14.0.1.0.2 |  | Manage cryptocurrencies
[currency_monthly_rate](currency_monthly_rate/) | 14.0.1.1.1 |  | Currency Monthly Rate
[currency_old_rate_notify](currency_old_rate_notify/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Notify accounting managers when currency rates are too old
[currency_rate_inverted](currency_rate_inverted/) | 14.0.1.0.2 |  | Allows to maintain an exchange rate using the inversion method
[currency_rate_update](currency_rate_update/) | 14.0.1.3.2 |  | Update exchange rates using OCA modules
[currency_rate_update_cmc](currency_rate_update_cmc/) | 14.0.1.0.0 |  | Allows to download crypto currency exchange rates from Coin Market Cap
[currency_rate_update_transferwise](currency_rate_update_transferwise/) | 14.0.1.0.0 |  | Update exchange rates using TransferWise.com
[currency_rate_update_xe](currency_rate_update_xe/) | 14.0.1.0.0 |  | Update exchange rates using XE.com

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/data-protection


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/data-protection&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/data-protection.svg?branch=14.0)](https://travis-ci.com/OCA/data-protection)
[![codecov](https://codecov.io/gh/OCA/data-protection/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/data-protection)
[![Translation Status](https://translation.odoo-community.org/widgets/data-protection-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/data-protection-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# data-protection

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[privacy](privacy/) | 14.0.1.0.0 |  | Provides data privacy and protection features to comply to regulations, such as GDPR.
[privacy_consent](privacy_consent/) | 14.0.1.1.0 |  | Allow people to explicitly accept or reject inclusion in some activity, GDPR compliant

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/ddmrp


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# DDMRP
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/ddmrp&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/ddmrp/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/ddmrp/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/ddmrp/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/ddmrp/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/ddmrp/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/ddmrp)
[![Translation Status](https://translation.odoo-community.org/widgets/ddmrp-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/ddmrp-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Demand Driven Material Requirements Planning implementation for Odoo.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[ddmrp](ddmrp/) | 14.0.1.24.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Demand Driven Material Requirements Planning
[ddmrp_adjustment](ddmrp_adjustment/) | 14.0.1.5.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Allow to apply factor adjustments to buffers.
[ddmrp_chatter](ddmrp_chatter/) | 14.0.1.0.1 |  | Adds chatter and activities to stock buffers.
[ddmrp_coverage_days](ddmrp_coverage_days/) | 14.0.1.2.0 |  | Implements Coverage Days.
[ddmrp_cron_actions_as_job](ddmrp_cron_actions_as_job/) | 14.0.1.0.0 |  | Run DDMRP Buffer Calculation as jobs
[ddmrp_exclude_moves_adu_calc](ddmrp_exclude_moves_adu_calc/) | 14.0.1.0.1 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Define additional rules to exclude certain moves from ADU calculation
[ddmrp_history](ddmrp_history/) | 14.0.1.3.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Allow to store historical data of DDMRP buffers.
[ddmrp_packaging](ddmrp_packaging/) | 14.0.1.1.0 |  | DDMRP integration with packaging
[ddmrp_product_replace](ddmrp_product_replace/) | 14.0.1.2.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Provides a assisting tool for product replacement.
[ddmrp_purchase_hide_onhand_status](ddmrp_purchase_hide_onhand_status/) | 14.0.1.0.1 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Replace purchase onhand status with smart button.
[ddmrp_report_part_flow_index](ddmrp_report_part_flow_index/) | 14.0.1.3.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Provides the DDMRP Parts Flow Index Report
[ddmrp_warning](ddmrp_warning/) | 14.0.1.4.1 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Adds configuration warnings on stock buffers.
[stock_buffer_capacity_limit](stock_buffer_capacity_limit/) | 14.0.1.1.0 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Ensures that the limits of storage are never surpassed
[stock_buffer_route](stock_buffer_route/) | 14.0.1.3.0 |  | Allows to force a route to be used when procuring from Stock Buffers
[stock_buffer_sales_analysis](stock_buffer_sales_analysis/) | 14.0.1.0.0 |  | Allows to access the Sales Analysis from Stock Buffers

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/delivery-carrier


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# delivery-carrier
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/delivery-carrier&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/delivery-carrier/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/delivery-carrier/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/delivery-carrier/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/delivery-carrier/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/delivery-carrier/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/delivery-carrier)
[![Translation Status](https://translation.odoo-community.org/widgets/delivery-carrier-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/delivery-carrier-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Repository for Delivery Carriers implementations

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_delivery_carrier_files](base_delivery_carrier_files/) | 14.0.1.0.2 |  | Base module for creation of delivery carrier files
[base_delivery_carrier_label](base_delivery_carrier_label/) | 14.0.1.3.1 |  | Base module for carrier labels
[carrier_account_environment](carrier_account_environment/) | 14.0.1.0.1 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> | Configure carriers with server_environment_files
[delivery_auto_refresh](delivery_auto_refresh/) | 14.0.1.1.4 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Auto-refresh delivery price in sales orders
[delivery_carrier_agency](delivery_carrier_agency/) | 14.0.1.0.1 |  | Add a model for Carrier Agencies
[delivery_carrier_category](delivery_carrier_category/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Adds a category to delivery carriers in order to help users classifying them
[delivery_carrier_city](delivery_carrier_city/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Integrates delivery with base_address_city
[delivery_carrier_customer_info](delivery_carrier_customer_info/) | 14.0.1.0.0 |  | Send delivery notice to the shipper from any operation.
[delivery_carrier_default_tracking_url](delivery_carrier_default_tracking_url/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Adds the default tracking url on delivery carrier
[delivery_carrier_deposit](delivery_carrier_deposit/) | 14.0.2.0.0 |  | Create deposit slips
[delivery_carrier_info](delivery_carrier_info/) | 14.0.1.0.1 |  | Add code and description on carrier
[delivery_carrier_label_batch](delivery_carrier_label_batch/) | 14.0.1.1.1 |  | Carrier labels - Stock Batch Picking (link)
[delivery_carrier_location](delivery_carrier_location/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Integrates delivery with base_location
[delivery_carrier_multi_zip](delivery_carrier_multi_zip/) | 14.0.1.0.0 |  | Multiple ZIP intervals for the same delivery method
[delivery_carrier_package_measure_required](delivery_carrier_package_measure_required/) | 14.0.1.0.2 |  | Allow the configuration of which package measurements are required on a delivery carrier basis.
[delivery_carrier_partner](delivery_carrier_partner/) | 14.0.1.0.0 |  | Add a partner in the delivery carrier
[delivery_carrier_pricelist](delivery_carrier_pricelist/) | 14.0.1.0.2 |  | Compute method method fees based on the product's pricelist.
[delivery_carrier_return_barcode_pattern](delivery_carrier_return_barcode_pattern/) | 14.0.1.0.1 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Allow to define a return barcode pattern on delivery methods
[delivery_correos_express](delivery_correos_express/) | 14.0.1.0.1 |  | Delivery Carrier implementation for Correos Express using their API
[delivery_cttexpress](delivery_cttexpress/) | 14.0.1.0.1 |  | Delivery Carrier implementation for CTT Express API
[delivery_free_fee_removal](delivery_free_fee_removal/) | 14.0.1.0.0 |  | Hide free fee lines on sales orders
[delivery_multi_destination](delivery_multi_destination/) | 14.0.1.1.3 |  | Multiple destinations for the same delivery method
[delivery_package_fee](delivery_package_fee/) | 14.0.1.0.3 |  | Add fees on delivered packages on shipping methods
[delivery_package_number](delivery_package_number/) | 14.0.1.2.1 |  | Set or compute number of packages for a picking
[delivery_packaging_archive](delivery_packaging_archive/) | 14.0.1.0.1 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | This module allows archiving a delivery packaging
[delivery_postlogistics](delivery_postlogistics/) | 14.0.1.1.0 |  | Print PostLogistics shipping labels using the Barcode web service
[delivery_postlogistics_dangerous_goods](delivery_postlogistics_dangerous_goods/) | 14.0.1.0.0 |  | Declare dangerous goods when generating postlogistics labels
[delivery_postlogistics_server_env](delivery_postlogistics_server_env/) | 14.0.1.0.0 |  | Server Environment layer for Delivery Postlogistics
[delivery_price_collection_cost](delivery_price_collection_cost/) | 14.0.1.0.0 |  | Add delivery collection costs as a separate line in the SO
[delivery_price_collection_cost_product_domain](delivery_price_collection_cost_product_domain/) | 14.0.1.0.1 |  | Bridge module between Delivery Collection Cost and Product Domain
[delivery_price_method](delivery_price_method/) | 14.0.1.0.1 |  | Provides fields to be able to contemplate the tracking statesand also adds a global fields
[delivery_price_product_domain](delivery_price_product_domain/) | 14.0.1.0.4 | <a href='https://github.com/solo4games'><img src='https://github.com/solo4games.png' width='32' height='32' style='border-radius:50%;' alt='solo4games'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Apply domain to product in shipping charges rules
[delivery_price_rule_untaxed](delivery_price_rule_untaxed/) | 14.0.1.0.3 | <a href='https://github.com/AshishHirapara'><img src='https://github.com/AshishHirapara.png' width='32' height='32' style='border-radius:50%;' alt='AshishHirapara'/></a> | Add untaxed amount to variables for price delivery price rule
[delivery_purchase](delivery_purchase/) | 14.0.1.3.0 |  | Delivery costs in purchases
[delivery_purchase_label](delivery_purchase_label/) | 14.0.1.1.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Allows printing carrier delivery labels for a dropshipping vendor.
[delivery_roulier](delivery_roulier/) | 14.0.1.1.0 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> | Integration of multiple carriers
[delivery_roulier_chronopost_fr](delivery_roulier_chronopost_fr/) | 14.0.1.0.1 |  | Delivery Chronopost France
[delivery_roulier_dpd_fr](delivery_roulier_dpd_fr/) | 14.0.1.0.0 |  | Generate Labels for DPD
[delivery_roulier_laposte_fr](delivery_roulier_laposte_fr/) | 14.0.1.2.0 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> | Generate Label for La Poste/Colissimo
[delivery_roulier_option](delivery_roulier_option/) | 14.0.1.0.0 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> | Add options to roulier modules
[delivery_schenker](delivery_schenker/) | 14.0.2.2.1 |  | Delivery Carrier implementation for DB Schenker API
[delivery_schenker_picking_volume](delivery_schenker_picking_volume/) | 14.0.1.2.0 |  | Glue module between delivery_schenker and stock_picking_volumeWith this module the transmitted volume is changed,it uses the computed volume from stock_picking_volume
[delivery_schenker_quant_package_dimension](delivery_schenker_quant_package_dimension/) | 14.0.2.0.1 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Glue module between delivery_schenker and stock_quant_package_dimensionWith this module the transmitted package volume is changed,it uses the computed volume from stock_quant_package_dimension.Also the dimensions length, width and height of a package getting added to the request
[delivery_send_to_shipper_at_operation](delivery_send_to_shipper_at_operation/) | 14.0.1.1.0 |  | Send delivery notice to the shipper from any operation.
[delivery_state](delivery_state/) | 14.0.3.0.0 |  | Provides fields to be able to contemplate the tracking statesand also adds a global fields
[delivery_tnt_oca](delivery_tnt_oca/) | 14.0.1.2.5 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Integrate TNT webservice
[delivery_ups_oca](delivery_ups_oca/) | 14.0.1.0.1 |  | Integrate UPS webservice
[partner_default_delivery_carrier](partner_default_delivery_carrier/) | 14.0.1.0.0 | <a href='https://github.com/SilvioC2C'><img src='https://github.com/SilvioC2C.png' width='32' height='32' style='border-radius:50%;' alt='SilvioC2C'/></a> | Allows defining default delivery methods for partners
[partner_delivery_zone](partner_delivery_zone/) | 14.0.1.1.1 |  | Set on partners a zone for delivery goods
[server_environment_delivery](server_environment_delivery/) | 14.0.1.0.0 |  | Configure prod environment for delivery carriers
[stock_picking_carrier_from_rule](stock_picking_carrier_from_rule/) | 14.0.1.0.0 |  | Set the carrier on picking if the stock rule used has a partner address set with a delivery method.
[stock_picking_delivery_link](stock_picking_delivery_link/) | 14.0.1.0.0 |  | Adds link to the delivery on all intermediate operations.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/dms


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/dms&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/dms/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/dms/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/dms/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/dms/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/dms/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/dms)
[![Translation Status](https://translation.odoo-community.org/widgets/dms-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/dms-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Document Management System modules for Odoo

OCA modules for DMS

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[dms](dms/) | 14.0.4.10.2 |  | Document Management System for Odoo
[dms_action](dms_action/) | 14.0.1.0.0 |  | Allow to add actions on DMS
[dms_field](dms_field/) | 14.0.1.0.2 |  | Create DMS View and allow to use them inside a record
[dms_storage](dms_storage/) | 14.0.1.0.1 |  | Integrate DMS with external Storages

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/donation


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/donation&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/donation/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/donation/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/donation/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/donation/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/donation/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/donation)
[![Translation Status](https://translation.odoo-community.org/widgets/donation-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/donation-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# donation

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[donation](donation/) | 14.0.1.8.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Manage donations
[donation_base](donation_base/) | 14.0.1.4.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Base module for donations
[donation_direct_debit](donation_direct_debit/) | 14.0.1.2.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Auto-generate direct debit order on donation validation
[donation_recurring](donation_recurring/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Manage recurring donations
[donation_sale](donation_sale/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Manage donations in sale orders
[product_analytic_donation](product_analytic_donation/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Glue module between donation and product_analytic

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/e-commerce


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Odoo E-Commerce Modules
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/e-commerce&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/e-commerce/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/e-commerce/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/e-commerce/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/e-commerce/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/e-commerce/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/e-commerce)
[![Translation Status](https://translation.odoo-community.org/widgets/e-commerce-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/e-commerce-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Modules aiming to support e-commerce specific needs. This includes all the new website_sale related modules.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[product_template_multi_link](product_template_multi_link/) | 14.0.1.3.0 |  | Product Multi Links (Template)
[product_template_multi_link_date_span](product_template_multi_link_date_span/) | 14.0.1.1.0 |  | Add an optional date span for when a link is active.
[product_variant_multi_link](product_variant_multi_link/) | 14.0.1.1.0 |  | Product Multi Links (Variant)
[website_sale_ajaxify_cart](website_sale_ajaxify_cart/) | 14.0.1.0.1 | <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | eCommerce Ajaxify cartr
[website_sale_attribute_filter_form_submit](website_sale_attribute_filter_form_submit/) | 14.0.1.0.0 |  | Allow to apply manually the filters on the e-commerce
[website_sale_attribute_filter_multiselect](website_sale_attribute_filter_multiselect/) | 14.0.1.0.0 |  | Add multiselect display type for product and new filter for it
[website_sale_attribute_filter_price](website_sale_attribute_filter_price/) | 14.0.1.0.1 | <a href='https://github.com/Tardo'><img src='https://github.com/Tardo.png' width='32' height='32' style='border-radius:50%;' alt='Tardo'/></a> | A price filter for website sale
[website_sale_b2x_alt_price](website_sale_b2x_alt_price/) | 14.0.1.0.0 | <a href='https://github.com/Yajo'><img src='https://github.com/Yajo.png' width='32' height='32' style='border-radius:50%;' alt='Yajo'/></a> | Display prices with(out) taxes in eCommerce, complementing normal mode
[website_sale_barcode_search](website_sale_barcode_search/) | 14.0.1.0.0 |  | It improve website product search adding search by barcode
[website_sale_cart_expire](website_sale_cart_expire/) | 14.0.1.0.2 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Expire abandoned carts
[website_sale_category_breadcrumb](website_sale_category_breadcrumb/) | 14.0.1.0.1 | <a href='https://github.com/Rad0van'><img src='https://github.com/Rad0van.png' width='32' height='32' style='border-radius:50%;' alt='Rad0van'/></a> | Displays Product Category Breadcrumb(s) in eCommerce
[website_sale_charge_payment_fee](website_sale_charge_payment_fee/) | 14.0.1.0.0 | <a href='https://github.com/miguel-S73'><img src='https://github.com/miguel-S73.png' width='32' height='32' style='border-radius:50%;' alt='miguel-S73'/></a> | Payment fee charged to customer
[website_sale_checkout_country_vat](website_sale_checkout_country_vat/) | 14.0.1.0.1 |  | Autocomplete VAT in checkout process
[website_sale_checkout_skip_payment](website_sale_checkout_skip_payment/) | 14.0.1.2.0 |  | Skip payment for logged users in checkout process
[website_sale_delivery_group](website_sale_delivery_group/) | 14.0.1.0.1 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Provides a way to group shipping methods
[website_sale_filter_product_brand](website_sale_filter_product_brand/) | 14.0.1.0.2 |  | Website Sale Filter Product Brand
[website_sale_hide_empty_category](website_sale_hide_empty_category/) | 14.0.1.0.0 |  | Hide any Product Categories that are empty
[website_sale_hide_price](website_sale_hide_price/) | 14.0.1.1.0 |  | Hide product prices on the shop
[website_sale_infinite_scroll](website_sale_infinite_scroll/) | 14.0.1.0.2 | <a href='https://github.com/dessanhemrayev'><img src='https://github.com/dessanhemrayev.png' width='32' height='32' style='border-radius:50%;' alt='dessanhemrayev'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | eCommerce Infinite Scroll
[website_sale_invoice_address](website_sale_invoice_address/) | 14.0.1.0.1 |  | Set e-Commerce sale orders invoice address as in backend
[website_sale_order_type](website_sale_order_type/) | 14.0.1.0.0 | <a href='https://github.com/joao-p-marques'><img src='https://github.com/joao-p-marques.png' width='32' height='32' style='border-radius:50%;' alt='joao-p-marques'/></a> | This module allows sale_order_type to work with website_sale.
[website_sale_payment_term_acquirer](website_sale_payment_term_acquirer/) | 14.0.1.0.1 | <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | eCommerce Payment Term Acquirer
[website_sale_product_assortment](website_sale_product_assortment/) | 14.0.1.0.2 | <a href='https://github.com/CarlosRoca13'><img src='https://github.com/CarlosRoca13.png' width='32' height='32' style='border-radius:50%;' alt='CarlosRoca13'/></a> | Use product assortments to display products available on e-commerce.
[website_sale_product_attachment](website_sale_product_attachment/) | 14.0.1.0.0 | <a href='https://github.com/Yajo'><img src='https://github.com/Yajo.png' width='32' height='32' style='border-radius:50%;' alt='Yajo'/></a> | Let visitors download attachments from a product page
[website_sale_product_attribute_filter_category](website_sale_product_attribute_filter_category/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Allow group attributes in shop by categories
[website_sale_product_attribute_filter_visibility](website_sale_product_attribute_filter_visibility/) | 14.0.1.0.0 |  | Allow hide any attributes in shop attributes filter
[website_sale_product_attribute_value_filter_existing](website_sale_product_attribute_value_filter_existing/) | 14.0.1.0.0 |  | Allow hide attributes values not used in variants
[website_sale_product_brand](website_sale_product_brand/) | 14.0.1.1.0 |  | Product Brand Filtering in Website
[website_sale_product_description](website_sale_product_description/) | 14.0.1.1.0 |  | Shows custom e-Commerce description for products
[website_sale_product_detail_attribute_image](website_sale_product_detail_attribute_image/) | 14.0.1.0.0 |  | Display attributes images in shop product detail
[website_sale_product_detail_attribute_value_image](website_sale_product_detail_attribute_value_image/) | 14.0.1.0.0 |  | Display attributes values images in shop product detail
[website_sale_product_item_cart_custom_qty](website_sale_product_item_cart_custom_qty/) | 14.0.1.1.0 | <a href='https://github.com/CarlosRoca13'><img src='https://github.com/CarlosRoca13.png' width='32' height='32' style='border-radius:50%;' alt='CarlosRoca13'/></a> | Allows to add to cart from product items a custom quantity.
[website_sale_product_minimal_price](website_sale_product_minimal_price/) | 14.0.1.0.0 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Display minimal price for products that has variants
[website_sale_product_name_fixed_height](website_sale_product_name_fixed_height/) | 14.0.1.0.0 |  | This module lets user set for each website how many lines of description to display in /shop page
[website_sale_product_reference_displayed](website_sale_product_reference_displayed/) | 14.0.1.0.0 |  | Display product reference in e-commerce
[website_sale_require_legal](website_sale_require_legal/) | 14.0.1.0.0 |  | Force the user to accept legal tems to buy in the web shop
[website_sale_require_login](website_sale_require_login/) | 14.0.1.0.0 |  | Force users to login for buying
[website_sale_show_company_data](website_sale_show_company_data/) | 14.0.1.0.0 |  | Show commercial partner data if any
[website_sale_stock_available](website_sale_stock_available/) | 14.0.1.0.0 |  | Display 'Available to promise' in shop online instead 'Quantity On Hand'
[website_sale_stock_list_preview](website_sale_stock_list_preview/) | 14.0.1.0.0 |  | Show the stock of products on the product previews
[website_sale_stock_provisioning_date](website_sale_stock_provisioning_date/) | 14.0.1.0.0 |  | Display provisioning date for a product in shop online
[website_sale_suggest_create_account](website_sale_suggest_create_account/) | 14.0.1.0.1 |  | Suggest users to create an account when buying in the website
[website_sale_tax_toggle](website_sale_tax_toggle/) | 14.0.1.0.0 |  | Allow display price in Shop with or without taxes
[website_sale_wishlist_keep](website_sale_wishlist_keep/) | 14.0.1.0.0 |  | Allows to add products to my cart but keep it in my wishlist"

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/e-learning


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/e-learning&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/e-learning/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/e-learning/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/e-learning/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/e-learning/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/e-learning/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/e-learning)
[![Translation Status](https://translation.odoo-community.org/widgets/e-learning-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/e-learning-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# e-learning

e-learning

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[website_slide_no_index](website_slide_no_index/) | 14.0.1.0.0 | <a href='https://github.com/peluko00'><img src='https://github.com/peluko00.png' width='32' height='32' style='border-radius:50%;' alt='peluko00'/></a> | Prevent indexing unpublished courses on website

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/edi


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/edi&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/edi/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/edi/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/edi/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/edi/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/edi/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/edi)
[![Translation Status](https://translation.odoo-community.org/widgets/edi-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/edi-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# edi

Electronic Data Interchange modules

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_einvoice_generate](account_einvoice_generate/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Technical module to generate PDF invoices with embedded XML file
[account_invoice_download](account_invoice_download/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Auto-download supplier invoices and import them
[account_invoice_download_ovh](account_invoice_download_ovh/) | 14.0.1.1.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Get OVH Invoice via the API
[account_invoice_download_scaleway](account_invoice_download_scaleway/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Get Scaleway Invoices via the API
[account_invoice_export](account_invoice_export/) | 14.0.1.2.5 |  | Account Invoice Export
[account_invoice_export_server_env](account_invoice_export_server_env/) | 14.0.1.0.0 |  | Server environment for Account Invoice Export
[account_invoice_facturx](account_invoice_facturx/) | 14.0.1.1.3 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Generate Factur-X/ZUGFeRD customer invoices
[account_invoice_facturx_py3o](account_invoice_facturx_py3o/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Generate Factur-X invoices with Py3o reporting engine
[account_invoice_import](account_invoice_import/) | 14.0.3.5.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Import supplier invoices/refunds as PDF or XML files
[account_invoice_import_facturx](account_invoice_import_facturx/) | 14.0.1.0.2 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Import Factur-X/ZUGFeRD supplier invoices/refunds
[account_invoice_import_invoice2data](account_invoice_import_invoice2data/) | 14.0.2.4.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> <a href='https://github.com/bosd'><img src='https://github.com/bosd.png' width='32' height='32' style='border-radius:50%;' alt='bosd'/></a> | Import supplier invoices using the invoice2data lib
[account_invoice_import_simple_pdf](account_invoice_import_simple_pdf/) | 14.0.4.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Import simple PDF vendor bills
[account_invoice_import_ubl](account_invoice_import_ubl/) | 14.0.1.0.1 |  | Import UBL XML supplier invoices/refunds
[account_invoice_ubl](account_invoice_ubl/) | 14.0.1.0.3 |  | Generate UBL XML file for customer invoices/refunds
[account_invoice_ubl_email_attachment](account_invoice_ubl_email_attachment/) | 14.0.1.0.0 |  | Automatically adds the UBL file to the email.
[account_invoice_ubl_peppol](account_invoice_ubl_peppol/) | 14.0.1.0.2 |  | Generate invoices in PEPPOL 3.0 BIS dialect
[base_business_document_import](base_business_document_import/) | 14.0.3.2.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Provides technical tools to import sale orders or supplier invoices
[base_business_document_import_phone](base_business_document_import_phone/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Use phone numbers to match partners upon import of business documents
[base_ebill_payment_contract](base_ebill_payment_contract/) | 14.0.1.1.2 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Base for managing e-billing contracts
[base_edi](base_edi/) | 14.0.1.1.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Base module to aggregate EDI features.
[base_facturx](base_facturx/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Base module for Factur-X/ZUGFeRD
[base_ubl](base_ubl/) | 14.0.1.8.2 |  | Base module for Universal Business Language (UBL)
[base_ubl_payment](base_ubl_payment/) | 14.0.1.0.0 |  | Payment-related code for Universal Business Language (UBL)
[edi_account_invoice_import](edi_account_invoice_import/) | 14.0.1.1.0 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Plug account_invoice_import into EDI machinery.
[edi_account_oca](edi_account_oca/) | 14.0.1.2.0 |  | Define EDI Configuration for Account Moves
[edi_backend_partner_oca](edi_backend_partner_oca/) | 14.0.1.0.1 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | add the a partner field in EDI backend
[edi_endpoint_oca](edi_endpoint_oca/) | 14.0.1.5.2 |  | Base module allowing configuration of custom endpoints for EDI framework.
[edi_exchange_template_oca](edi_exchange_template_oca/) | 14.0.1.6.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Allows definition of exchanges via templates.
[edi_exchange_template_party_data](edi_exchange_template_party_data/) | 14.0.1.0.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Glue module betweeb edi_exchange_template and edi_party_data
[edi_oca](edi_oca/) | 14.0.1.27.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Define backends, exchange types, exchange records, basic automation and views for handling EDI exchanges.
[edi_party_data_oca](edi_party_data_oca/) | 14.0.1.1.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Allow to configure and retrieve party information for EDI exchanges.
[edi_pdf2data_oca](edi_pdf2data_oca/) | 14.0.1.0.1 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Module that allows to import data from a pdf
[edi_purchase_oca](edi_purchase_oca/) | 14.0.1.1.0 |  | Define EDI Configuration for Purchase Orders
[edi_purchase_ubl_output_oca](edi_purchase_ubl_output_oca/) | 14.0.1.1.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Handle outbound exchanges for purchases.
[edi_sale_endpoint](edi_sale_endpoint/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Glue module between edi_sale_oca and edi_endpoint_oca.
[edi_sale_input_oca](edi_sale_input_oca/) | 14.0.1.2.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Process incoming sale orders with the EDI framework.
[edi_sale_oca](edi_sale_oca/) | 14.0.2.2.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Configuration and special behaviors for EDI on sales.
[edi_sale_order_import](edi_sale_order_import/) | 14.0.2.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | MODULE DEPRECATED: use `edi_sale_oca`. Plug sale_order_import into EDI machinery.
[edi_sale_order_import_ubl](edi_sale_order_import_ubl/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Plug sale_order_import_ubl into EDI machinery.
[edi_sale_order_import_ubl_endpoint](edi_sale_order_import_ubl_endpoint/) | 14.0.1.1.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Provide a default endpoint to import SO in UBL format.
[edi_sale_ubl_input_oca](edi_sale_ubl_input_oca/) | 14.0.1.1.0 |  | Configuration and special behaviors for EDI on sales.
[edi_sale_ubl_oca](edi_sale_ubl_oca/) | 14.0.1.1.0 |  | Configuration and special behaviors for EDI on sales.
[edi_sale_ubl_output_oca](edi_sale_ubl_output_oca/) | 14.0.1.1.0 |  | Configuration and special behaviors for EDI on sales.
[edi_stock_oca](edi_stock_oca/) | 14.0.1.1.0 |  | Define EDI Configuration for Stock
[edi_storage_oca](edi_storage_oca/) | 14.0.1.8.1 |  | Base module to allow exchanging files via storage backend (eg: SFTP).
[edi_ubl_oca](edi_ubl_oca/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Define EDI backend type for UBL.
[edi_voxel_oca](edi_voxel_oca/) | 14.0.1.0.0 |  | Base module for connecting with Voxel
[edi_webservice_oca](edi_webservice_oca/) | 14.0.1.4.1 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Defines webservice integration from EDI Exchange records
[edi_xml_oca](edi_xml_oca/) | 14.0.1.1.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Base module for EDI exchange using XML files.
[partner_identification_import](partner_identification_import/) | 14.0.1.0.1 |  | Provides partner matching on extra ID
[pdf_helper](pdf_helper/) | 14.0.2.0.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Provides helpers to work w/ PDFs
[product_import](product_import/) | 14.0.1.3.0 |  | Import product catalogues
[product_import_ubl](product_import_ubl/) | 14.0.1.2.1 |  | Import UBL XML catalogue files
[purchase_order_ubl](purchase_order_ubl/) | 14.0.1.2.0 |  | Embed UBL XML file inside the PDF purchase order
[purchase_order_ubl_py3o](purchase_order_ubl_py3o/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Generate UBL purchase orders with Py3o reporting engine
[purchase_stock_ubl](purchase_stock_ubl/) | 14.0.1.0.0 |  | Glue module for Purchase Order UBL and Stock/Inventory
[sale_order_customer_free_ref](sale_order_customer_free_ref/) | 14.0.1.0.1 |  | Splits the Customer Reference on sale orders into two fields. An Id and a Free reference. The existing field is transformed into a computed one.
[sale_order_import](sale_order_import/) | 14.0.1.6.0 |  | Import RFQ or sale orders from files
[sale_order_import_ubl](sale_order_import_ubl/) | 14.0.1.4.1 |  | Import UBL XML sale order files
[sale_order_import_ubl_customer_free_ref](sale_order_import_ubl_customer_free_ref/) | 14.0.1.1.0 |  | Extract CustomerReference from sale UBL
[sale_order_import_ubl_line_customer_ref](sale_order_import_ubl_line_customer_ref/) | 14.0.1.0.2 |  | Extract specific customer reference for each order line
[sale_order_packaging_import](sale_order_packaging_import/) | 14.0.1.1.1 |  | Import the packaging on the sale order line
[sale_order_ubl](sale_order_ubl/) | 14.0.1.1.1 |  | Embed UBL XML file inside the PDF quotation

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/edi-framework


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/edi-framework&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/edi-framework/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/edi-framework/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/edi-framework/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/edi-framework/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/edi-framework/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/edi-framework)
[![Translation Status](https://translation.odoo-community.org/widgets/edi-framework-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/edi-framework-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# edi-framework

{'TODO': 'add repo description.'}

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[edi_record_metadata_oca](edi_record_metadata_oca/) | 14.0.1.2.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Allow to store metadata for related records.
[edi_state_oca](edi_state_oca/) | 14.0.1.0.2 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Allow to assign specific EDI states to related records.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/event


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/event&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/event/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/event/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/event/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/event/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/event/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/event)
[![Translation Status](https://translation.odoo-community.org/widgets/event-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/event-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Event management addons for Odoo

This repository includes all modules relative to event management that extends current functionality in Odoo: - Link with projects and plan them. - Add images to events. - Allow nested events. - ...

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[event_badge_design](event_badge_design/) | 14.0.1.0.1 |  | Allows you to customize event badges
[event_contact](event_contact/) | 14.0.1.0.0 |  | Add contacts to event and event type
[event_mail](event_mail/) | 14.0.1.0.0 |  | Mail settings in events
[event_project](event_project/) | 14.0.1.0.0 |  | Event project
[event_registration_cancel_reason](event_registration_cancel_reason/) | 14.0.1.0.0 |  | Reasons for event registrations cancellations
[event_registration_mass_mailing](event_registration_mass_mailing/) | 14.0.1.0.0 |  | Put event registrations emails into mailing lists
[event_registration_multi_qty](event_registration_multi_qty/) | 14.0.1.0.0 |  | Allow registration grouped by quantities
[event_registration_partner_unique](event_registration_partner_unique/) | 14.0.1.0.1 |  | Enforces 1 registration per partner and event
[event_registration_qr_code](event_registration_qr_code/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Automatically generate unique QR Codes for each registration
[event_sale_registration_multi_qty](event_sale_registration_multi_qty/) | 14.0.1.0.0 |  | Allows sell registrations with more than one attendee
[event_sale_session](event_sale_session/) | 14.0.1.0.3 |  | Sessions sales in events
[event_session](event_session/) | 14.0.1.1.0 |  | Sessions in events
[event_session_registration_multi_qty](event_session_registration_multi_qty/) | 14.0.1.0.0 |  | Allow registration grouped by quantities in sessions
[partner_event](partner_event/) | 14.0.1.0.1 |  | Link partner to events
[website_event_no_index](website_event_no_index/) | 14.0.1.0.0 | <a href='https://github.com/peluko00'><img src='https://github.com/peluko00.png' width='32' height='32' style='border-radius:50%;' alt='peluko00'/></a> | Prevent indexing unpublished event on website
[website_event_questions_by_ticket](website_event_questions_by_ticket/) | 14.0.1.0.0 |  | Events Questions conditional to the chosen ticket
[website_event_questions_template](website_event_questions_template/) | 14.0.1.0.0 |  | Set question templates for events
[website_event_require_login](website_event_require_login/) | 14.0.1.0.1 |  | Website Event Require Login

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/field-service


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/field-service&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/field-service/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/field-service/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/field-service/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/field-service/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/field-service/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/field-service)
[![Translation Status](https://translation.odoo-community.org/widgets/field-service-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/field-service-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# field-service

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_territory](base_territory/) | 14.0.1.0.1 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | This module allows you to define territories, branches, districts and regions to be used for Field Service operations or Sales.
[fieldservice](fieldservice/) | 14.0.1.30.1 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage Field Service Locations, Workers and Orders
[fieldservice_account](fieldservice_account/) | 14.0.1.3.0 | <a href='https://github.com/osimallen'><img src='https://github.com/osimallen.png' width='32' height='32' style='border-radius:50%;' alt='osimallen'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Track invoices linked to Field Service orders
[fieldservice_account_analytic](fieldservice_account_analytic/) | 14.0.1.0.1 | <a href='https://github.com/osimallen'><img src='https://github.com/osimallen.png' width='32' height='32' style='border-radius:50%;' alt='osimallen'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Track analytic accounts on Field Service locations and orders
[fieldservice_account_payment](fieldservice_account_payment/) | 14.0.1.0.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Allow workers to collect payments from the order.
[fieldservice_activity](fieldservice_activity/) | 14.0.1.3.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> | Field Service Activities are a set of actions that need to be performed on a service order
[fieldservice_agreement](fieldservice_agreement/) | 14.0.1.1.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Manage Field Service agreements and contracts
[fieldservice_calendar](fieldservice_calendar/) | 14.0.1.1.0 | <a href='https://github.com/hparfr'><img src='https://github.com/hparfr.png' width='32' height='32' style='border-radius:50%;' alt='hparfr'/></a> | Add calendar to FSM Orders
[fieldservice_change_management](fieldservice_change_management/) | 14.0.1.0.1 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Manage Change Logs on Locations
[fieldservice_crm](fieldservice_crm/) | 14.0.1.2.0 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Create Field Service orders from the CRM
[fieldservice_delivery](fieldservice_delivery/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Select delivery methods and carriers on Field Service orders
[fieldservice_distribution](fieldservice_distribution/) | 14.0.1.0.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage your distribution structure
[fieldservice_equipment_stock](fieldservice_equipment_stock/) | 14.0.1.1.0 | <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> | Integrate stock operations with your field service equipments
[fieldservice_equipment_type](fieldservice_equipment_type/) | 14.0.1.0.0 |  | Field Service Equipment Type
[fieldservice_fleet](fieldservice_fleet/) | 14.0.1.0.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> | Link Field Service vehicles with Odoo Fleet
[fieldservice_geoengine](fieldservice_geoengine/) | 14.0.1.3.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Display Field Service locations on a map with Open Street Map
[fieldservice_google_map](fieldservice_google_map/) | 14.0.1.1.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | This module displays map views on the order and location using Google Map View module.
[fieldservice_google_marker_icon_picker](fieldservice_google_marker_icon_picker/) | 14.0.1.1.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | This module displays google marker icon picker based on apply widget on field
[fieldservice_isp_account](fieldservice_isp_account/) | 14.0.1.0.4 | <a href='https://github.com/osimallen'><img src='https://github.com/osimallen.png' width='32' height='32' style='border-radius:50%;' alt='osimallen'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Invoice Field Service orders based on employee time or contractor costs
[fieldservice_isp_flow](fieldservice_isp_flow/) | 14.0.1.0.0 | <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> | Field Service workflow for Internet Service Providers
[fieldservice_location_builder](fieldservice_location_builder/) | 14.0.1.0.1 | <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Adds a tool to help build out Location Hierarchies
[fieldservice_maintenance](fieldservice_maintenance/) | 14.0.1.0.2 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Integrate Field Service orders with maintenance requests
[fieldservice_partner_multi_relation](fieldservice_partner_multi_relation/) | 14.0.1.0.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage relations between contacts, companies and locations
[fieldservice_project](fieldservice_project/) | 14.0.1.0.1 |  | Create field service orders from a project or project task
[fieldservice_purchase](fieldservice_purchase/) | 14.0.1.0.1 | <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> | Manage FSM Purchases
[fieldservice_recurring](fieldservice_recurring/) | 14.0.3.4.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> | Manage recurring Field Service orders
[fieldservice_repair](fieldservice_repair/) | 14.0.1.0.0 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Integrate Field Service orders with MRP repair orders
[fieldservice_route](fieldservice_route/) | 14.0.1.1.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Organize the routes of each day.
[fieldservice_sale](fieldservice_sale/) | 14.0.2.3.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> | Sell field services.
[fieldservice_sale_recurring](fieldservice_sale_recurring/) | 14.0.2.1.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> | Sell recurring field services.
[fieldservice_sale_stock](fieldservice_sale_stock/) | 14.0.1.0.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> | Sell stockable items linked to field service orders.
[fieldservice_size](fieldservice_size/) | 14.0.1.0.2 | <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> | Manage Sizes for Field Service Locations and Orders
[fieldservice_skill](fieldservice_skill/) | 14.0.1.0.0 | <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage your Field Service workers skills
[fieldservice_stage_server_action](fieldservice_stage_server_action/) | 14.0.1.0.2 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> | Execute server actions when reaching a Field Service stage
[fieldservice_stage_validation](fieldservice_stage_validation/) | 14.0.1.1.1 | <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Validate input data when reaching a Field Service stage
[fieldservice_stock](fieldservice_stock/) | 14.0.1.2.2 | <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> | Integrate the logistics operations with Field Service
[fieldservice_stock_account](fieldservice_stock_account/) | 14.0.1.0.1 | <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Invoice inventory items delivered with Field Service orders
[fieldservice_stock_account_analytic](fieldservice_stock_account_analytic/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Track costs of delivered items with analytic accounting
[fieldservice_stock_request](fieldservice_stock_request/) | 14.0.1.0.0 | <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> | Integrate Stock Requests with Field Service Orders
[fieldservice_substatus](fieldservice_substatus/) | 14.0.1.1.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Add sub-statuses to Field Service orders
[fieldservice_survey](fieldservice_survey/) | 14.0.1.0.0 |  | This module enable integration the fieldservice app with survey
[fieldservice_timeline](fieldservice_timeline/) | 14.0.1.4.1 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | This module is a display timeline view of the Field Service order in Odoo.
[fieldservice_vehicle](fieldservice_vehicle/) | 14.0.1.0.1 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage Field Service vehicles and assign drivers
[fieldservice_vehicle_stock](fieldservice_vehicle_stock/) | 14.0.1.1.1 | <a href='https://github.com/brian10048'><img src='https://github.com/brian10048.png' width='32' height='32' style='border-radius:50%;' alt='brian10048'/></a> <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Track inventory of Field Service vehicles
[fieldservice_vehicle_stock_request](fieldservice_vehicle_stock_request/) | 14.0.1.0.0 | <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Link Stock Requests with Field Service Vehicle Inventory

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/fleet


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/fleet&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/fleet/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/fleet/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/fleet/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/fleet/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/fleet/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/fleet)
[![Translation Status](https://translation.odoo-community.org/widgets/fleet-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/fleet-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Fleet

Addons for Fleet management

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[fleet_vehicle_calendar_year](fleet_vehicle_calendar_year/) | 14.0.1.0.1 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module extends the fleet management functionality. Allows the registration of the vehicle's calendar year.
[fleet_vehicle_capacity](fleet_vehicle_capacity/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Add capacity fields to vehicles
[fleet_vehicle_category](fleet_vehicle_category/) | 14.0.1.1.1 |  | Add category definition for vehicles.
[fleet_vehicle_fuel_capacity](fleet_vehicle_fuel_capacity/) | 14.0.1.0.1 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module extends the functionality of fleet management. It allows the registration of a vehicle's fuel capacity.
[fleet_vehicle_fuel_type_ethanol](fleet_vehicle_fuel_type_ethanol/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module extends the fleet management functionality. This adds ethanol as another type of fuel to be used by a vehicle in the fleet.
[fleet_vehicle_history_date_end](fleet_vehicle_history_date_end/) | 14.0.1.0.0 | <a href='https://github.com/mamcode'><img src='https://github.com/mamcode.png' width='32' height='32' style='border-radius:50%;' alt='mamcode'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Automatically assign date end in vehicle history when a new driver is assigned.
[fleet_vehicle_inspection](fleet_vehicle_inspection/) | 14.0.3.1.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module extends the Fleet module allowing the registration of vehicle entry and exit inspections.
[fleet_vehicle_inspection_template](fleet_vehicle_inspection_template/) | 14.0.1.0.1 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module extend module fleet_vehicle_inspection enable inspection templates feature
[fleet_vehicle_license_plate_alt](fleet_vehicle_license_plate_alt/) | 14.0.1.0.1 | <a href='https://github.com/mamcode'><img src='https://github.com/mamcode.png' width='32' height='32' style='border-radius:50%;' alt='mamcode'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Add a new field in the vehicle, to store an alternative license plate.
[fleet_vehicle_log_fuel](fleet_vehicle_log_fuel/) | 14.0.2.0.0 |  | Add Log Fuels for your vehicles.
[fleet_vehicle_notebook](fleet_vehicle_notebook/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module provides an empty notebook for the vehicle form.
[fleet_vehicle_ownership](fleet_vehicle_ownership/) | 14.0.1.0.0 |  | Add vehicle ownership, linking partners to vehicles
[fleet_vehicle_pivot_graph](fleet_vehicle_pivot_graph/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module extends the fleet management functionality. Adds the pivot table and graph view to the fleet vehicles.
[fleet_vehicle_purchase](fleet_vehicle_purchase/) | 14.0.1.0.1 |  | Allow to integrate Purcase with Fleet Vehicles
[fleet_vehicle_service_calendar](fleet_vehicle_service_calendar/) | 14.0.1.0.0 | <a href='https://github.com/mamcode'><img src='https://github.com/mamcode.png' width='32' height='32' style='border-radius:50%;' alt='mamcode'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Add a smart button in services to schedule meetings.
[fleet_vehicle_service_kanban](fleet_vehicle_service_kanban/) | 14.0.1.0.1 | <a href='https://github.com/mamcode'><img src='https://github.com/mamcode.png' width='32' height='32' style='border-radius:50%;' alt='mamcode'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Add features of kanban to logs of vehicle services.
[fleet_vehicle_service_services](fleet_vehicle_service_services/) | 14.0.1.0.0 |  | Add subservices in Services.
[fleet_vehicle_stock](fleet_vehicle_stock/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module is an add-on for the Fleet application in Odoo. It allows you to track your Fleet Vehicles in stock moves.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/geospatial


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/geospatial&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/geospatial/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/geospatial/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/geospatial/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/geospatial/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/geospatial/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/geospatial)
[![Translation Status](https://translation.odoo-community.org/widgets/geospatial-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/geospatial-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# geospatial

This project will enable real life GIS support on Odoo.

## Storing your data

All of your spatial data will be stored using robust dataformat provided by PostGIS.
Projections, complex geometry formats (ploygon, lines, dot, donuts, multi-polygon,
etc) are supported. You can import your spatial data with ease using WKT and CSV or by
drawing them directly in Web client.

## Map Visualization and administration

Background map and layers can be configured in the administration part. Various
background sources are available:

- OpenStreetMap, - SwissTopo, - Any WMS sources.

Data layers can also easily be configured using any geometry columns of your system.
Styling like choropleth, propotional symbols etc are available.

## Querying

You data can be queried using various visual tools from your map view. Standard Odoo
queries are supported and geographical operators in UI will be available.

## Referencing

Customers can be georeferenced using open data services

## Extending

A geospatial API is provided, to add your own functionalites at your convenience


## Requirements

* System: *  **PostGIS** http://postgis.refractions.net/

* Python: *  **Shapely** http://pypi.python.org/pypi/Shapely

*  **geojson** http://pypi.python.org/pypi/geojson

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_geoengine](base_geoengine/) | 14.0.1.0.1 |  | Geospatial support for Odoo
[base_google_map](base_google_map/) | 14.0.1.0.1 | <a href='https://github.com/gityopie'><img src='https://github.com/gityopie.png' width='32' height='32' style='border-radius:50%;' alt='gityopie'/></a> <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> | View modes and widgets to integrate Google Maps in your UI
[web_view_google_map](web_view_google_map/) | 14.0.1.0.0 | <a href='https://github.com/gityopie'><img src='https://github.com/gityopie.png' width='32' height='32' style='border-radius:50%;' alt='gityopie'/></a> <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> | Add a Google Map view type to the Odoo web client
[web_widget_google_marker_icon_picker](web_widget_google_marker_icon_picker/) | 14.0.1.1.0 | <a href='https://github.com/gityopie'><img src='https://github.com/gityopie.png' width='32' height='32' style='border-radius:50%;' alt='gityopie'/></a> <a href='https://github.com/wolfhall'><img src='https://github.com/wolfhall.png' width='32' height='32' style='border-radius:50%;' alt='wolfhall'/></a> | Google map widget allowing to set marker's color

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/helpdesk


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/helpdesk&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/helpdesk/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/helpdesk/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/helpdesk/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/helpdesk/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/helpdesk/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/helpdesk)
[![Translation Status](https://translation.odoo-community.org/widgets/helpdesk-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/helpdesk-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# helpdesk

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[helpdesk_mgmt](helpdesk_mgmt/) | 14.0.2.14.1 |  | Helpdesk
[helpdesk_mgmt_fieldservice](helpdesk_mgmt_fieldservice/) | 14.0.1.1.4 |  | Create service orders from a ticket
[helpdesk_mgmt_project](helpdesk_mgmt_project/) | 14.0.1.2.1 |  | Add the option to select project in the tickets.
[helpdesk_mgmt_rating](helpdesk_mgmt_rating/) | 14.0.1.3.0 |  | This module allows customer to rate the assistance received on a ticket.
[helpdesk_mgmt_sla](helpdesk_mgmt_sla/) | 14.0.2.0.1 |  | Add SLA to the tickets for Helpdesk Management.
[helpdesk_mgmt_stage_validation](helpdesk_mgmt_stage_validation/) | 14.0.1.0.0 |  | Validate input data when reaching a Helpdesk Ticket stage
[helpdesk_mgmt_timesheet](helpdesk_mgmt_timesheet/) | 14.0.1.3.0 |  | Add HR Timesheet to the tickets for Helpdesk Management.
[helpdesk_motive](helpdesk_motive/) | 14.0.1.0.3 | <a href='https://github.com/nelsonramirezs'><img src='https://github.com/nelsonramirezs.png' width='32' height='32' style='border-radius:50%;' alt='nelsonramirezs'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Keep the motive
[helpdesk_ticket_related](helpdesk_ticket_related/) | 14.0.1.0.0 | <a href='https://github.com/peluko00'><img src='https://github.com/peluko00.png' width='32' height='32' style='border-radius:50%;' alt='peluko00'/></a> | Link tickets to each other
[helpdesk_type](helpdesk_type/) | 14.0.1.0.2 | <a href='https://github.com/nelsonramirezs'><img src='https://github.com/nelsonramirezs.png' width='32' height='32' style='border-radius:50%;' alt='nelsonramirezs'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Add a type to your tickets
[helpdesk_type_sla](helpdesk_type_sla/) | 14.0.1.0.0 |  | Helpdesk Type SLA

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/hr


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/hr&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/hr/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/hr/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/hr/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/hr/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/hr/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/hr)
[![Translation Status](https://translation.odoo-community.org/widgets/hr-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/hr-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# HR modules

Set of general modules related to HR management

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[gamification_badge_report](gamification_badge_report/) | 14.0.1.0.0 | <a href='https://github.com/AmmarOfficewalaSerpentcs'><img src='https://github.com/AmmarOfficewalaSerpentcs.png' width='32' height='32' style='border-radius:50%;' alt='AmmarOfficewalaSerpentcs'/></a> | Send Email to all the Employees with all the award given in the last week.
[hr_branch](hr_branch/) | 14.0.1.0.0 | <a href='https://github.com/luistorresm'><img src='https://github.com/luistorresm.png' width='32' height='32' style='border-radius:50%;' alt='luistorresm'/></a> | Allow define company branch for employee process
[hr_contract_currency](hr_contract_currency/) | 14.0.1.0.0 |  | Employee's contract currency
[hr_contract_document](hr_contract_document/) | 14.0.1.0.1 |  | Documents attached to the contact
[hr_contract_employee_calendar_planning](hr_contract_employee_calendar_planning/) | 14.0.1.0.0 |  | Hr Contract Employee Calendar Planning
[hr_contract_multi_job](hr_contract_multi_job/) | 14.0.1.0.0 |  | HR Contract Multi Jobs
[hr_contract_rate](hr_contract_rate/) | 14.0.1.0.0 |  | Employee's contract rate and period
[hr_contract_reference](hr_contract_reference/) | 14.0.1.0.0 |  | HR Contract Reference
[hr_contract_type](hr_contract_type/) | 14.0.1.0.0 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Add a Type for Contracts
[hr_course](hr_course/) | 14.0.3.1.1 |  | This module allows your to manage employee's training courses
[hr_course_survey](hr_course_survey/) | 14.0.1.0.2 |  | Evaluate a course using a Schedule
[hr_department_code](hr_department_code/) | 14.0.1.0.0 |  | HR department code
[hr_employee_age](hr_employee_age/) | 14.0.1.0.0 |  | Age field for employee
[hr_employee_birth_name](hr_employee_birth_name/) | 14.0.1.0.1 |  | Employee Birth Name
[hr_employee_birthday_mail](hr_employee_birthday_mail/) | 14.0.1.1.0 |  | Automating birthday mail messages and fostering for a positive work environment.
[hr_employee_calendar_planning](hr_employee_calendar_planning/) | 14.0.1.6.1 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Employee Calendar Planning
[hr_employee_digitized_signature](hr_employee_digitized_signature/) | 14.0.1.0.0 | <a href='https://github.com/newtratip'><img src='https://github.com/newtratip.png' width='32' height='32' style='border-radius:50%;' alt='newtratip'/></a> | Employee Digitized Signature
[hr_employee_document](hr_employee_document/) | 14.0.2.0.2 |  | Documents attached to the employee profile
[hr_employee_firstname](hr_employee_firstname/) | 14.0.3.0.0 |  | Adds First Name to Employee
[hr_employee_id](hr_employee_id/) | 14.0.1.0.1 |  | Employee ID
[hr_employee_lastnames](hr_employee_lastnames/) | 14.0.3.0.0 |  | Split Name in First Name, Father's Last Name and Mother's Last Name
[hr_employee_medical_examination](hr_employee_medical_examination/) | 14.0.1.0.2 |  | Adds information about employee's medical examinations
[hr_employee_partner_external](hr_employee_partner_external/) | 14.0.1.0.0 |  | Associate an external Partner to Employee
[hr_employee_phone_extension](hr_employee_phone_extension/) | 14.0.1.0.0 |  | Employee Phone Extension
[hr_employee_ppe](hr_employee_ppe/) | 14.0.1.0.1 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> <a href='https://github.com/eduaparicio'><img src='https://github.com/eduaparicio.png' width='32' height='32' style='border-radius:50%;' alt='eduaparicio'/></a> | Personal Protective Equipment (PPE) Management
[hr_employee_relative](hr_employee_relative/) | 14.0.1.0.1 |  | Allows storing information about employee's family
[hr_employee_service](hr_employee_service/) | 14.0.1.2.0 |  | Employee service information & duration
[hr_employee_service_contract](hr_employee_service_contract/) | 14.0.1.0.0 |  | Employee service information & duration based on employee's contracts
[hr_employee_ssn](hr_employee_ssn/) | 14.0.1.0.0 |  | View/edit employee's SSN & SIN fields
[hr_job_category](hr_job_category/) | 14.0.1.0.1 |  | Adds tags to employee through contract and job position
[hr_maintenance_workspace](hr_maintenance_workspace/) | 14.0.1.0.0 | <a href='https://github.com/valentincastravete'><img src='https://github.com/valentincastravete.png' width='32' height='32' style='border-radius:50%;' alt='valentincastravete'/></a> <a href='https://github.com/JorgeQuinteros'><img src='https://github.com/JorgeQuinteros.png' width='32' height='32' style='border-radius:50%;' alt='JorgeQuinteros'/></a> | Allows to assign equipments and employees to workspaces.
[hr_org_chart_overview](hr_org_chart_overview/) | 14.0.1.0.1 |  | Organizational Chart Overview
[hr_period](hr_period/) | 14.0.1.0.0 |  | Add payroll periods
[hr_personal_equipment_request](hr_personal_equipment_request/) | 14.0.1.0.1 |  | This addon allows to manage employee personal equipment
[hr_personal_equipment_request_tier_validation](hr_personal_equipment_request_tier_validation/) | 14.0.1.0.1 |  | Enables tier validation from hr.personal.equipment.request
[hr_personal_equipment_stock](hr_personal_equipment_stock/) | 14.0.1.0.0 |  | This addon allows to integrate hr_personal_equipment_request with stock
[hr_personal_equipment_variant_configurator](hr_personal_equipment_variant_configurator/) | 14.0.1.0.0 |  | Manage variants of personal equipment
[hr_recruitment_notification](hr_recruitment_notification/) | 14.0.1.0.1 | <a href='https://github.com/joao-p-marques'><img src='https://github.com/joao-p-marques.png' width='32' height='32' style='border-radius:50%;' alt='joao-p-marques'/></a> | Configure automatic notifications for new applications
[hr_worked_days_from_timesheet](hr_worked_days_from_timesheet/) | 14.0.1.0.0 |  | Adds a button to import worked days from timesheet.
[resource_hook](resource_hook/) | 14.0.1.0.0 |  | Extends the resource with hooks to standard methods.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/hr-attendance


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/hr-attendance&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/hr-attendance/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/hr-attendance/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/hr-attendance/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/hr-attendance/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/hr-attendance/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/hr-attendance)
[![Translation Status](https://translation.odoo-community.org/widgets/hr-attendance-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/hr-attendance-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Human Resources Attendance

Odoo modules related to Human Resources attendances management.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[hr_attendance_autoclose](hr_attendance_autoclose/) | 14.0.1.1.0 |  | Close stale Attendances
[hr_attendance_geolocation](hr_attendance_geolocation/) | 14.0.2.0.0 |  | With this module the geolocation of the user is tracked at the check-in/check-out step
[hr_attendance_hour_type_report](hr_attendance_hour_type_report/) | 14.0.1.0.0 |  | HR Attendance hours report
[hr_attendance_modification_tracking](hr_attendance_modification_tracking/) | 14.0.1.0.5 |  | Attendance changes will now be registered in the chatter.
[hr_attendance_overtime](hr_attendance_overtime/) | 14.0.1.0.1 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Mark Attendances as overtime.
[hr_attendance_reason](hr_attendance_reason/) | 14.0.1.1.4 |  | HR Attendance Reason
[hr_attendance_report_theoretical_time](hr_attendance_report_theoretical_time/) | 14.0.1.0.5 |  | Theoretical vs Attended Time Analysis
[hr_attendance_rfid](hr_attendance_rfid/) | 14.0.1.1.3 |  | HR Attendance RFID
[hr_attendance_sheet](hr_attendance_sheet/) | 14.0.1.0.4 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Group attendances into attendance sheets.
[hr_attendance_validation](hr_attendance_validation/) | 14.0.1.1.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Employee attendance validation.
[hr_birthday_welcome_message](hr_birthday_welcome_message/) | 14.0.1.0.0 |  | This addon adds a birthday message as welcome message when it is the employee's birthday

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/hr-expense


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/hr-expense&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/hr-expense/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/hr-expense/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/hr-expense/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/hr-expense/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/hr-expense/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/hr-expense)
[![Translation Status](https://translation.odoo-community.org/widgets/hr-expense-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/hr-expense-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Human Resources Expenses

Odoo modules related to Human Resources expenses management.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[hr_expense_advance_clearing](hr_expense_advance_clearing/) | 14.0.1.5.8 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Employee Advance and Clearing
[hr_expense_advance_clearing_consolidation](hr_expense_advance_clearing_consolidation/) | 14.0.1.0.0 |  | HR Expense Advance Clearing Consolidation
[hr_expense_advance_clearing_sequence](hr_expense_advance_clearing_sequence/) | 14.0.1.0.0 |  | HR Expense Advance Clearing Sequence
[hr_expense_analytic_distribution](hr_expense_analytic_distribution/) | 14.0.1.0.1 |  | HR Expense Analytic Distribution
[hr_expense_cancel](hr_expense_cancel/) | 14.0.2.0.1 |  | Hr expense cancel
[hr_expense_due_date](hr_expense_due_date/) | 14.0.1.0.0 |  | Dedicated due date used for HR Expense Sheet
[hr_expense_exception](hr_expense_exception/) | 14.0.1.0.1 |  | Custom exceptions on expense report
[hr_expense_invoice](hr_expense_invoice/) | 14.0.1.1.4 |  | Supplier invoices on HR expenses
[hr_expense_journal](hr_expense_journal/) | 14.0.1.0.0 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Set the Journal for the payment type used to pay the expense
[hr_expense_pay_to_vendor](hr_expense_pay_to_vendor/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | HR Expense - Pay To Vendor
[hr_expense_payment](hr_expense_payment/) | 14.0.1.0.1 |  | HR Expense Payment
[hr_expense_payment_widget_amount](hr_expense_payment_widget_amount/) | 14.0.1.0.0 | <a href='https://github.com/Saran440'><img src='https://github.com/Saran440.png' width='32' height='32' style='border-radius:50%;' alt='Saran440'/></a> | HR Expense Payment Widget Amount
[hr_expense_petty_cash](hr_expense_petty_cash/) | 14.0.1.0.1 |  | Petty Cash
[hr_expense_sequence](hr_expense_sequence/) | 14.0.1.0.2 |  | HR expense sequence
[hr_expense_sequence_option](hr_expense_sequence_option/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Manage sequence options for hr.expense.sheet
[hr_expense_sheet_payment_state](hr_expense_sheet_payment_state/) | 14.0.1.0.1 |  | Backport of the Payment Status (payment_state field) in Expense Report which is introduced in Odoo Community Version 15.0
[hr_expense_substate](hr_expense_substate/) | 14.0.1.0.1 |  | Expense Report Sub State
[hr_expense_tax_adjust](hr_expense_tax_adjust/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Allow to edit tax amount on expenses
[hr_expense_tier_validation](hr_expense_tier_validation/) | 14.0.1.2.1 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Expense Tier Validation
[hr_expense_widget_o2m](hr_expense_widget_o2m/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | HR Expense one2many widget
[hr_expense_work_acceptance](hr_expense_work_acceptance/) | 14.0.1.0.0 |  | Expense Work Acceptance

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/hr-holidays


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/hr-holidays&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/hr-holidays/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/hr-holidays/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/hr-holidays/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/hr-holidays/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/hr-holidays/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/hr-holidays)
[![Translation Status](https://translation.odoo-community.org/widgets/hr-holidays-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/hr-holidays-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Human Resources Leaves

Odoo modules related to Human Resources holidays and leaves management

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[hr_holidays_auto_extend](hr_holidays_auto_extend/) | 14.0.1.0.0 |  | Allow to extend some kind of holidays
[hr_holidays_calendar_name](hr_holidays_calendar_name/) | 14.0.1.0.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Control leave employee calendar meeting name
[hr_holidays_credit](hr_holidays_credit/) | 14.0.1.0.0 |  | Enable negative leave balance for employees
[hr_holidays_leave_auto_approve](hr_holidays_leave_auto_approve/) | 14.0.1.0.1 |  | Leave type for auto-validation of Leaves
[hr_holidays_leave_repeated](hr_holidays_leave_repeated/) | 14.0.1.1.0 |  | Define periodical leaves
[hr_holidays_natural_period](hr_holidays_natural_period/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Apply natural days in holidays
[hr_holidays_public](hr_holidays_public/) | 14.0.2.1.3 |  | Manage Public Holidays
[hr_holidays_public_city](hr_holidays_public_city/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | HR Holidays Public City
[hr_holidays_security](hr_holidays_security/) | 14.0.1.1.0 |  | Allow time-off responsibles to fully manage their team requests
[hr_holidays_settings](hr_holidays_settings/) | 14.0.1.0.0 |  | Enables Settings Form for HR Holidays.
[hr_holidays_summary_email](hr_holidays_summary_email/) | 14.0.1.0.2 | <a href='https://github.com/JordiMForgeFlow'><img src='https://github.com/JordiMForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiMForgeFlow'/></a> | Notify employees with daily or weekly leaves summaries of their company.
[hr_leave_custom_hour_interval](hr_leave_custom_hour_interval/) | 14.0.1.0.0 |  | Edit start and end of leaves using time intervals

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/interface-git


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/interface-github&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/interface-github/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/interface-github/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/interface-github/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/interface-github/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/interface-github/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/interface-github)
[![Translation Status](https://translation.odoo-community.org/widgets/interface-github-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/interface-github-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# interface-github

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[github_connector](github_connector/) | 14.0.2.3.0 |  | Synchronize information from Github repositories
[github_connector_oca](github_connector_oca/) | 14.0.1.0.0 |  | Add OCA specific information to Odoo modules
[github_connector_odoo](github_connector_odoo/) | 14.0.2.1.0 |  | Analyze Odoo modules information from Github repositories

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/intrastat-extrastat


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/intrastat-extrastat&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/intrastat-extrastat/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/intrastat-extrastat/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/intrastat-extrastat/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/intrastat-extrastat/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/intrastat-extrastat/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/intrastat-extrastat)
[![Translation Status](https://translation.odoo-community.org/widgets/intrastat-extrastat-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/intrastat-extrastat-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# intrastat-extrastat

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[intrastat_base](intrastat_base/) | 14.0.2.2.0 |  | Base module for Intrastat reporting
[intrastat_product](intrastat_product/) | 14.0.2.1.5 |  | Base module for Intrastat Product
[intrastat_product_generic](intrastat_product_generic/) | 14.0.1.0.0 |  | Generic Intrastat Product Declaration
[product_harmonized_system](product_harmonized_system/) | 14.0.2.3.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> <a href='https://github.com/luc-demeyer'><img src='https://github.com/luc-demeyer.png' width='32' height='32' style='border-radius:50%;' alt='luc-demeyer'/></a> | Base module for Product Import/Export reports
[product_harmonized_system_delivery](product_harmonized_system_delivery/) | 14.0.1.2.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> <a href='https://github.com/luc-demeyer'><img src='https://github.com/luc-demeyer.png' width='32' height='32' style='border-radius:50%;' alt='luc-demeyer'/></a> | Hide native hs_code field provided by the delivery module
[product_harmonized_system_stock](product_harmonized_system_stock/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> <a href='https://github.com/luc-demeyer'><img src='https://github.com/luc-demeyer.png' width='32' height='32' style='border-radius:50%;' alt='luc-demeyer'/></a> | Adds a menu entry for H.S. codes

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/iot


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/iot&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/iot/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/iot/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/iot/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/iot/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/iot/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/iot)
[![Translation Status](https://translation.odoo-community.org/widgets/iot-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/iot-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# iot

Internet Of Thing modules

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[iot_amqp_oca](iot_amqp_oca/) | 14.0.1.0.0 |  | Integrate Iot Outputs with AMQP
[iot_input_oca](iot_input_oca/) | 14.0.1.0.1 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | IoT Input module
[iot_key_employee_rfid](iot_key_employee_rfid/) | 14.0.1.0.0 |  | Use an Employee RFID Card as an IoT Key
[iot_oca](iot_oca/) | 14.0.1.0.0 |  | IoT base module
[iot_option_oca](iot_option_oca/) | 14.0.1.0.0 |  | Allow to define custom field for IoT
[iot_output_oca](iot_output_oca/) | 14.0.1.0.2 |  | IoT allow multiple outputs
[iot_rule](iot_rule/) | 14.0.1.0.1 |  | Define IoT Rules (Keys that control Inputs)
[iot_template_oca](iot_template_oca/) | 14.0.1.0.1 |  | IoT module for managing templates

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/knowledge


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/knowledge&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/knowledge/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/knowledge/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/knowledge/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/knowledge/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/knowledge/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/knowledge)
[![Translation Status](https://translation.odoo-community.org/widgets/knowledge-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/knowledge-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# knowledge

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[attachment_category](attachment_category/) | 14.0.1.0.1 |  | Adds a document category to help classification
[attachment_preview](attachment_preview/) | 14.0.1.0.2 |  | Preview attachments supported by Viewer.js
[attachment_zipped_download](attachment_zipped_download/) | 14.0.2.0.0 |  | Attachment Zipped Download
[document_page](document_page/) | 14.0.1.3.1 |  | Document Page
[document_page_access_group](document_page_access_group/) | 14.0.1.0.0 |  | Choose groups to access document pages
[document_page_approval](document_page_approval/) | 14.0.1.0.3 |  | Document Page Approval
[document_page_group](document_page_group/) | 14.0.1.0.0 |  | Define access groups on documents
[document_page_portal](document_page_portal/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module enables document page portal
[document_page_project](document_page_project/) | 14.0.1.0.2 |  | This module links document pages to projects
[document_page_reference](document_page_reference/) | 14.0.1.2.0 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Include references on document pages
[document_page_tag](document_page_tag/) | 14.0.1.2.0 |  | Allows you to assign tags or keywords to pages and search for them afterwards
[document_url](document_url/) | 14.0.1.1.0 |  | URL attachment
[knowledge](knowledge/) | 14.0.1.1.1 |  | Knowledge

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-argentina


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Official Odoo Community Localization for Argentina
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-argentina&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-argentina/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-argentina/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-argentina/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-argentina/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-argentina/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-argentina)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-argentina-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-argentina-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Localizacion oficial de Odoo Community para Argentina

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_ar_afipws](l10n_ar_afipws/) | 14.0.1.0.1 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> <a href='https://github.com/ibuioli'><img src='https://github.com/ibuioli.png' width='32' height='32' style='border-radius:50%;' alt='ibuioli'/></a> | Integration for Argentina Electronic invoice webservices
[l10n_ar_afipws_fe](l10n_ar_afipws_fe/) | 14.0.1.0.1 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> <a href='https://github.com/ibuioli'><img src='https://github.com/ibuioli.png' width='32' height='32' style='border-radius:50%;' alt='ibuioli'/></a> | Integrate AFIP webservice for Argentina electronic documents
[l10n_ar_bank](l10n_ar_bank/) | 14.0.1.0.1 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> <a href='https://github.com/ibuioli'><img src='https://github.com/ibuioli.png' width='32' height='32' style='border-radius:50%;' alt='ibuioli'/></a> | Listado de Bancos Argentinos
[l10n_ar_invoice_report](l10n_ar_invoice_report/) | 14.0.1.0.0 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> <a href='https://github.com/ibuioli'><img src='https://github.com/ibuioli.png' width='32' height='32' style='border-radius:50%;' alt='ibuioli'/></a> | Advanced invoice report for Argentina localization
[l10n_ar_ledger](l10n_ar_ledger/) | 14.0.0.0.3 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> <a href='https://github.com/ibuioli'><img src='https://github.com/ibuioli.png' width='32' height='32' style='border-radius:50%;' alt='ibuioli'/></a> | VAT Ledger, VAT Digital Ledger and VAT Reports for Argentina
[l10n_ar_partner](l10n_ar_partner/) | 14.0.0.0.2 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> <a href='https://github.com/ibuioli'><img src='https://github.com/ibuioli.png' width='32' height='32' style='border-radius:50%;' alt='ibuioli'/></a> | Extra Partner Data and Padrón for Argentina

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-belgium


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-belgium&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-belgium/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-belgium/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-belgium/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-belgium/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-belgium/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-belgium)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-belgium-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-belgium-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Belgian Localization

This repository contains Odoo localization modules for Belgium, which complement the official `l10n_be` module.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_statement_import_coda](account_statement_import_coda/) | 14.0.1.0.4 |  | Import CODA Bank Statement
[companyweb_base](companyweb_base/) | 14.0.1.1.4 | <a href='https://github.com/xavier-bouquiaux'><img src='https://github.com/xavier-bouquiaux.png' width='32' height='32' style='border-radius:50%;' alt='xavier-bouquiaux'/></a> | Know who you are dealing with. Enhance Odoo partner data from companyweb.be.
[companyweb_payment_info](companyweb_payment_info/) | 14.0.1.1.2 | <a href='https://github.com/xavier-bouquiaux'><img src='https://github.com/xavier-bouquiaux.png' width='32' height='32' style='border-radius:50%;' alt='xavier-bouquiaux'/></a> | Send your customer payment information to Companyweb
[l10n_be_intrastat_product](l10n_be_intrastat_product/) | 14.0.1.2.0 | <a href='https://github.com/luc-demeyer'><img src='https://github.com/luc-demeyer.png' width='32' height='32' style='border-radius:50%;' alt='luc-demeyer'/></a> | Intrastat Product Declaration for Belgium
[l10n_be_mis_reports](l10n_be_mis_reports/) | 14.0.1.1.0 |  | MIS Builder templates for the Belgium P&L, Balance Sheets and VAT Declaration
[l10n_be_mis_reports_xml](l10n_be_mis_reports_xml/) | 14.0.1.0.0 |  | Exports MIS Builder templates VAT Declaration as XML to load on the administration websites.
[l10n_be_national_number](l10n_be_national_number/) | 14.0.1.0.0 | <a href='https://github.com/victor-champonnois'><img src='https://github.com/victor-champonnois.png' width='32' height='32' style='border-radius:50%;' alt='victor-champonnois'/></a> | Belgian National Number
[l10n_be_partner_kbo_bce](l10n_be_partner_kbo_bce/) | 14.0.1.0.2 |  | Belgium - KBO/BCE numbers
[l10n_be_vat_reports](l10n_be_vat_reports/) | 14.0.1.1.0 |  | Belgium VAT Reports

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-brazil


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Odoo Brazilian Localization / Localização brasileira do Odoo
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-brazil&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-brazil/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-brazil/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-brazil/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-brazil/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-brazil/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-brazil)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-brazil-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-brazil-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Odoo Brazilian Localization / Localização Brasileira do Odoo

A localização brasileira do Odoo, criada pela comunidade Open Source da Odoo Community Association (OCA), inclui um conjunto de módulos detalhados para atender às normas fiscais e legais do Brasil. Esta localização aprimora o Odoo com funcionalidades para:

- **Documentos fiscais:** Suporte abrangente a documentações conforme legislação nacional.
- **Tributos específicos:** Gestão de ICMS, IPI, ISS, PIS, COFINS, CSLL, IRPJ, e outros, incluindo substituição tributária e retenção de impostos.
- **Emissão de notas fiscais eletrônicas:** Compatível com NF-e, NFS-e e mais.
- **Integrações bancárias:** Ferramentas para importação de extratos OFX e geração de CNAB 240 e 400.

## Começando com a Localização

Instale o módulo `l10n_br_base` para configurar as bases da localização brasileira no Odoo. Adicione o `l10n_br_fiscal` para expandir a emissão e gestão de documentos fiscais eletrônicos.

## :arrow_forward: **Teste a Localização Agora!**

Não perca a chance de ver a localização em ação:

1. Clique no botão abaixo para iniciar um container no ambiente Runboat:

   [![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-brazil&target_branch=14.0)

2. Aguarde até o container ficar disponível (indicador verde).
3. Clique em **Live** para acessar o Odoo.
4. Entre com `admin/admin`.
5. Escolha a empresa demo com o regime tributário de seu interesse, seja Simples Nacional ou Lucro Presumido, e explore um ambiente rico em detalhes e funcionalidades.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_br_account](l10n_br_account/) | 14.0.15.0.1 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | Invoicing and accounting entries for Brazil
[l10n_br_account_due_list](l10n_br_account_due_list/) | 14.0.2.0.1 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | Brazilian Account Due List
[l10n_br_account_nfe](l10n_br_account_nfe/) | 14.0.6.1.1 | <a href='https://github.com/antoniospneto'><img src='https://github.com/antoniospneto.png' width='32' height='32' style='border-radius:50%;' alt='antoniospneto'/></a> <a href='https://github.com/felipemotter'><img src='https://github.com/felipemotter.png' width='32' height='32' style='border-radius:50%;' alt='felipemotter'/></a> <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | Integration between l10n_br_account and l10n_br_nfe
[l10n_br_account_payment_brcobranca](l10n_br_account_payment_brcobranca/) | 14.0.9.2.0 | <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | receivable Boletos and CNAB using the BRCobranca lib
[l10n_br_account_payment_order](l10n_br_account_payment_order/) | 14.0.11.1.0 | <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | Brazilian Payment Order
[l10n_br_account_withholding](l10n_br_account_withholding/) | 14.0.1.6.1 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | Brazilian Withholding Invoice Generator
[l10n_br_base](l10n_br_base/) | 14.0.3.16.5 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | Customization of base module for implementations in Brazil.
[l10n_br_cnab_structure](l10n_br_cnab_structure/) | 14.0.3.0.0 | <a href='https://github.com/antoniospneto'><img src='https://github.com/antoniospneto.png' width='32' height='32' style='border-radius:50%;' alt='antoniospneto'/></a> <a href='https://github.com/felipemotter'><img src='https://github.com/felipemotter.png' width='32' height='32' style='border-radius:50%;' alt='felipemotter'/></a> <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> <a href='https://github.com/kaynnan'><img src='https://github.com/kaynnan.png' width='32' height='32' style='border-radius:50%;' alt='kaynnan'/></a> | This module allows defining the structure for generating the CNAB file. Used to exchange information with Brazilian banks.
[l10n_br_cnpj_search](l10n_br_cnpj_search/) | 14.0.1.7.5 |  | Integração com os Webservices da ReceitaWS e SerPro
[l10n_br_coa](l10n_br_coa/) | 14.0.4.3.0 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> | Base do Planos de Contas brasileiros
[l10n_br_coa_generic](l10n_br_coa_generic/) | 14.0.4.1.0 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> | Plano de Contas para empresas do Regime normal (Micro e pequenas empresas)
[l10n_br_coa_simple](l10n_br_coa_simple/) | 14.0.3.2.0 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | Plano de Contas ITG 1000 para Microempresas e Empresa de Pequeno Porte
[l10n_br_contract](l10n_br_contract/) | 14.0.3.0.0 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Customization of Contract module for implementations in Brazil.
[l10n_br_crm](l10n_br_crm/) | 14.0.1.3.2 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | Brazilian Localization CRM
[l10n_br_cte](l10n_br_cte/) | 14.0.2.5.1 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Brazilian Electronic Invoice CT-e
[l10n_br_cte_spec](l10n_br_cte_spec/) | 14.0.2.1.0 | <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | CT-e spec
[l10n_br_currency_rate_update](l10n_br_currency_rate_update/) | 14.0.1.0.3 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | Update exchange rates using OCA modules for Brazil
[l10n_br_delivery](l10n_br_delivery/) | 14.0.3.1.0 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | delivery module Brazilian Localization
[l10n_br_delivery_nfe](l10n_br_delivery_nfe/) | 14.0.2.0.0 | <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | Brazilian Localization Delivery NFe
[l10n_br_fiscal](l10n_br_fiscal/) | 14.0.28.4.2 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | root fiscal module for Brazil
[l10n_br_fiscal_certificate](l10n_br_fiscal_certificate/) | 14.0.1.3.1 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | A1 fiscal certificate management for Brazil
[l10n_br_fiscal_closing](l10n_br_fiscal_closing/) | 14.0.2.1.2 |  | Period fiscal closing
[l10n_br_fiscal_dfe](l10n_br_fiscal_dfe/) | 14.0.2.5.0 |  | Distribuição de documentos fiscais
[l10n_br_fiscal_edi](l10n_br_fiscal_edi/) | 14.0.1.4.0 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> | Common EDI fiscal features
[l10n_br_hr](l10n_br_hr/) | 14.0.1.5.4 |  | Brazilian Localization HR
[l10n_br_hr_contract](l10n_br_hr_contract/) | 14.0.1.0.2 |  | Brazilian Localization HR Contract
[l10n_br_hr_expense_invoice](l10n_br_hr_expense_invoice/) | 14.0.1.0.1 |  | Customization of HR Expense Invoice module for implementations in Brazil.
[l10n_br_ie_search](l10n_br_ie_search/) | 14.0.1.4.1 |  | Integração com a API SintegraWS e SEFAZ
[l10n_br_mdfe](l10n_br_mdfe/) | 14.0.1.9.0 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Brazilian Eletronic Invoice MDF-e
[l10n_br_mdfe_spec](l10n_br_mdfe_spec/) | 14.0.1.1.0 | <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | MDF-e abstract models generated by xsdata-odoo from the oficial xsd
[l10n_br_mis_report](l10n_br_mis_report/) | 14.0.1.0.1 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> | Templates de relatórios contábeis brasileiros: Balanço Patrimonial e DRE
[l10n_br_nfe](l10n_br_nfe/) | 14.0.21.0.1 | <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | Eletronic Invoicing for Brazil / NF-e
[l10n_br_nfe_spec](l10n_br_nfe_spec/) | 14.0.8.0.0 | <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | NF-e abstract models generated by xsdata-odoo from the official xsd
[l10n_br_nfse](l10n_br_nfse/) | 14.0.3.1.1 | <a href='https://github.com/gabrielcardoso21'><img src='https://github.com/gabrielcardoso21.png' width='32' height='32' style='border-radius:50%;' alt='gabrielcardoso21'/></a> <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/luismalta'><img src='https://github.com/luismalta.png' width='32' height='32' style='border-radius:50%;' alt='luismalta'/></a> <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Root electronic invoice for service / NFS-e module
[l10n_br_nfse_barueri](l10n_br_nfse_barueri/) | 14.0.1.3.1 | <a href='https://github.com/AndreMarcos'><img src='https://github.com/AndreMarcos.png' width='32' height='32' style='border-radius:50%;' alt='AndreMarcos'/></a> <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/ygcarvalh'><img src='https://github.com/ygcarvalh.png' width='32' height='32' style='border-radius:50%;' alt='ygcarvalh'/></a> <a href='https://github.com/CristianoMafraJunior'><img src='https://github.com/CristianoMafraJunior.png' width='32' height='32' style='border-radius:50%;' alt='CristianoMafraJunior'/></a> <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | NFS-e (Barueri)
[l10n_br_nfse_focus](l10n_br_nfse_focus/) | 14.0.2.3.0 | <a href='https://github.com/AndreMarcos'><img src='https://github.com/AndreMarcos.png' width='32' height='32' style='border-radius:50%;' alt='AndreMarcos'/></a> <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/ygcarvalh'><img src='https://github.com/ygcarvalh.png' width='32' height='32' style='border-radius:50%;' alt='ygcarvalh'/></a> <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | NFS-e (FocusNFE)
[l10n_br_nfse_ginfes](l10n_br_nfse_ginfes/) | 14.0.1.3.1 | <a href='https://github.com/gabrielcardoso21'><img src='https://github.com/gabrielcardoso21.png' width='32' height='32' style='border-radius:50%;' alt='gabrielcardoso21'/></a> <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/luismalta'><img src='https://github.com/luismalta.png' width='32' height='32' style='border-radius:50%;' alt='luismalta'/></a> | NFS-e (Ginfes)
[l10n_br_nfse_paulistana](l10n_br_nfse_paulistana/) | 14.0.1.4.1 | <a href='https://github.com/gabrielcardoso21'><img src='https://github.com/gabrielcardoso21.png' width='32' height='32' style='border-radius:50%;' alt='gabrielcardoso21'/></a> <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/luismalta'><img src='https://github.com/luismalta.png' width='32' height='32' style='border-radius:50%;' alt='luismalta'/></a> | NFS-e (Nota Paulistana)
[l10n_br_portal](l10n_br_portal/) | 14.0.2.0.3 |  | Campos Brasileiros no Portal
[l10n_br_pos](l10n_br_pos/) | 14.0.1.6.1 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/lfdivino'><img src='https://github.com/lfdivino.png' width='32' height='32' style='border-radius:50%;' alt='lfdivino'/></a> <a href='https://github.com/luismalta'><img src='https://github.com/luismalta.png' width='32' height='32' style='border-radius:50%;' alt='luismalta'/></a> <a href='https://github.com/ygcarvalh'><img src='https://github.com/ygcarvalh.png' width='32' height='32' style='border-radius:50%;' alt='ygcarvalh'/></a> | Ponto de venda adaptado a legislação Brasileira
[l10n_br_pos_cfe](l10n_br_pos_cfe/) | 14.0.1.4.3 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/lfdivino'><img src='https://github.com/lfdivino.png' width='32' height='32' style='border-radius:50%;' alt='lfdivino'/></a> <a href='https://github.com/luismalta'><img src='https://github.com/luismalta.png' width='32' height='32' style='border-radius:50%;' alt='luismalta'/></a> <a href='https://github.com/ygcarvalh'><img src='https://github.com/ygcarvalh.png' width='32' height='32' style='border-radius:50%;' alt='ygcarvalh'/></a> | CF-e
[l10n_br_pos_nfce](l10n_br_pos_nfce/) | 14.0.1.3.3 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/lfdivino'><img src='https://github.com/lfdivino.png' width='32' height='32' style='border-radius:50%;' alt='lfdivino'/></a> <a href='https://github.com/luismalta'><img src='https://github.com/luismalta.png' width='32' height='32' style='border-radius:50%;' alt='luismalta'/></a> <a href='https://github.com/ygcarvalh'><img src='https://github.com/ygcarvalh.png' width='32' height='32' style='border-radius:50%;' alt='ygcarvalh'/></a> <a href='https://github.com/felipezago'><img src='https://github.com/felipezago.png' width='32' height='32' style='border-radius:50%;' alt='felipezago'/></a> | NFC-E no Ponto de Venda
[l10n_br_product_contract](l10n_br_product_contract/) | 14.0.1.1.1 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Criação de contratos através dos Pedidos de Vendas
[l10n_br_purchase](l10n_br_purchase/) | 14.0.3.11.1 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | Brazilian Localization Purchase
[l10n_br_purchase_request](l10n_br_purchase_request/) | 14.0.1.0.4 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Purchase Request Brazilian Localization Purchase Request
[l10n_br_purchase_stock](l10n_br_purchase_stock/) | 14.0.3.2.0 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | Brazilian Localization Purchase Stock
[l10n_br_repair](l10n_br_repair/) | 14.0.2.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Brazilian Localization Repair
[l10n_br_resource](l10n_br_resource/) | 14.0.1.0.5 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/hendixcosta'><img src='https://github.com/hendixcosta.png' width='32' height='32' style='border-radius:50%;' alt='hendixcosta'/></a> <a href='https://github.com/lfdivino'><img src='https://github.com/lfdivino.png' width='32' height='32' style='border-radius:50%;' alt='lfdivino'/></a> | This module extend core resource to create important brazilian informations. Define a Brazilian calendar and some tools to compute dates used in financial and payroll modules
[l10n_br_sale](l10n_br_sale/) | 14.0.4.0.0 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | Brazilian Localization Sale
[l10n_br_sale_blanket_order](l10n_br_sale_blanket_order/) | 14.0.2.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Brazilian Localization Sale Blanket Order
[l10n_br_sale_commission](l10n_br_sale_commission/) | 14.0.1.0.1 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | Customization of Sales commissions module for implementations in Brazil.
[l10n_br_sale_invoice_plan](l10n_br_sale_invoice_plan/) | 14.0.1.0.3 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | Brazilian Localization Sale Invoice Plan
[l10n_br_sale_stock](l10n_br_sale_stock/) | 14.0.2.0.1 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | Brazilian Localization Sales and Warehouse
[l10n_br_setup_tests](l10n_br_setup_tests/) | 14.0.1.0.1 | <a href='https://github.com/antoniospneto'><img src='https://github.com/antoniospneto.png' width='32' height='32' style='border-radius:50%;' alt='antoniospneto'/></a> | Modules for Odoo's Brazil-focused usability with integration tests.
[l10n_br_sped_base](l10n_br_sped_base/) | 14.0.1.0.1 | <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | Framework abstrato pro SPED
[l10n_br_stock](l10n_br_stock/) | 14.0.2.1.3 |  | Brazilian Localization Warehouse
[l10n_br_stock_account](l10n_br_stock_account/) | 14.0.3.12.0 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | Invoice from Picking (nota fiscal de remessa) and other WMS overrides
[l10n_br_stock_account_report](l10n_br_stock_account_report/) | 14.0.1.1.4 | <a href='https://github.com/mbcosta'><img src='https://github.com/mbcosta.png' width='32' height='32' style='border-radius:50%;' alt='mbcosta'/></a> | P7 Stock Valuation Report
[l10n_br_website_sale](l10n_br_website_sale/) | 14.0.2.1.3 |  | Website sale localização brasileira.
[l10n_br_website_sale_delivery](l10n_br_website_sale_delivery/) | 14.0.1.0.2 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> <a href='https://github.com/DiegoParadeda'><img src='https://github.com/DiegoParadeda.png' width='32' height='32' style='border-radius:50%;' alt='DiegoParadeda'/></a> | Implements Brazilian freight values for delivery.
[l10n_br_zip](l10n_br_zip/) | 14.0.2.3.3 | <a href='https://github.com/renatonlima'><img src='https://github.com/renatonlima.png' width='32' height='32' style='border-radius:50%;' alt='renatonlima'/></a> | Brazilian Localisation ZIP Codes
[payment_bacen_pix](payment_bacen_pix/) | 14.0.1.1.0 |  | Payment PIX with bacen
[payment_pagseguro](payment_pagseguro/) | 14.0.1.0.12 |  | Payment Acquirer: PagSeguro Implementation
[spec_driven_model](spec_driven_model/) | 14.0.6.1.0 | <a href='https://github.com/rvalyi'><img src='https://github.com/rvalyi.png' width='32' height='32' style='border-radius:50%;' alt='rvalyi'/></a> | XML binding for Odoo: XML to Odoo models and models to XML.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-estonia


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-estonia&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-estonia/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-estonia/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-estonia/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-estonia/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-estonia/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-estonia)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-estonia-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-estonia-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-estonia

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_ee_accounting](l10n_ee_accounting/) | 14.0.1.2.2 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Estonian accounting localization
[l10n_ee_reporting](l10n_ee_reporting/) | 14.0.1.2.1 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Estonian reporting localization

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-ethiopia


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-ethiopia&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/l10n-ethiopia.svg?branch=14.0)](https://travis-ci.com/OCA/l10n-ethiopia)
[![codecov](https://codecov.io/gh/OCA/l10n-ethiopia/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-ethiopia)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-ethiopia-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-ethiopia-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-ethiopia

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[ethiopic_calendar](ethiopic_calendar/) | 14.0.1.0.0 |  | Date calculations in the Ethiopian calendar
[l10n_et_hr](l10n_et_hr/) | 14.0.1.0.0 |  | Ethiopian localization of basic HR records
[l10n_et_hr_contract_type](l10n_et_hr_contract_type/) | 14.0.1.0.0 |  | Ethiopian localization of Employee Contract Types
[l10n_et_hr_employee_wizard](l10n_et_hr_employee_wizard/) | 14.0.1.0.0 |  | Ethiopian localization of new employee wizard
[l10n_et_hr_holidays](l10n_et_hr_holidays/) | 14.0.1.0.2 |  | Employeee Time Off Customization for Ethiopia
[l10n_et_hr_salary_structure_type](l10n_et_hr_salary_structure_type/) | 14.0.1.2.0 |  | Ethiopian localization of Employee Salary Structure Types
[l10n_et_payroll_FIT2016](l10n_et_payroll_FIT2016/) | 14.0.2.0.0 |  | Ethiopian Federal Income Tax tables (rev. 2008)
[l10n_et_payroll_FIT2025](l10n_et_payroll_FIT2025/) | 14.0.1.0.1 |  | Ethiopian Federal Income Tax tables (rev. 2017)
[l10n_et_payroll_category](l10n_et_payroll_category/) | 14.0.1.0.0 |  | Additional payroll categories for Ethiopia
[l10n_et_report_hr_leave](l10n_et_report_hr_leave/) | 14.0.1.0.1 |  | Employeee HR Leave application and report for Ethiopia
[l10n_et_res_currency](l10n_et_res_currency/) | 14.0.1.0.0 |  | Ethiopia Currency Denominations
[l10n_et_toponym](l10n_et_toponym/) | 14.0.1.0.2 |  | Ethiopia - States and Provinces
[l10n_et_tz](l10n_et_tz/) | 14.0.1.0.0 |  | Set default timezone to Africa/Addis_Ababa

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-finland


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-finland&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-finland/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-finland/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-finland/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-finland/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-finland/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-finland)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-finland-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-finland-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Localizations for Finland

Modules for adapting functional logic for Finnish use cases.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_fi_banks](l10n_fi_banks/) | 14.0.1.0.0 |  | Finnish banks and their addresses
[l10n_fi_business_code](l10n_fi_business_code/) | 14.0.1.0.1 |  | Adds a business code (business id) for partners
[l10n_fi_business_code_validate](l10n_fi_business_code_validate/) | 14.0.1.0.0 |  | Adds business code (business id) validation for partners
[l10n_fi_edicode](l10n_fi_edicode/) | 14.0.1.0.1 |  | Adds EDI code field and operators
[l10n_fi_payment_terms](l10n_fi_payment_terms/) | 14.0.1.0.0 |  | Common Finnish invoice payment terms

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-france


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# French Localization
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-france&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-france/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-france/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-france/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-france/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-france/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-france)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-france-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-france-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

French localization modules.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_balance_ebp_csv_export](account_balance_ebp_csv_export/) | 14.0.1.0.3 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Account Balance EBP CSV export
[account_banking_fr_lcr](account_banking_fr_lcr/) | 14.0.2.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Create French LCR CFONB files
[account_statement_import_fr_cfonb](account_statement_import_fr_cfonb/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Import CFONB bank statements files in Odoo
[l10n_fr_account_invoice_facturx](l10n_fr_account_invoice_facturx/) | 14.0.1.0.0 |  | France-specific module to generate Factur-X invoices
[l10n_fr_account_invoice_import_facturx](l10n_fr_account_invoice_import_facturx/) | 14.0.1.0.2 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | France-specific module to import Factur-X invoices
[l10n_fr_account_invoice_import_simple_pdf](l10n_fr_account_invoice_import_simple_pdf/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Invoice import simple PDF: match partners using SIREN
[l10n_fr_account_tax_unece](l10n_fr_account_tax_unece/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Auto-configure UNECE params on French taxes
[l10n_fr_account_vat_return](l10n_fr_account_vat_return/) | 14.0.9.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | VAT return for France: CA3, 3310-A, 3519
[l10n_fr_account_vat_return_selenium](l10n_fr_account_vat_return_selenium/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Autofill CA3 on impots.gouv.fr via Selenium IDE
[l10n_fr_account_vat_return_teledec](l10n_fr_account_vat_return_teledec/) | 14.0.1.2.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Teletransmit CA3 via Teledec.fr (subscription required)
[l10n_fr_business_document_import](l10n_fr_business_document_import/) | 14.0.1.0.2 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Adapt the module base_business_document_import for France
[l10n_fr_chorus_account](l10n_fr_chorus_account/) | 14.0.2.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Generate Chorus-compliant e-invoices and transmit them via the Chorus API
[l10n_fr_chorus_facturx](l10n_fr_chorus_facturx/) | 14.0.2.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Generate Chorus-compliant Factur-X invoices
[l10n_fr_chorus_sale](l10n_fr_chorus_sale/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Set public market on sale orders
[l10n_fr_cog](l10n_fr_cog/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Add Code Officiel Géographique (COG) on countries
[l10n_fr_das2](l10n_fr_das2/) | 14.0.4.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | DAS2 (France)
[l10n_fr_department](l10n_fr_department/) | 14.0.1.0.2 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Populate Database with French Departments (Départements)
[l10n_fr_department_delivery](l10n_fr_department_delivery/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Use French Departments in delivery costs
[l10n_fr_department_oversea](l10n_fr_department_oversea/) | 14.0.1.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Populate Database with overseas French Departments (Départements d'outre-mer)
[l10n_fr_fec_oca](l10n_fr_fec_oca/) | 14.0.2.2.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Fichier d'Échange Informatisé (FEC) for France
[l10n_fr_hr_check_ssnid](l10n_fr_hr_check_ssnid/) | 14.0.1.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Check validity of Social Security Numbers in French companies
[l10n_fr_hr_rup](l10n_fr_hr_rup/) | 14.0.1.1.0 |  | French fields and report for Registre Unique du Personnel
[l10n_fr_intrastat_product](l10n_fr_intrastat_product/) | 14.0.2.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | DEB (Déclaration d'Échange de Biens) for France
[l10n_fr_intrastat_service](l10n_fr_intrastat_service/) | 14.0.1.2.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Module for Intrastat service reporting (DES) for France
[l10n_fr_mis_reports](l10n_fr_mis_reports/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | MIS Report templates for the French P&L and Balance Sheets
[l10n_fr_oca](l10n_fr_oca/) | 14.0.2.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Fork of l10n_fr: fewer taxes, ready for OCA VAT return for France
[l10n_fr_pos_caisse_ap_ip](l10n_fr_pos_caisse_ap_ip/) | 14.0.1.5.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Add support for Caisse-AP payment protocol used in France
[l10n_fr_pos_cert_allow_change_qty](l10n_fr_pos_cert_allow_change_qty/) | 14.0.1.0.1 |  | Remove restriction on change quantity
[l10n_fr_siret](l10n_fr_siret/) | 14.0.1.4.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | French company identity numbers SIRET/SIREN/NIC
[l10n_fr_siret_lookup](l10n_fr_siret_lookup/) | 14.0.1.1.0 | <a href='https://github.com/remi-filament'><img src='https://github.com/remi-filament.png' width='32' height='32' style='border-radius:50%;' alt='remi-filament'/></a> | Lookup partner via an API on the SIRENE directory
[l10n_fr_state](l10n_fr_state/) | 14.0.1.0.1 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Populate Database with French States (Régions)

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-germany


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-germany&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/l10n-germany.svg?branch=14.0)](https://travis-ci.com/OCA/l10n-germany)
[![codecov](https://codecov.io/gh/OCA/l10n-germany/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-germany)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-germany-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-germany-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-germany

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[datev_export](datev_export/) | 14.0.1.0.0 |  | Export invoices and refunds as xml and pdf files zipped in DATEV format.
[datev_export_xml](datev_export_xml/) | 14.0.1.1.4 |  | Export invoices and refunds as xml and pdf files zipped in DATEV format.
[l10n_de_country_states](l10n_de_country_states/) | 14.0.1.0.0 |  | German Country States
[l10n_de_holidays](l10n_de_holidays/) | 14.0.1.0.2 |  | Holidays for Germany
[l10n_de_location_nuts](l10n_de_location_nuts/) | 14.0.1.0.0 |  | NUTS specific options for German
[l10n_de_skr03_mis_reports](l10n_de_skr03_mis_reports/) | 14.0.1.1.0 |  | MIS Builder templates for the German P&L and Balance Sheets (SKR03)
[l10n_de_skr04_mis_reports](l10n_de_skr04_mis_reports/) | 14.0.1.1.0 |  | MIS Builder templates for the German P&L and Balance Sheets (SKR04)
[l10n_de_steuernummer](l10n_de_steuernummer/) | 14.0.1.0.0 |  | German SteuerNummer validation
[l10n_de_tax_statement](l10n_de_tax_statement/) | 14.0.1.0.0 |  | German VAT Statement
[l10n_de_tax_statement_zm](l10n_de_tax_statement_zm/) | 14.0.1.1.1 |  | German VAT Statement Extension
[l10n_de_toponyms](l10n_de_toponyms/) | 14.0.1.0.1 |  | German Toponyms

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-iran


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-iran&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/l10n-iran.svg?branch=14.0)](https://travis-ci.com/OCA/l10n-iran)
[![codecov](https://codecov.io/gh/OCA/l10n-iran/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-iran)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-iran-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-iran-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-iran

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_ir_accounting](l10n_ir_accounting/) | 14.0.3.0.1 |  | Iran Accounting Module ============================ iran accounting chart and localization. Also: - activates a number of regional currencies. - sets up Iran taxes.
[l10n_ir_base](l10n_ir_base/) | 14.0.3.0.1 |  | Iran Base Calendar
[l10n_ir_hr_contract](l10n_ir_hr_contract/) | 14.0.3.0.0 |  | Iran Hr Contract
[l10n_ir_states](l10n_ir_states/) | 14.0.3.0.0 |  | Add Iran States and Cities

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-italy


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Odoo Italia Modules
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-italy&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-italy/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-italy/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-italy/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-italy/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-italy/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-italy)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-italy-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-italy-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Addons concerning Odoo Italian Localization.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_vat_period_end_statement](account_vat_period_end_statement/) | 14.0.1.2.3 |  | Allow to create the 'VAT Statement'.
[assets_management](assets_management/) | 14.0.1.7.0 |  | Gestione Cespiti
[currency_rate_update_boi](currency_rate_update_boi/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Update exchange rates using www.bancaditalia.it
[fiscal_epos_print](fiscal_epos_print/) | 14.0.1.0.1 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | ePOS-Print XML Fiscal Printer Driver - Stampanti Epson compatibili: FP81II, FP90III
[l10n_it_abicab](l10n_it_abicab/) | 14.0.1.0.2 | <a href='https://github.com/Borruso'><img src='https://github.com/Borruso.png' width='32' height='32' style='border-radius:50%;' alt='Borruso'/></a> | Base Bank ABI/CAB codes
[l10n_it_account](l10n_it_account/) | 14.0.1.4.5 |  | Modulo base usato come dipendenza di altri moduli contabili
[l10n_it_account_balance_eu](l10n_it_account_balance_eu/) | 14.0.1.0.1 | <a href='https://github.com/mktsrl'><img src='https://github.com/mktsrl.png' width='32' height='32' style='border-radius:50%;' alt='mktsrl'/></a> | ITA - Bilancio UE con XBRL
[l10n_it_account_stamp](l10n_it_account_stamp/) | 14.0.1.2.0 |  | Gestione automatica dell'imposta di bollo
[l10n_it_account_tax_kind](l10n_it_account_tax_kind/) | 14.0.1.1.1 |  | Gestione natura delle aliquote IVA
[l10n_it_amount_to_text](l10n_it_amount_to_text/) | 14.0.1.0.0 |  | Localizza le valute in italiano per amount_to_text
[l10n_it_appointment_code](l10n_it_appointment_code/) | 14.0.1.0.2 |  | Aggiunge la tabella dei codici carica da usare nelle dichiarazioni fiscali italiane
[l10n_it_asset_history_import](l10n_it_asset_history_import/) | 14.0.1.0.0 |  | Cespiti: importazione storico dati
[l10n_it_asset_history_import_queue](l10n_it_asset_history_import_queue/) | 14.0.1.0.0 | <a href='https://github.com/GSLabit'><img src='https://github.com/GSLabit.png' width='32' height='32' style='border-radius:50%;' alt='GSLabit'/></a> | Cespiti: importazione storico dati in background
[l10n_it_ateco](l10n_it_ateco/) | 14.0.1.1.0 |  | ITA - Codici Ateco
[l10n_it_bill_of_entry](l10n_it_bill_of_entry/) | 14.0.1.0.2 |  | ITA - Bolle doganali
[l10n_it_central_journal](l10n_it_central_journal/) | 14.0.1.0.1 |  | ITA - Libro giornale
[l10n_it_central_journal_reportlab](l10n_it_central_journal_reportlab/) | 14.0.1.3.0 | <a href='https://github.com/MarcoCalcagni'><img src='https://github.com/MarcoCalcagni.png' width='32' height='32' style='border-radius:50%;' alt='MarcoCalcagni'/></a> <a href='https://github.com/Borruso'><img src='https://github.com/Borruso.png' width='32' height='32' style='border-radius:50%;' alt='Borruso'/></a> | ITA - Libro giornale - Reportlab
[l10n_it_declaration_of_intent](l10n_it_declaration_of_intent/) | 14.0.1.4.2 |  | Gestione dichiarazioni di intento
[l10n_it_delivery_note](l10n_it_delivery_note/) | 14.0.3.6.12 | <a href='https://github.com/MarcoCalcagni'><img src='https://github.com/MarcoCalcagni.png' width='32' height='32' style='border-radius:50%;' alt='MarcoCalcagni'/></a> <a href='https://github.com/HekkiMelody'><img src='https://github.com/HekkiMelody.png' width='32' height='32' style='border-radius:50%;' alt='HekkiMelody'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Crea, gestisce e fattura i DDT partendo dalle consegne
[l10n_it_delivery_note_base](l10n_it_delivery_note_base/) | 14.0.1.0.2 | <a href='https://github.com/MarcoCalcagni'><img src='https://github.com/MarcoCalcagni.png' width='32' height='32' style='border-radius:50%;' alt='MarcoCalcagni'/></a> | Crea e gestisce tabelle principali per gestire i DDT
[l10n_it_delivery_note_batch](l10n_it_delivery_note_batch/) | 14.0.1.1.0 | <a href='https://github.com/MarcoCalcagni'><img src='https://github.com/MarcoCalcagni.png' width='32' height='32' style='border-radius:50%;' alt='MarcoCalcagni'/></a> <a href='https://github.com/TheMule71'><img src='https://github.com/TheMule71.png' width='32' height='32' style='border-radius:50%;' alt='TheMule71'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Crea i DDT partendo da gruppi di prelievi
[l10n_it_delivery_note_customer_code](l10n_it_delivery_note_customer_code/) | 14.0.1.2.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Product Customer code and name for delivery note
[l10n_it_delivery_note_inter_company](l10n_it_delivery_note_inter_company/) | 14.0.1.0.3 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Delivery Note Inter Company
[l10n_it_delivery_note_inter_warehouse](l10n_it_delivery_note_inter_warehouse/) | 14.0.1.0.1 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Delivery Note Inter Warehouse
[l10n_it_delivery_note_order_link](l10n_it_delivery_note_order_link/) | 14.0.1.1.2 | <a href='https://github.com/andreampiovesana'><img src='https://github.com/andreampiovesana.png' width='32' height='32' style='border-radius:50%;' alt='andreampiovesana'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Crea collegamento tra i DDT e ordine di vendita/acquisto
[l10n_it_delivery_note_rma](l10n_it_delivery_note_rma/) | 14.0.1.1.0 | <a href='https://github.com/solo4games'><img src='https://github.com/solo4games.png' width='32' height='32' style='border-radius:50%;' alt='solo4games'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Add Oportunity to create RMA from DN with wizard and smart button to DN view
[l10n_it_fatturapa](l10n_it_fatturapa/) | 14.0.2.4.0 |  | Fatture elettroniche
[l10n_it_fatturapa_export_zip](l10n_it_fatturapa_export_zip/) | 14.0.1.0.1 | <a href='https://github.com/sergiocorato'><img src='https://github.com/sergiocorato.png' width='32' height='32' style='border-radius:50%;' alt='sergiocorato'/></a> | Permette di esportare in uno ZIP diversi file XML di fatture elettroniche
[l10n_it_fatturapa_import_zip](l10n_it_fatturapa_import_zip/) | 14.0.1.1.1 |  | Permette di importare in uno ZIP diversi file XML di fatture elettroniche
[l10n_it_fatturapa_in](l10n_it_fatturapa_in/) | 14.0.2.4.3 |  | Ricezione fatture elettroniche
[l10n_it_fatturapa_in_purchase](l10n_it_fatturapa_in_purchase/) | 14.0.1.0.0 |  | Modulo ponte tra ricezione fatture elettroniche e acquisti
[l10n_it_fatturapa_in_rc](l10n_it_fatturapa_in_rc/) | 14.0.1.1.2 | <a href='https://github.com/sergiocorato'><img src='https://github.com/sergiocorato.png' width='32' height='32' style='border-radius:50%;' alt='sergiocorato'/></a> | Modulo ponte tra e-fattura in acquisto e inversione contabile
[l10n_it_fatturapa_out](l10n_it_fatturapa_out/) | 14.0.3.9.3 |  | Emissione fatture elettroniche
[l10n_it_fatturapa_out_di](l10n_it_fatturapa_out_di/) | 14.0.1.0.5 |  | Dichiarazioni d'intento in fatturapa
[l10n_it_fatturapa_out_dn](l10n_it_fatturapa_out_dn/) | 14.0.1.1.1 |  | DDT in fatture elettroniche
[l10n_it_fatturapa_out_oss](l10n_it_fatturapa_out_oss/) | 14.0.1.1.0 |  | OSS in fatturapa
[l10n_it_fatturapa_out_rc](l10n_it_fatturapa_out_rc/) | 14.0.1.4.1 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Integrazione l10n_it_fatturapa_out e l10n_it_reverse_charge
[l10n_it_fatturapa_out_sp](l10n_it_fatturapa_out_sp/) | 14.0.1.0.4 |  | Scissione pagamenti in fatturapa
[l10n_it_fatturapa_out_stamp](l10n_it_fatturapa_out_stamp/) | 14.0.1.0.1 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Modulo ponte tra emissione fatture elettroniche e imposta di bollo
[l10n_it_fatturapa_out_triple_discount](l10n_it_fatturapa_out_triple_discount/) | 14.0.1.0.0 |  | Modulo ponte tra emissione fatture elettroniche e sconto triplo
[l10n_it_fatturapa_out_wt](l10n_it_fatturapa_out_wt/) | 14.0.1.0.1 |  | Modulo ponte tra emissione fatture elettroniche e ritenute.
[l10n_it_fatturapa_pec](l10n_it_fatturapa_pec/) | 14.0.2.6.1 |  | Invio fatture elettroniche tramite PEC
[l10n_it_fatturapa_sale](l10n_it_fatturapa_sale/) | 14.0.1.1.0 |  | Aggiunge alcuni dati per la fatturazione elettronica nell'ordine di vendita
[l10n_it_fatturapa_sdicoop](l10n_it_fatturapa_sdicoop/) | 14.0.1.0.0 |  | Invio fatture elettroniche tramite SDICoop
[l10n_it_financial_statements_report](l10n_it_financial_statements_report/) | 14.0.1.2.0 |  | Rendicontazione .pdf e .xls per stato patrimoniale e conto economico a sezioni contrapposte
[l10n_it_fiscal_document_type](l10n_it_fiscal_document_type/) | 14.0.1.1.1 |  | ITA - Tipi di documento fiscale per dichiarativi
[l10n_it_fiscal_payment_term](l10n_it_fiscal_payment_term/) | 14.0.1.1.0 |  | Condizioni di pagamento delle fatture elettroniche
[l10n_it_fiscalcode](l10n_it_fiscalcode/) | 14.0.1.0.3 |  | ITA - Codice fiscale
[l10n_it_fiscalcode_sale](l10n_it_fiscalcode_sale/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Mostra il codice fiscale del cliente nella stampa del preventivo
[l10n_it_intrastat](l10n_it_intrastat/) | 14.0.1.7.1 |  | Riclassificazione merci e servizi per dichiarazioni Intrastat
[l10n_it_intrastat_statement](l10n_it_intrastat_statement/) | 14.0.1.5.1 |  | Dichiarazione Intrastat per l'Agenzia delle Dogane
[l10n_it_invoices_data_communication](l10n_it_invoices_data_communication/) | 14.0.1.0.2 |  | Comunicazione dati fatture (c.d. "nuovo spesometro" o "esterometro")
[l10n_it_invoices_data_communication_fatturapa](l10n_it_invoices_data_communication_fatturapa/) | 14.0.1.0.0 |  | Integrazione fatturazione elettronica e comunicazione dati fatture (c.d. "nuovo spesometro")
[l10n_it_ipa](l10n_it_ipa/) | 14.0.1.0.2 |  | ITA - Codice IPA
[l10n_it_location_nuts](l10n_it_location_nuts/) | 14.0.1.1.0 |  | Opzioni NUTS specifiche per l'Italia
[l10n_it_mis_reports_pl_bs](l10n_it_mis_reports_pl_bs/) | 14.0.1.0.0 | <a href='https://github.com/MarcoCalcagni'><img src='https://github.com/MarcoCalcagni.png' width='32' height='32' style='border-radius:50%;' alt='MarcoCalcagni'/></a> | Modelli "MIS Builder" per il conto economico e lo stato patrimoniale
[l10n_it_partner_statement_riba](l10n_it_partner_statement_riba/) | 14.0.1.1.0 |  | Visualizzare le RiBa negli estratti conto cliente.
[l10n_it_payment_reason](l10n_it_payment_reason/) | 14.0.1.1.1 |  | Aggiunge la tabella delle causali di pagamento da usare ad esempio nelle ritenute d'acconto
[l10n_it_pec](l10n_it_pec/) | 14.0.1.0.0 |  | Aggiunge il campo email PEC al partner
[l10n_it_pos_fatturapa](l10n_it_pos_fatturapa/) | 14.0.1.0.0 |  | Gestione dati fattura elettronica del cliente all'internodell'interfaccia del POS
[l10n_it_pos_fiscalcode](l10n_it_pos_fiscalcode/) | 14.0.1.0.1 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Gestione codice fiscale del cliente all'interno dell'interfaccia del POS
[l10n_it_rea](l10n_it_rea/) | 14.0.1.0.4 |  | Gestisce i campi del Repertorio Economico Amministrativo
[l10n_it_reverse_charge](l10n_it_reverse_charge/) | 14.0.1.2.12 |  | Inversione contabile
[l10n_it_reverse_charge_start_end_dates](l10n_it_reverse_charge_start_end_dates/) | 14.0.1.0.0 |  | Gestione delle date di competenza per le autofatture in reverse charge
[l10n_it_riba_queued](l10n_it_riba_queued/) | 14.0.1.2.1 |  | Pagare righe RiBa in modo asincrono.
[l10n_it_riba_sale_commission](l10n_it_riba_sale_commission/) | 14.0.1.1.2 | <a href='https://github.com/odooNextev'><img src='https://github.com/odooNextev.png' width='32' height='32' style='border-radius:50%;' alt='odooNextev'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Modulo ponte tra provvigioni agenti e RiBa
[l10n_it_ricevute_bancarie](l10n_it_ricevute_bancarie/) | 14.0.1.21.0 |  | Ricevute bancarie
[l10n_it_sct_cbi](l10n_it_sct_cbi/) | 14.0.1.0.0 | <a href='https://github.com/SirAionTech'><img src='https://github.com/SirAionTech.png' width='32' height='32' style='border-radius:50%;' alt='SirAionTech'/></a> | Usare gli standard CBI per SEPA Credit Transfer
[l10n_it_sdd_cbi](l10n_it_sdd_cbi/) | 14.0.1.0.1 |  | Create SEPA files for CBI SDD Italy
[l10n_it_sdi_channel](l10n_it_sdi_channel/) | 14.0.2.4.0 | <a href='https://github.com/sergiocorato'><img src='https://github.com/sergiocorato.png' width='32' height='32' style='border-radius:50%;' alt='sergiocorato'/></a> | Aggiunge il canale di invio/ricezione dei file XML attraverso lo SdI
[l10n_it_split_payment](l10n_it_split_payment/) | 14.0.1.0.7 |  | Scissione pagamenti
[l10n_it_vat_payability](l10n_it_vat_payability/) | 14.0.1.0.2 |  | ITA - Esigibilità IVA
[l10n_it_vat_registries](l10n_it_vat_registries/) | 14.0.1.3.0 |  | ITA - Registri IVA
[l10n_it_vat_registries_split_payment](l10n_it_vat_registries_split_payment/) | 14.0.1.1.1 |  | Modulo di congiunzione tra registri IVA e scissione dei pagamenti
[l10n_it_vat_settlement_date](l10n_it_vat_settlement_date/) | 14.0.1.1.0 |  | Settlement date for VAT Statement
[l10n_it_vat_statement_communication](l10n_it_vat_statement_communication/) | 14.0.1.0.2 |  | Comunicazione liquidazione IVA ed esportazione file xmlconforme alle specifiche dell'Agenzia delle Entrate
[l10n_it_vat_statement_split_payment](l10n_it_vat_statement_split_payment/) | 14.0.1.0.2 |  | Migliora la liquidazione dell'IVA tenendo in considerazione la scissione dei pagamenti
[l10n_it_website_portal_fatturapa](l10n_it_website_portal_fatturapa/) | 14.0.1.0.0 |  | Add fatturapa fields and checks in frontend user's details
[l10n_it_website_portal_fiscalcode](l10n_it_website_portal_fiscalcode/) | 14.0.1.0.1 |  | Add fiscal code to details of frontend user
[l10n_it_website_portal_ipa](l10n_it_website_portal_ipa/) | 14.0.1.0.0 |  | Aggiunge l'indice PA (IPA) tra i dettagli dell'utente nel portale.
[l10n_it_website_sale_fatturapa](l10n_it_website_sale_fatturapa/) | 14.0.1.0.0 |  | Aggiunge i campi necessari alla fatturazione elettronica nel form del checkout
[l10n_it_website_sale_fiscalcode](l10n_it_website_sale_fiscalcode/) | 14.0.1.1.0 |  | Website Sale FiscalCode
[l10n_it_withholding_tax](l10n_it_withholding_tax/) | 14.0.1.3.1 |  | ITA - Ritenute d'acconto
[l10n_it_withholding_tax_financial_report](l10n_it_withholding_tax_financial_report/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Integrazione Ritenute d'acconto e Rendiconti contabili
[l10n_it_withholding_tax_mis_builder](l10n_it_withholding_tax_mis_builder/) | 14.0.1.0.0 |  | ITA - Ritenute d'acconto - MIS Builder
[l10n_it_withholding_tax_mis_builder_cash_flow](l10n_it_withholding_tax_mis_builder_cash_flow/) | 14.0.1.0.0 |  | ITA - Ritenute d'acconto - MIS Builder - Cash Flow
[l10n_it_withholding_tax_payment](l10n_it_withholding_tax_payment/) | 14.0.1.0.2 |  | Gestisce le ritenute sulle fatture e sui pagamenti
[l10n_it_withholding_tax_payment_order](l10n_it_withholding_tax_payment_order/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Integrazione Ritenute d'acconto e Ordini di pagamento
[l10n_it_withholding_tax_reason](l10n_it_withholding_tax_reason/) | 14.0.1.0.2 |  | ITA - Causali pagamento per ritenute d'acconto

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-luxemburg


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-luxemburg&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-luxemburg/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-luxemburg/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-luxemburg/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-luxemburg/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-luxemburg/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-luxemburg)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-luxemburg-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-luxemburg-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-luxemburg

Addons for the Luxemburg localization

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_lu_intrastat_product](l10n_lu_intrastat_product/) | 14.0.1.0.1 |  | Adds luxemburg specificities to reports

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-mexico


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-mexico&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/l10n-mexico.svg?branch=14.0)](https://travis-ci.com/OCA/l10n-mexico)
[![codecov](https://codecov.io/gh/OCA/l10n-mexico/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-mexico)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-mexico-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-mexico-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-mexico

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_mx_pms](l10n_mx_pms/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Property customizations for Mexico

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-netherlands


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-netherlands&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-netherlands/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-netherlands/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-netherlands/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-netherlands/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-netherlands/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-netherlands)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-netherlands-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-netherlands-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-netherlands

This repository includes all the Odoo modules developed to fit the specific needs of the Netherlands.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_nl_account_tax_unece](l10n_nl_account_tax_unece/) | 14.0.1.1.1 |  | Auto-configure UNECE params on Dutch taxes
[l10n_nl_bank](l10n_nl_bank/) | 14.0.1.0.0 |  | Import all Dutch banks with BIC code
[l10n_nl_bsn](l10n_nl_bsn/) | 14.0.1.0.0 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> | Burgerservicenummer (BSN) for Partners
[l10n_nl_business_document_import](l10n_nl_business_document_import/) | 14.0.1.0.0 | <a href='https://github.com/bosd'><img src='https://github.com/bosd.png' width='32' height='32' style='border-radius:50%;' alt='bosd'/></a> | Adapt the module base_business_document_import for the Netherlands
[l10n_nl_oin](l10n_nl_oin/) | 14.0.1.0.0 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> | Adds Dutch OIN field
[l10n_nl_postcode](l10n_nl_postcode/) | 14.0.1.0.0 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> | Dutch postcode validation for Partners
[l10n_nl_tax_statement](l10n_nl_tax_statement/) | 14.0.1.2.0 |  | Netherlands BTW Statement
[l10n_nl_tax_statement_icp](l10n_nl_tax_statement_icp/) | 14.0.1.0.0 |  | Netherlands ICP Statement
[l10n_nl_tax_statement_icp_split](l10n_nl_tax_statement_icp_split/) | 14.0.1.0.0 | <a href='https://github.com/hbrunn'><img src='https://github.com/hbrunn.png' width='32' height='32' style='border-radius:50%;' alt='hbrunn'/></a> | Manage your BTW and ICP statements separately
[l10n_nl_xaf_auditfile_export](l10n_nl_xaf_auditfile_export/) | 14.0.3.2.1 |  | Export XAF auditfiles for Dutch tax authorities

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-poland


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-poland&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/l10n-poland.svg?branch=14.0)](https://travis-ci.com/OCA/l10n-poland)
[![codecov](https://codecov.io/gh/OCA/l10n-poland/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-poland)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-poland-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-poland-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-poland

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[currency_rate_update_nbp](currency_rate_update_nbp/) | 14.0.1.0.0 |  | Allows to download currency exchange rates from National bank of Poland

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-portugal


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-portugal&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-portugal/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-portugal/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-portugal/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-portugal/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-portugal/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-portugal)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-portugal-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-portugal-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-portugal

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_pt_account_invoicexpress](l10n_pt_account_invoicexpress/) | 14.0.4.2.1 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Portuguese certified invoices using InvoiceXpress
[l10n_pt_stock_invoicexpress](l10n_pt_stock_invoicexpress/) | 14.0.3.0.2 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Portuguese legal transport and shipping documents (Guias de Transporte e Guias de Remessa) generated with InvoiceXpress
[l10n_pt_stock_vehicle_daily](l10n_pt_stock_vehicle_daily/) | 14.0.1.1.0 |  | Daily documente with vehicle content, to communicate to Portuguese Tax Authorities
[l10n_pt_vat](l10n_pt_vat/) | 14.0.1.0.5 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Portuguese VAT requirements extensions
[partner_permanent_certificate](partner_permanent_certificate/) | 14.0.1.1.0 | <a href='https://github.com/pedrocasi'><img src='https://github.com/pedrocasi.png' width='32' height='32' style='border-radius:50%;' alt='pedrocasi'/></a> | Adds field 'Permanent Certificate'
[sms_global_digital](sms_global_digital/) | 14.0.1.0.0 | <a href='https://github.com/tiagorangel'><img src='https://github.com/tiagorangel.png' width='32' height='32' style='border-radius:50%;' alt='tiagorangel'/></a> | Send SMS messages using the Global Digital API

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-romania


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-romania&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-romania/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-romania/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-romania/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-romania/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-romania/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-romania)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-romania-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-romania-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-romania

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[currency_rate_update_RO_BNR](currency_rate_update_RO_BNR/) | 14.0.1.6.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Currency Rate Update National Bank of Romania service
[l10n_ro_account](l10n_ro_account/) | 14.0.1.3.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - Account
[l10n_ro_account_anaf_sync](l10n_ro_account_anaf_sync/) | 14.0.1.19.1 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Account ANAF Sync
[l10n_ro_account_bank_statement_import_mt940_alpha](l10n_ro_account_bank_statement_import_mt940_alpha/) | 14.0.1.2.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | MT940 Alpha Format Bank Statements Import
[l10n_ro_account_bank_statement_import_mt940_base](l10n_ro_account_bank_statement_import_mt940_base/) | 14.0.1.5.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - MT940 Bank Statements Import
[l10n_ro_account_bank_statement_import_mt940_bcr](l10n_ro_account_bank_statement_import_mt940_bcr/) | 14.0.1.2.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | MT940 BCR Format Bank Statements Import
[l10n_ro_account_bank_statement_import_mt940_brd](l10n_ro_account_bank_statement_import_mt940_brd/) | 14.0.1.4.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - Import bank statements from BRD
[l10n_ro_account_bank_statement_import_mt940_ing](l10n_ro_account_bank_statement_import_mt940_ing/) | 14.0.1.5.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | MT940 ING Format Bank Statements Import
[l10n_ro_account_bank_statement_import_mt940_rffsn](l10n_ro_account_bank_statement_import_mt940_rffsn/) | 14.0.1.4.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - Import bank statements from Raiffeisen
[l10n_ro_account_bank_statement_report](l10n_ro_account_bank_statement_report/) | 14.0.1.6.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Bank Statement Report
[l10n_ro_account_edi_ubl](l10n_ro_account_edi_ubl/) | 14.0.1.36.2 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - eFactura - Account EDI UBL
[l10n_ro_account_edit_currency_rate](l10n_ro_account_edit_currency_rate/) | 14.0.3.3.0 | <a href='https://github.com/mcojocaru'><img src='https://github.com/mcojocaru.png' width='32' height='32' style='border-radius:50%;' alt='mcojocaru'/></a> | Romania - Invoice Edit Currency Rate
[l10n_ro_account_period_close](l10n_ro_account_period_close/) | 14.0.3.6.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Account Period Closing
[l10n_ro_account_report_invoice](l10n_ro_account_report_invoice/) | 14.0.2.3.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Invoice Report
[l10n_ro_address_extended](l10n_ro_address_extended/) | 14.0.2.3.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Extended Addresses
[l10n_ro_city](l10n_ro_city/) | 14.0.3.4.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - City
[l10n_ro_config](l10n_ro_config/) | 14.0.2.17.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Localization Install and Config Applications
[l10n_ro_dvi](l10n_ro_dvi/) | 14.0.1.16.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - DVI
[l10n_ro_etransport](l10n_ro_etransport/) | 14.0.0.7.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - E-Trasnport
[l10n_ro_fiscal_validation](l10n_ro_fiscal_validation/) | 14.0.3.6.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Fiscal Validation
[l10n_ro_message_spv](l10n_ro_message_spv/) | 14.0.1.1.1 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - Mesaje SPV
[l10n_ro_nondeductible_vat](l10n_ro_nondeductible_vat/) | 14.0.6.4.1 | <a href='https://github.com/adrian-dks'><img src='https://github.com/adrian-dks.png' width='32' height='32' style='border-radius:50%;' alt='adrian-dks'/></a> <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Nondeductible VAT
[l10n_ro_partner_create_by_vat](l10n_ro_partner_create_by_vat/) | 14.0.4.9.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Partner Create by VAT
[l10n_ro_partner_unique](l10n_ro_partner_unique/) | 14.0.2.1.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Creates a rule for vat and nrc unique for partners.
[l10n_ro_payment_receipt_report](l10n_ro_payment_receipt_report/) | 14.0.2.5.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Payment Receipt Report
[l10n_ro_payment_to_statement](l10n_ro_payment_to_statement/) | 14.0.2.13.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Add payment to cash statement
[l10n_ro_pos](l10n_ro_pos/) | 14.0.2.3.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - Point of Sale
[l10n_ro_siruta](l10n_ro_siruta/) | 14.0.2.4.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - Siruta
[l10n_ro_stock](l10n_ro_stock/) | 14.0.2.3.1 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Stock
[l10n_ro_stock_account](l10n_ro_stock_account/) | 14.0.8.40.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Stock Accounting
[l10n_ro_stock_account_date](l10n_ro_stock_account_date/) | 14.0.2.7.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Stock Accounting Date
[l10n_ro_stock_account_date_wizard](l10n_ro_stock_account_date_wizard/) | 14.0.3.3.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Stock Accounting Date Wizard
[l10n_ro_stock_account_mrp](l10n_ro_stock_account_mrp/) | 14.0.1.2.0 | <a href='https://github.com/adrian-dks'><img src='https://github.com/adrian-dks.png' width='32' height='32' style='border-radius:50%;' alt='adrian-dks'/></a> | Fix mrp_production cost.
[l10n_ro_stock_account_notice](l10n_ro_stock_account_notice/) | 14.0.4.9.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> <a href='https://github.com/mcojocaru'><img src='https://github.com/mcojocaru.png' width='32' height='32' style='border-radius:50%;' alt='mcojocaru'/></a> <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - Stock Accounting Notice
[l10n_ro_stock_account_reception_in_progress](l10n_ro_stock_account_reception_in_progress/) | 14.0.1.6.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Stock Accounting Reception In progress
[l10n_ro_stock_account_tracing](l10n_ro_stock_account_tracing/) | 14.0.0.1.0 | <a href='https://github.com/adrian-dks'><img src='https://github.com/adrian-dks.png' width='32' height='32' style='border-radius:50%;' alt='adrian-dks'/></a> | Romania stock account tracing
[l10n_ro_stock_picking_comment_template](l10n_ro_stock_picking_comment_template/) | 14.0.2.6.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | This model is going to add a a header and a footer at picking report depeding on the operation type.
[l10n_ro_stock_picking_valued_report](l10n_ro_stock_picking_valued_report/) | 14.0.4.6.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Stock Picking Valued Report
[l10n_ro_stock_price_difference](l10n_ro_stock_price_difference/) | 14.0.5.14.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> <a href='https://github.com/mcojocaru'><img src='https://github.com/mcojocaru.png' width='32' height='32' style='border-radius:50%;' alt='mcojocaru'/></a> <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> | Romania - Stock Accounting Price Difference
[l10n_ro_stock_report](l10n_ro_stock_report/) | 14.0.6.9.0 | <a href='https://github.com/dhongu'><img src='https://github.com/dhongu.png' width='32' height='32' style='border-radius:50%;' alt='dhongu'/></a> <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - Stock Report
[l10n_ro_vat_on_payment](l10n_ro_vat_on_payment/) | 14.0.4.11.0 | <a href='https://github.com/feketemihai'><img src='https://github.com/feketemihai.png' width='32' height='32' style='border-radius:50%;' alt='feketemihai'/></a> | Romania - VAT on Payment

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-russia


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-russia&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/l10n-russia.svg?branch=14.0)](https://travis-ci.com/OCA/l10n-russia)
[![codecov](https://codecov.io/gh/OCA/l10n-russia/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-russia)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-russia-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-russia-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-russia

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_ru](l10n_ru/) | 14.0.1.0.0 |  | Russia - Accounting

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-spain


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# l10n-spain
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-spain&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-spain/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-spain/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-spain/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-spain/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-spain/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-spain)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-spain-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-spain-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Spanish localization modules

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[delivery_dhl_parcel](delivery_dhl_parcel/) | 14.0.2.0.1 | <a href='https://github.com/hildickethan-S73'><img src='https://github.com/hildickethan-S73.png' width='32' height='32' style='border-radius:50%;' alt='hildickethan-S73'/></a> | Delivery Carrier implementation for DHL Parcel using their API
[delivery_gls_asm](delivery_gls_asm/) | 14.0.1.8.2 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> <a href='https://github.com/hildickethan-S73'><img src='https://github.com/hildickethan-S73.png' width='32' height='32' style='border-radius:50%;' alt='hildickethan-S73'/></a> | Delivery Carrier implementation for GLS with ASMRed API
[delivery_mrw](delivery_mrw/) | 14.0.1.1.4 |  | Delivery Carrier implementation for MRW with SAGEC API
[delivery_seur](delivery_seur/) | 14.0.1.0.0 |  | Integrate SEUR webservice
[l10n_es_account_asset](l10n_es_account_asset/) | 14.0.1.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Gestión de activos fijos para España
[l10n_es_account_banking_sepa_fsdd](l10n_es_account_banking_sepa_fsdd/) | 14.0.1.0.0 |  | Account Banking Sepa - FSDD (Anticipos de crédito)
[l10n_es_account_statement_import_n43](l10n_es_account_statement_import_n43/) | 14.0.2.0.4 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Importación de extractos bancarios españoles (Norma 43)
[l10n_es_aeat](l10n_es_aeat/) | 14.0.3.0.5 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Modulo base para declaraciones de la AEAT
[l10n_es_aeat_mod111](l10n_es_aeat_mod111/) | 14.0.2.0.0 |  | AEAT modelo 111
[l10n_es_aeat_mod115](l10n_es_aeat_mod115/) | 14.0.1.0.1 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | AEAT modelo 115
[l10n_es_aeat_mod123](l10n_es_aeat_mod123/) | 14.0.1.0.1 |  | AEAT modelo 123
[l10n_es_aeat_mod130](l10n_es_aeat_mod130/) | 14.0.1.0.2 |  | AEAT modelo 130
[l10n_es_aeat_mod190](l10n_es_aeat_mod190/) | 14.0.1.0.0 |  | AEAT modelo 190
[l10n_es_aeat_mod216](l10n_es_aeat_mod216/) | 14.0.1.2.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | AEAT modelo 216
[l10n_es_aeat_mod303](l10n_es_aeat_mod303/) | 14.0.5.2.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | AEAT modelo 303
[l10n_es_aeat_mod303_oss](l10n_es_aeat_mod303_oss/) | 14.0.1.2.0 |  | AEAT modelo 303 - OSS
[l10n_es_aeat_mod303_vat_prorate](l10n_es_aeat_mod303_vat_prorate/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Prorrata de IVA [303]
[l10n_es_aeat_mod322](l10n_es_aeat_mod322/) | 14.0.1.0.1 |  | AEAT modelo 322
[l10n_es_aeat_mod347](l10n_es_aeat_mod347/) | 14.0.2.9.0 |  | AEAT modelo 347
[l10n_es_aeat_mod349](l10n_es_aeat_mod349/) | 14.0.1.4.3 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | AEAT modelo 349
[l10n_es_aeat_mod369](l10n_es_aeat_mod369/) | 14.0.1.0.0 |  | AEAT modelo 369
[l10n_es_aeat_mod390](l10n_es_aeat_mod390/) | 14.0.3.4.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | AEAT modelo 390
[l10n_es_aeat_mod390_oss](l10n_es_aeat_mod390_oss/) | 14.0.1.0.0 |  | AEAT modelo 390 - OSS
[l10n_es_aeat_partner_check](l10n_es_aeat_partner_check/) | 14.0.1.3.0 |  | AEAT - Comprobación de Calidad de datos identificativos
[l10n_es_aeat_sii_invoice_summary](l10n_es_aeat_sii_invoice_summary/) | 14.0.1.3.0 |  | Envio de factura simplificada resumen TPV a SII
[l10n_es_aeat_sii_oca](l10n_es_aeat_sii_oca/) | 14.0.2.10.2 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Suministro Inmediato de Información en el IVA
[l10n_es_aeat_sii_oss](l10n_es_aeat_sii_oss/) | 14.0.1.0.1 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Suministro Inmediato de Información en el IVA: OSS
[l10n_es_aeat_vat_prorrate](l10n_es_aeat_vat_prorrate/) | 14.0.1.0.0 |  | AEAT - Prorrata de IVA
[l10n_es_aeat_vat_prorrate_asset](l10n_es_aeat_vat_prorrate_asset/) | 14.0.1.0.0 |  | AEAT - Prorrata de IVA - Extensión para los activos
[l10n_es_dua](l10n_es_dua/) | 14.0.1.2.0 |  | Importaciones con DUA
[l10n_es_dua_sii](l10n_es_dua_sii/) | 14.0.1.1.1 |  | Suministro Inmediato de Información de importaciones con DUA
[l10n_es_dua_ticketbai_batuz](l10n_es_dua_ticketbai_batuz/) | 14.0.1.1.0 | <a href='https://github.com/ao-landoo'><img src='https://github.com/ao-landoo.png' width='32' height='32' style='border-radius:50%;' alt='ao-landoo'/></a> | TicketBAI - Batuz con DUA
[l10n_es_extra_data](l10n_es_extra_data/) | 14.0.1.0.0 | <a href='https://github.com/acysos'><img src='https://github.com/acysos.png' width='32' height='32' style='border-radius:50%;' alt='acysos'/></a> | Datos extra de la localización española
[l10n_es_facturae](l10n_es_facturae/) | 14.0.2.7.1 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Creación de Facturae
[l10n_es_facturae_efact](l10n_es_facturae_efact/) | 14.0.1.1.0 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Envío de Facturae a e.FACT
[l10n_es_facturae_face](l10n_es_facturae_face/) | 14.0.2.6.1 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Envío de Facturae a FACe
[l10n_es_facturae_sale_stock](l10n_es_facturae_sale_stock/) | 14.0.1.0.0 |  | Entregas en Factura-e
[l10n_es_intrastat_report](l10n_es_intrastat_report/) | 14.0.4.1.0 |  | Spanish Intrastat Product Declaration
[l10n_es_irnr](l10n_es_irnr/) | 14.0.1.1.0 |  | Retenciones IRNR (No residentes)
[l10n_es_location_nuts](l10n_es_location_nuts/) | 14.0.1.0.0 |  | NUTS specific options for Spain
[l10n_es_mis_report](l10n_es_mis_report/) | 14.0.1.4.0 |  | Plantillas MIS Builder para informes contables españoles
[l10n_es_partner](l10n_es_partner/) | 14.0.1.0.6 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Adaptación de los clientes, proveedores y bancos para España
[l10n_es_partner_mercantil](l10n_es_partner_mercantil/) | 14.0.1.0.0 |  | Añade los datos del registro mercantil a la empresa
[l10n_es_payment_order_confirming_aef](l10n_es_payment_order_confirming_aef/) | 14.0.1.0.9 |  | Exportación de fichero bancario Confirming estándar AEF
[l10n_es_payment_order_confirming_sabadell](l10n_es_payment_order_confirming_sabadell/) | 14.0.1.0.4 |  | Exportación de fichero bancario Confirming para Banco Sabadell
[l10n_es_pos](l10n_es_pos/) | 14.0.3.3.0 |  | Punto de venta adaptado a la legislación española
[l10n_es_pos_by_device](l10n_es_pos_by_device/) | 14.0.1.1.1 | <a href='https://github.com/ao-landoo'><img src='https://github.com/ao-landoo.png' width='32' height='32' style='border-radius:50%;' alt='ao-landoo'/></a> | Punto de venta adaptado a la legislación española por dispositivo
[l10n_es_reav](l10n_es_reav/) | 14.0.1.0.0 | <a href='https://github.com/Bilbonet'><img src='https://github.com/Bilbonet.png' width='32' height='32' style='border-radius:50%;' alt='Bilbonet'/></a> | REAV - Régimen Especial Agencias de Viajes
[l10n_es_ticketbai](l10n_es_ticketbai/) | 14.0.2.9.4 | <a href='https://github.com/ao-landoo'><img src='https://github.com/ao-landoo.png' width='32' height='32' style='border-radius:50%;' alt='ao-landoo'/></a> | Declaración de todas las operaciones de venta realizadas por las personas y entidades que desarrollan actividades económicas
[l10n_es_ticketbai_api](l10n_es_ticketbai_api/) | 14.0.2.4.4 | <a href='https://github.com/ao-landoo'><img src='https://github.com/ao-landoo.png' width='32' height='32' style='border-radius:50%;' alt='ao-landoo'/></a> | TicketBAI - API
[l10n_es_ticketbai_api_batuz](l10n_es_ticketbai_api_batuz/) | 14.0.1.0.2 | <a href='https://github.com/ao-landoo'><img src='https://github.com/ao-landoo.png' width='32' height='32' style='border-radius:50%;' alt='ao-landoo'/></a> | TicketBAI (API) - Batuz - declaración de todas las operaciones de venta realizadas por las personas y entidades que desarrollan actividades económicas en Bizkaia
[l10n_es_ticketbai_batuz](l10n_es_ticketbai_batuz/) | 14.0.1.2.3 | <a href='https://github.com/Binovo'><img src='https://github.com/Binovo.png' width='32' height='32' style='border-radius:50%;' alt='Binovo'/></a> <a href='https://github.com/enriquemartin'><img src='https://github.com/enriquemartin.png' width='32' height='32' style='border-radius:50%;' alt='enriquemartin'/></a> <a href='https://github.com/ao-landoo'><img src='https://github.com/ao-landoo.png' width='32' height='32' style='border-radius:50%;' alt='ao-landoo'/></a> | TicketBAI - Batuz - declaración de todas las operaciones de venta realizadas por las personas y entidades que desarrollan actividades económicas en Bizkaia
[l10n_es_ticketbai_pos](l10n_es_ticketbai_pos/) | 14.0.1.1.4 | <a href='https://github.com/ao-landoo'><img src='https://github.com/ao-landoo.png' width='32' height='32' style='border-radius:50%;' alt='ao-landoo'/></a> | TicketBAI - Point of Sale - declaración de todas las operaciones de venta realizadas por las personas y entidades que desarrollan actividades económicas
[l10n_es_toponyms](l10n_es_toponyms/) | 14.0.1.0.0 |  | Topónimos españoles
[l10n_es_vat_book](l10n_es_vat_book/) | 14.0.2.8.2 |  | Libro de IVA
[l10n_es_vat_book_invoice_summary](l10n_es_vat_book_invoice_summary/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Facturas resumen en libro de IVA
[l10n_es_vat_book_oss](l10n_es_vat_book_oss/) | 14.0.1.0.0 |  | Libro de IVA OSS
[l10n_es_vat_prorate](l10n_es_vat_prorate/) | 14.0.2.1.0 |  | Prorrata de IVA para la localización española
[l10n_es_verifactu_oca](l10n_es_verifactu_oca/) | 14.0.1.0.4 |  | Comunicación VERI*FACTU
[payment_redsys](payment_redsys/) | 14.0.2.0.4 |  | Payment Acquirer: Redsys Implementation

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-switzerland


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-switzerland&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-switzerland/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-switzerland/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-switzerland/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-switzerland/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-switzerland/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-switzerland)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-switzerland-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-switzerland-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Swiss Localization

Swiss Localization Modules

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[ebill_paynet](ebill_paynet/) | 14.0.1.1.4 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Paynet platform bridge implementation
[ebill_paynet_customer_free_ref](ebill_paynet_customer_free_ref/) | 14.0.1.0.2 |  | Glue module: ebill_paynet and sale_order_customer_free_ref
[ebill_postfinance](ebill_postfinance/) | 14.0.1.1.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Postfinance eBill integration
[ebill_postfinance_customer_free_ref](ebill_postfinance_customer_free_ref/) | 14.0.1.0.0 |  | Glue module: ebill_postfinance and sale_order_customer_free_ref
[ebill_postfinance_financial_discount](ebill_postfinance_financial_discount/) | 14.0.1.0.0 |  | Integrate the discount from account_financial_discount into ebill_postfinance
[ebill_postfinance_server_env](ebill_postfinance_server_env/) | 14.0.1.0.0 |  | Server environment for eBill Postfinance
[ebill_postfinance_stock](ebill_postfinance_stock/) | 14.0.1.0.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Add stock integration to Postfinance eBill
[l10n_ch_account_tags](l10n_ch_account_tags/) | 14.0.1.0.0 |  | Switzerland Account Tags
[l10n_ch_adr_report](l10n_ch_adr_report/) | 14.0.1.0.0 |  | Print Delivery report to ADR swiss configuration
[l10n_ch_base_bank](l10n_ch_base_bank/) | 14.0.1.0.3 |  | Types and number validation for swiss electronic pmnt. DTA, ESR
[l10n_ch_delivery_carrier_label_quickpac](l10n_ch_delivery_carrier_label_quickpac/) | 14.0.1.0.1 |  | Print quickpac shipping labels
[l10n_ch_invoice_reports](l10n_ch_invoice_reports/) | 14.0.1.5.0 |  | Extend invoice to add ISR/QR payment slip
[l10n_ch_isr_payment_grouping](l10n_ch_isr_payment_grouping/) | 14.0.1.0.1 |  | Extend account to ungroup ISR
[l10n_ch_isrb](l10n_ch_isrb/) | 14.0.1.0.0 |  | Switzerland - ISR with Bank
[l10n_ch_mis_reports](l10n_ch_mis_reports/) | 14.0.1.0.0 |  | Specific MIS reports for switzerland localization
[l10n_ch_pain_base](l10n_ch_pain_base/) | 14.0.1.0.0 |  | ISO 20022 base module for Switzerland
[l10n_ch_pain_credit_transfer](l10n_ch_pain_credit_transfer/) | 14.0.1.0.0 | <a href='https://github.com/ecino'><img src='https://github.com/ecino.png' width='32' height='32' style='border-radius:50%;' alt='ecino'/></a> | Generate ISO 20022 credit transfert (SEPA and not SEPA)
[l10n_ch_states](l10n_ch_states/) | 14.0.1.0.0 |  | Switzerland Country States
[server_env_ebill_paynet](server_env_ebill_paynet/) | 14.0.1.0.0 |  | Server environment for Ebill Paynet

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-thailand


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-thailand&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/l10n-thailand.svg?branch=14.0)](https://travis-ci.com/OCA/l10n-thailand)
[![codecov](https://codecov.io/gh/OCA/l10n-thailand/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-thailand)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-thailand-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-thailand-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-thailand

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[l10n_th_account_asset_management](l10n_th_account_asset_management/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Thai Localization - Assets Management
[l10n_th_amount_to_text](l10n_th_amount_to_text/) | 14.0.1.0.0 | <a href='https://github.com/Saran440'><img src='https://github.com/Saran440.png' width='32' height='32' style='border-radius:50%;' alt='Saran440'/></a> | Convert Amount Text to Thai
[l10n_th_base_location](l10n_th_base_location/) | 14.0.1.0.0 |  | Thai Localization - Base Location
[l10n_th_company_novat](l10n_th_company_novat/) | 14.0.1.1.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Thai Localization - Comapny/Partner, VAT/NOVAT setup
[l10n_th_expense_tax_invoice](l10n_th_expense_tax_invoice/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Thai Localization - Expense Tax Invoice
[l10n_th_expense_withholding_tax](l10n_th_expense_withholding_tax/) | 14.0.1.0.0 | <a href='https://github.com/Saran440'><img src='https://github.com/Saran440.png' width='32' height='32' style='border-radius:50%;' alt='Saran440'/></a> | Thai Localization - Expense Withholding Tax
[l10n_th_fonts](l10n_th_fonts/) | 14.0.1.0.2 | <a href='https://github.com/Saran440'><img src='https://github.com/Saran440.png' width='32' height='32' style='border-radius:50%;' alt='Saran440'/></a> | Collection of all fonts thai
[l10n_th_gov_purchase_agreement](l10n_th_gov_purchase_agreement/) | 14.0.1.0.0 | <a href='https://github.com/newtratip'><img src='https://github.com/newtratip.png' width='32' height='32' style='border-radius:50%;' alt='newtratip'/></a> | Thai Localization - Government Purchase Agreement
[l10n_th_gov_purchase_guarantee](l10n_th_gov_purchase_guarantee/) | 14.0.1.0.0 |  | Thai Localization - Government Purchase Guarantee
[l10n_th_gov_purchase_request](l10n_th_gov_purchase_request/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Thai Localization - Government Purchase Request
[l10n_th_gov_work_acceptance](l10n_th_gov_work_acceptance/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Thai Localization - Government Work Acceptance
[l10n_th_partner](l10n_th_partner/) | 14.0.2.2.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Thai Localization - Partner
[l10n_th_promptpay](l10n_th_promptpay/) | 14.0.1.0.0 |  | Use PromptPay QR code with transfer acquirer.
[l10n_th_sequence_be](l10n_th_sequence_be/) | 14.0.1.0.1 |  | Thai Localization - Sequence with Buddhist Era Year
[l10n_th_sequence_branch](l10n_th_sequence_branch/) | 14.0.1.0.0 |  | Thai Localization - Sequence with Company Branch
[l10n_th_sequence_preview](l10n_th_sequence_preview/) | 14.0.1.0.0 |  | Sequence Preview
[l10n_th_sequence_qoy](l10n_th_sequence_qoy/) | 14.0.1.0.1 |  | Thai Localization - Sequence with Quarter
[l10n_th_sequence_range_end](l10n_th_sequence_range_end/) | 14.0.1.0.0 |  | Sequence - Range End
[l10n_th_sequence_refactored](l10n_th_sequence_refactored/) | 14.0.1.0.1 |  | Base Sequence
[l10n_th_tax_invoice](l10n_th_tax_invoice/) | 14.0.1.0.3 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Thai Localization - Account Tax Invoice
[l10n_th_tax_report](l10n_th_tax_report/) | 14.0.1.0.0 |  | Thailand Localization - TAX Reports
[l10n_th_withholding_tax](l10n_th_withholding_tax/) | 14.0.1.0.3 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Thai Localization - Withholding Tax
[l10n_th_withholding_tax_cert](l10n_th_withholding_tax_cert/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Thai Localization - Withholding Tax Certificate
[l10n_th_withholding_tax_cert_form](l10n_th_withholding_tax_cert_form/) | 14.0.1.0.1 |  | Thai Localization - Withholding Tax Certificate Form
[l10n_th_withholding_tax_report](l10n_th_withholding_tax_report/) | 14.0.1.0.0 |  | Thailand Localization - Withholding Tax Report

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/l10n-usa


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/l10n-usa&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/l10n-usa/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-usa/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/l10n-usa/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/l10n-usa/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/l10n-usa/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/l10n-usa)
[![Translation Status](https://translation.odoo-community.org/widgets/l10n-usa-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/l10n-usa-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# l10n-usa

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_banking_ach_base](account_banking_ach_base/) | 14.0.1.0.2 |  | Add fields required for North American Banking & Financials
[account_banking_ach_credit_transfer](account_banking_ach_credit_transfer/) | 14.0.1.0.0 |  | Create ACH files for Credit Transfers
[account_banking_ach_direct_debit](account_banking_ach_direct_debit/) | 14.0.1.0.0 |  | Create ACH files for Direct Debit
[l10n_us_form_1099](l10n_us_form_1099/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage 1099 Types and Suppliers
[l10n_us_gaap](l10n_us_gaap/) | 14.0.1.1.2 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> | United States Sample GAAP Chart of Accounts
[l10n_us_gaap_mis_report](l10n_us_gaap_mis_report/) | 14.0.1.0.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> | MIS Builder Templates for US Chart of Accounts
[l10n_us_partner_legal_number](l10n_us_partner_legal_number/) | 14.0.1.0.1 |  | Add Legal Number for North American Banking & Financials
[partner_usps_address_validation](partner_usps_address_validation/) | 14.0.1.0.0 |  | Utilize the USPS open API for address validation


Unported addons
---------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_banking_ach_discount](account_banking_ach_discount/) | 14.0.1.0.0 (unported) | <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Discount on ACH batch payments

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/maintenance


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/maintenance&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/maintenance/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/maintenance/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/maintenance/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/maintenance/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/maintenance/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/maintenance)
[![Translation Status](https://translation.odoo-community.org/widgets/maintenance-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/maintenance-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# maintenance

Maintenance modules

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_maintenance](base_maintenance/) | 14.0.1.3.1 |  | Base Maintenance
[base_maintenance_config](base_maintenance_config/) | 14.0.1.0.0 |  | Provides general settings for the Maintenance App
[base_maintenance_group](base_maintenance_group/) | 14.0.1.0.1 |  | Provides base access groups for the Maintenance App
[maintenance_account](maintenance_account/) | 14.0.1.0.5 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Maintenance Account
[maintenance_equipment_category_hierarchy](maintenance_equipment_category_hierarchy/) | 14.0.1.0.0 |  | Equipment Categories Hierarchy
[maintenance_equipment_contract](maintenance_equipment_contract/) | 14.0.1.0.3 |  | Manage equipment contracts
[maintenance_equipment_custom_info](maintenance_equipment_custom_info/) | 14.0.1.0.1 |  | Add Custom Info on Maintenance Equipments
[maintenance_equipment_hierarchy](maintenance_equipment_hierarchy/) | 14.0.1.0.2 | <a href='https://github.com/dalonsod'><img src='https://github.com/dalonsod.png' width='32' height='32' style='border-radius:50%;' alt='dalonsod'/></a> | Manage equipment hierarchy
[maintenance_equipment_image](maintenance_equipment_image/) | 14.0.1.0.1 | <a href='https://github.com/pedrocasi'><img src='https://github.com/pedrocasi.png' width='32' height='32' style='border-radius:50%;' alt='pedrocasi'/></a> | Adds images to equipment.
[maintenance_equipment_meter](maintenance_equipment_meter/) | 14.0.1.0.0 |  | Track meter for equipments
[maintenance_equipment_scrap](maintenance_equipment_scrap/) | 14.0.1.0.2 | <a href='https://github.com/espo-tony'><img src='https://github.com/espo-tony.png' width='32' height='32' style='border-radius:50%;' alt='espo-tony'/></a> | Enhance the functionality for Scrapping Equipments
[maintenance_equipment_sequence](maintenance_equipment_sequence/) | 14.0.1.0.0 | <a href='https://github.com/AdriaGForgeFlow'><img src='https://github.com/AdriaGForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='AdriaGForgeFlow'/></a> | Adds sequence to maintenance equipment defined in the equipment's category
[maintenance_equipment_status](maintenance_equipment_status/) | 14.0.1.1.1 |  | Maintenance Equipment Status
[maintenance_equipment_tags](maintenance_equipment_tags/) | 14.0.1.0.0 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Adds category tags to equipment
[maintenance_inspection](maintenance_inspection/) | 14.0.1.0.0 |  | Allow to manage inspections inside Preventive requests
[maintenance_location](maintenance_location/) | 14.0.1.0.0 |  | Define a location system for maintenance
[maintenance_location_hr](maintenance_location_hr/) | 14.0.1.0.0 |  | Assign equipments to locations
[maintenance_plan](maintenance_plan/) | 14.0.1.6.5 |  | Extends preventive maintenance planning
[maintenance_plan_activity](maintenance_plan_activity/) | 14.0.1.0.3 |  | This module allows defining in the maintenance plan activities that will be created once the maintenance requests are created as a consequence of the plan itself.
[maintenance_product](maintenance_product/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Maintenance Product
[maintenance_project](maintenance_project/) | 14.0.1.1.2 |  | Adds projects to maintenance equipments and requests
[maintenance_project_plan](maintenance_project_plan/) | 14.0.1.0.1 |  | Adds project and task to a Maintenance Plan
[maintenance_purchase](maintenance_purchase/) | 14.0.1.0.2 |  | Create Equipments with purchases
[maintenance_remote](maintenance_remote/) | 14.0.1.0.0 |  | Define remote on maintenance request
[maintenance_request_purchase](maintenance_request_purchase/) | 14.0.1.0.2 |  | Allows you to link PO with maintenance requests
[maintenance_request_repair](maintenance_request_repair/) | 14.0.1.0.2 |  | This is a bridge module between Maintenance and Repair
[maintenance_request_sequence](maintenance_request_sequence/) | 14.0.1.0.0 |  | Adds sequence to maintenance requests
[maintenance_request_stage_transition](maintenance_request_stage_transition/) | 14.0.1.0.2 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Manage transition visibility and management between stages
[maintenance_team_hierarchy](maintenance_team_hierarchy/) | 14.0.1.0.0 |  | Create hierarchies on teams
[maintenance_timesheet](maintenance_timesheet/) | 14.0.2.1.1 |  | Adds timesheets to maintenance requests
[maintenance_timesheet_time_control](maintenance_timesheet_time_control/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Maintenance Timesheets Timesheet Time Control

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/management-system


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/management-system&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/management-system/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/management-system/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/management-system/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/management-system/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/management-system/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/management-system)
[![Translation Status](https://translation.odoo-community.org/widgets/management-system-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/management-system-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Management Systems

Odoo modules to support management systems

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[document_page_environment_manual](document_page_environment_manual/) | 14.0.1.0.0 |  | Document Management - Wiki - Environment Manual
[document_page_environmental_aspect](document_page_environmental_aspect/) | 14.0.1.0.0 |  | Environmental Aspects
[document_page_health_safety_manual](document_page_health_safety_manual/) | 14.0.1.0.0 |  | Health and Safety Manual
[document_page_procedure](document_page_procedure/) | 14.0.1.0.0 |  | Document Management - Wiki - Procedures
[document_page_quality_manual](document_page_quality_manual/) | 14.0.1.0.0 |  | Quality Manual
[document_page_work_instruction](document_page_work_instruction/) | 14.0.1.0.0 |  | Document Management - Wiki - Work Instructions
[mgmtsystem](mgmtsystem/) | 14.0.1.0.0 |  | Management System
[mgmtsystem_action](mgmtsystem_action/) | 14.0.1.1.0 |  | Management System - Action
[mgmtsystem_action_efficacy](mgmtsystem_action_efficacy/) | 14.0.1.0.1 |  | Add information on the application of the Action.
[mgmtsystem_action_template](mgmtsystem_action_template/) | 14.0.1.1.0 |  | Add Template management for Actions.
[mgmtsystem_audit](mgmtsystem_audit/) | 14.0.1.0.0 |  | Management System - Audit
[mgmtsystem_claim](mgmtsystem_claim/) | 14.0.1.1.0 |  | Management System - Claim
[mgmtsystem_environment](mgmtsystem_environment/) | 14.0.1.0.0 |  | Environment Management System
[mgmtsystem_evaluation](mgmtsystem_evaluation/) | 14.0.1.0.3 |  | Evaluate records within your management system
[mgmtsystem_evaluation_hr](mgmtsystem_evaluation_hr/) | 14.0.1.0.0 |  | Allow to use evaluations on Employees
[mgmtsystem_hazard](mgmtsystem_hazard/) | 14.0.1.0.1 |  | Hazard
[mgmtsystem_hazard_risk](mgmtsystem_hazard_risk/) | 14.0.1.0.0 |  | Hazard Risk
[mgmtsystem_health_safety](mgmtsystem_health_safety/) | 14.0.1.0.0 |  | Health and Safety Management System
[mgmtsystem_info_security_manual](mgmtsystem_info_security_manual/) | 14.0.1.0.0 |  | Information Security Management System Manual
[mgmtsystem_manual](mgmtsystem_manual/) | 14.0.1.1.0 |  | Management System - Manual
[mgmtsystem_nonconformity](mgmtsystem_nonconformity/) | 14.0.2.2.0 |  | Management System - Nonconformity
[mgmtsystem_nonconformity_hr](mgmtsystem_nonconformity_hr/) | 14.0.1.0.0 |  | Bridge module between hr and mgmsystem and
[mgmtsystem_nonconformity_mrp](mgmtsystem_nonconformity_mrp/) | 14.0.1.0.0 |  | Bridge module between mrp and mgmsystem
[mgmtsystem_nonconformity_product](mgmtsystem_nonconformity_product/) | 14.0.1.0.0 |  | Bridge module between Product and Management System.
[mgmtsystem_nonconformity_quality_control_oca](mgmtsystem_nonconformity_quality_control_oca/) | 14.0.1.0.1 |  | Bridge module between Quality Control and Non Conformities
[mgmtsystem_nonconformity_repair](mgmtsystem_nonconformity_repair/) | 14.0.1.0.0 |  | Bridge module between Repair and Non Conformities
[mgmtsystem_nonconformity_type](mgmtsystem_nonconformity_type/) | 14.0.1.1.0 |  | Add Nonconformity classification for the root context.
[mgmtsystem_partner](mgmtsystem_partner/) | 14.0.1.0.0 |  | Add Management System reference on Partner's Contacts.
[mgmtsystem_quality](mgmtsystem_quality/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage your quality management system
[mgmtsystem_review](mgmtsystem_review/) | 14.0.1.1.0 |  | Management System - Review
[mgmtsystem_survey](mgmtsystem_survey/) | 14.0.1.0.0 |  | Management System - Survey

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/manufacture


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Odoo Manufacturing Modules
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/manufacture&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/manufacture/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/manufacture/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/manufacture/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/manufacture/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/manufacture/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/manufacture)
[![Translation Status](https://translation.odoo-community.org/widgets/manufacture-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/manufacture-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Odoo modules related to Manufacturing

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_move_line_mrp_info](account_move_line_mrp_info/) | 14.0.1.1.0 |  | Account Move Line Mrp Info
[base_repair](base_repair/) | 14.0.1.0.0 | <a href='https://github.com/marcelsavegnago'><img src='https://github.com/marcelsavegnago.png' width='32' height='32' style='border-radius:50%;' alt='marcelsavegnago'/></a> | This module extends the functionality of Odoo Repair module to add some basic features.
[mrp_account_analytic](mrp_account_analytic/) | 14.0.1.0.1 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Consuming raw materials and operations generated Analytic Items
[mrp_account_bom_attribute_match](mrp_account_bom_attribute_match/) | 14.0.1.1.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Glue module between `mrp_account` and `mrp_bom_attribute_match`
[mrp_analytic_cost](mrp_analytic_cost/) | 14.0.1.1.0 |  | Track manufacturing costs in real time, using Analytic Items
[mrp_attachment_mgmt](mrp_attachment_mgmt/) | 14.0.1.3.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Mrp Attachment Mgmt
[mrp_auto_assign](mrp_auto_assign/) | 14.0.1.0.0 |  | Make MO automatically reserve raw material moves at creation
[mrp_bom_attribute_match](mrp_bom_attribute_match/) | 14.0.1.2.6 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Dynamic BOM component based on product attribute
[mrp_bom_attribute_match_duplicate_kit](mrp_bom_attribute_match_duplicate_kit/) | 14.0.1.1.1 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> | BOM Attribute Match Duplicate Kit
[mrp_bom_attribute_match_semifinished_product](mrp_bom_attribute_match_semifinished_product/) | 14.0.1.0.4 | <a href='https://github.com/GSLabIt'><img src='https://github.com/GSLabIt.png' width='32' height='32' style='border-radius:50%;' alt='GSLabIt'/></a> | BOM Attribute Match Semifinished Products
[mrp_bom_component_menu](mrp_bom_component_menu/) | 14.0.1.1.1 |  | MRP BOM Component Menu
[mrp_bom_find_ignore](mrp_bom_find_ignore/) | 14.0.1.0.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Adding 'ignore_bom_find' to the context will let '_bom_find' return an empty record set
[mrp_bom_hierarchy](mrp_bom_hierarchy/) | 14.0.1.0.0 |  | Make it easy to navigate through BoM hierarchy.
[mrp_bom_line_sequence](mrp_bom_line_sequence/) | 14.0.1.0.0 |  | Manages the order of BOM lines by displaying its sequence
[mrp_bom_location](mrp_bom_location/) | 14.0.1.0.1 |  | Adds location field to Bill of Materials and its components.
[mrp_bom_note](mrp_bom_note/) | 14.0.1.0.0 |  | Notes in Bill of Materials
[mrp_bom_responsible](mrp_bom_responsible/) | 14.0.1.0.0 |  | Adds a responsible to the Bill of Materials which then will be forwarded to the Manufacturing Order
[mrp_bom_tracking](mrp_bom_tracking/) | 14.0.1.1.0 |  | Logs any change to a BoM in the chatter
[mrp_component_operation](mrp_component_operation/) | 14.0.1.2.0 |  | Allows to operate the components from a MO
[mrp_component_operation_scrap_reason](mrp_component_operation_scrap_reason/) | 14.0.1.1.0 |  | Allows to pass a reason to scrap with MRP component operation
[mrp_kit_drop_ship](mrp_kit_drop_ship/) | 14.0.1.0.0 |  | Kits behave as normal products when drop shipped
[mrp_lot_number_propagation](mrp_lot_number_propagation/) | 14.0.1.0.1 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Propagate a serial number from a component to a finished product
[mrp_lot_on_hand_first](mrp_lot_on_hand_first/) | 14.0.1.0.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Allows to display lots on hand first in M2o fields
[mrp_lot_production_date](mrp_lot_production_date/) | 14.0.1.0.0 |  | MRP Lot Production Date
[mrp_multi_level](mrp_multi_level/) | 14.0.1.15.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Adds an MRP Scheduler
[mrp_multi_level_estimate](mrp_multi_level_estimate/) | 14.0.1.1.2 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Allows to consider demand estimates using MRP multi level.
[mrp_package_propagation](mrp_package_propagation/) | 14.0.1.1.0 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Propagate a package from a component to a finished product
[mrp_planned_order_matrix](mrp_planned_order_matrix/) | 14.0.1.1.0 |  | Allows to create fixed planned orders on a grid view.
[mrp_production_auto_validate](mrp_production_auto_validate/) | 14.0.1.0.0 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Manufacturing Order Auto-Validation when components are picked
[mrp_production_back_to_draft](mrp_production_back_to_draft/) | 14.0.1.0.1 |  | Allows to return to draft a confirmed or cancelled MO.
[mrp_production_byproduct_cost_share](mrp_production_byproduct_cost_share/) | 14.0.1.0.0 |  | Production By-Product Cost Share
[mrp_production_filter_lot](mrp_production_filter_lot/) | 14.0.1.0.0 |  | In production order line lots popup, filter lots based on their location and availability
[mrp_production_grouped_by_product](mrp_production_grouped_by_product/) | 14.0.1.0.2 |  | Production Grouped By Product
[mrp_production_note](mrp_production_note/) | 14.0.1.0.0 |  | Notes in production orders
[mrp_production_picking_type_from_route](mrp_production_picking_type_from_route/) | 14.0.1.0.0 |  | Updates the operation type creating MO based on the product
[mrp_production_putaway_strategy](mrp_production_putaway_strategy/) | 14.0.1.0.0 |  | Applies putaway strategies to manufacturing orders for finished products.
[mrp_production_quant_manual_assign](mrp_production_quant_manual_assign/) | 14.0.1.0.0 |  | Production - Manual Quant Assignment
[mrp_production_serial_matrix](mrp_production_serial_matrix/) | 14.0.1.1.0 |  | MRP Production Serial Matrix
[mrp_progress_button](mrp_progress_button/) | 14.0.1.1.0 |  | Add a button on MO to make the MO state 'In Progress'
[mrp_repair_reuse_component](mrp_repair_reuse_component/) | 14.0.1.0.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Allow to reuse component in manufacturing after removal in repair
[mrp_restrict_lot](mrp_restrict_lot/) | 14.0.1.0.1 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> | MRP Restrict Lot
[mrp_routing](mrp_routing/) | 14.0.1.0.1 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | MRP Routing
[mrp_sale_info](mrp_sale_info/) | 14.0.2.2.1 |  | Adds sale information to Manufacturing models
[mrp_stock_rule_propagate_bom_line](mrp_stock_rule_propagate_bom_line/) | 14.0.1.0.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Avoid grouping line of different kit in picking operations
[mrp_subcontracting_bom_dual_use](mrp_subcontracting_bom_dual_use/) | 14.0.1.1.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Mrp subcontracting bom dual use
[mrp_subcontracting_inhibit](mrp_subcontracting_inhibit/) | 14.0.1.1.1 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Inhibit subcontracting flow on demand
[mrp_subcontracting_partner_management](mrp_subcontracting_partner_management/) | 14.0.2.0.1 |  | Subcontracting Partner Management
[mrp_subcontracting_purchase](mrp_subcontracting_purchase/) | 14.0.1.0.1 | <a href='https://github.com/dessanhemrayev'><img src='https://github.com/dessanhemrayev.png' width='32' height='32' style='border-radius:50%;' alt='dessanhemrayev'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> <a href='https://github.com/Volodiay622'><img src='https://github.com/Volodiay622.png' width='32' height='32' style='border-radius:50%;' alt='Volodiay622'/></a> <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> | This bridge module adds some smart buttons between Purchase and Subcontracting
[mrp_subcontracting_purchase_link](mrp_subcontracting_purchase_link/) | 14.0.2.1.0 |  | Link Purchase Order Line to Subcontract Productions
[mrp_subcontracting_purchase_partner_management](mrp_subcontracting_purchase_partner_management/) | 14.0.1.0.1 | <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> | Subcontracting Purchase Partner Management
[mrp_subcontracting_resupply_link](mrp_subcontracting_resupply_link/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Links between subcontracting PO and resupply picking
[mrp_subcontracting_skip_no_negative](mrp_subcontracting_skip_no_negative/) | 14.0.1.0.1 |  | MRP Subcontracting Skip No Negative
[mrp_tag](mrp_tag/) | 14.0.1.0.1 |  | Allows to add multiple tags to Manufacturing Orders
[mrp_unbuild_move_link](mrp_unbuild_move_link/) | 14.0.1.0.0 |  | Link the stock moves of manufacturing orders to the respective unbuild orders
[mrp_unbuild_subcontracting](mrp_unbuild_subcontracting/) | 14.0.1.0.2 |  | Unbuild orders are created automatically when is returned a product subcontracted
[mrp_unbuild_valuation_layer_link](mrp_unbuild_valuation_layer_link/) | 14.0.1.0.1 |  | Unbuild orders display the connected valuation layers
[mrp_warehouse_calendar](mrp_warehouse_calendar/) | 14.0.1.0.0 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> | Considers the warehouse calendars in manufacturing
[mrp_workcenter_hierarchical](mrp_workcenter_hierarchical/) | 14.0.1.0.1 |  | Organise Workcenters by section
[mrp_workorder_sequence](mrp_workorder_sequence/) | 14.0.1.0.1 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | adds sequence to production work orders.
[product_mrp_info](product_mrp_info/) | 14.0.1.0.0 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Adds smart button in product form view linking to manufacturing order list.
[quality_control_mrp_oca](quality_control_mrp_oca/) | 14.0.1.0.0 |  | MRP extension for quality control (OCA)
[quality_control_oca](quality_control_oca/) | 14.0.1.4.2 |  | Generic infrastructure for quality tests.
[quality_control_stock_oca](quality_control_stock_oca/) | 14.0.1.0.2 |  | Quality control - Stock (OCA)
[quality_control_team_oca](quality_control_team_oca/) | 14.0.1.0.0 | <a href='https://github.com/lreficent'><img src='https://github.com/lreficent.png' width='32' height='32' style='border-radius:50%;' alt='lreficent'/></a> | Adds quality control teams to handle different quality control workflows
[repair_discount](repair_discount/) | 14.0.1.0.0 |  | Repair Discount
[repair_picking](repair_picking/) | 14.0.1.0.1 |  | Enhanced repair order management with pickings for adding and removing components
[repair_picking_after_done](repair_picking_after_done/) | 14.0.1.0.2 |  | Transfer repaired move to another location directly from repaire order
[repair_refurbish](repair_refurbish/) | 14.0.1.0.1 |  | Create refurbished products during repair
[repair_refurbish_repair_stock_move](repair_refurbish_repair_stock_move/) | 14.0.1.0.0 |  | Use refurbish and repair stock moves together
[repair_sale_order](repair_sale_order/) | 14.0.1.0.2 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Repair To Sale Order
[repair_stock](repair_stock/) | 14.0.1.0.0 |  | Repair Stock
[repair_stock_move](repair_stock_move/) | 14.0.1.0.2 |  | Ongoing Repair Stock Moves Definition in odoo
[repair_type](repair_type/) | 14.0.1.0.2 |  | Repair type
[stock_picking_product_kit_helper](stock_picking_product_kit_helper/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Set quanity in picking line based on product kit quantity
[stock_whole_kit_constraint](stock_whole_kit_constraint/) | 14.0.1.0.0 |  | Avoid to deliver a kit partially

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/manufacture-reporting


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/manufacture-reporting&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/manufacture-reporting/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/manufacture-reporting/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/manufacture-reporting/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/manufacture-reporting/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/manufacture-reporting/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/manufacture-reporting)
[![Translation Status](https://translation.odoo-community.org/widgets/manufacture-reporting-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/manufacture-reporting-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# manufacture-reporting

This project aim to deal with Odoo modules related to manage manufacturing related reports.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[mrp_bom_current_stock](mrp_bom_current_stock/) | 14.0.1.1.0 |  | Add a report that explodes the bill of materials and show the stock available in the source location.
[mrp_bom_structure_xlsx](mrp_bom_structure_xlsx/) | 14.0.1.1.0 |  | Export BoM Structure to Excel .XLSX
[mrp_bom_structure_xlsx_level_1](mrp_bom_structure_xlsx_level_1/) | 14.0.1.0.0 |  | Export BOM Structure (Level 1) to Excel .XLSX
[mrp_flattened_bom_xlsx](mrp_flattened_bom_xlsx/) | 14.0.1.0.1 |  | Export Flattened BOM to Excel
[mrp_flattened_bom_xlsx_direct_materials_cost](mrp_flattened_bom_xlsx_direct_materials_cost/) | 14.0.1.0.1 |  | Export Flattened BOM to Excel with direct materials cost
[mrp_flattened_bom_xlsx_labour_cost](mrp_flattened_bom_xlsx_labour_cost/) | 14.0.1.0.0 |  | Export Flattened BOM to Excel with labour cost
[mrp_flattened_bom_xlsx_subcontracting_cost](mrp_flattened_bom_xlsx_subcontracting_cost/) | 14.0.1.0.0 |  | Export Flattened BOM to Excel with subcontracting cost

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/margin-analysis


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/margin-analysis&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/margin-analysis/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/margin-analysis/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/margin-analysis/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/margin-analysis/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/margin-analysis/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/margin-analysis)
[![Translation Status](https://translation.odoo-community.org/widgets/margin-analysis-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/margin-analysis-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# margin-analysis

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_invoice_margin](account_invoice_margin/) | 14.0.1.1.2 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Show margin in invoices
[account_invoice_margin_sale](account_invoice_margin_sale/) | 14.0.1.0.0 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> <a href='https://github.com/carlosdauden'><img src='https://github.com/carlosdauden.png' width='32' height='32' style='border-radius:50%;' alt='carlosdauden'/></a> | Set margin in invoices from sale orders
[product_standard_margin](product_standard_margin/) | 14.0.1.0.1 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Product Margin and Margin Rate
[sale_margin_delivery_cost](sale_margin_delivery_cost/) | 14.0.1.0.0 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | See sales margins after other expected costs, such as shipping and delivery
[sale_margin_security](sale_margin_security/) | 14.0.1.0.0 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Sale Margin Security
[sale_margin_sync](sale_margin_sync/) | 14.0.1.0.0 |  | Recompute sale margin when stock move cost price is changed
[sale_report_margin](sale_report_margin/) | 14.0.1.0.0 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Adds the product purchase price to sale analysis report

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/mis-builder


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/mis-builder&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/mis-builder/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/mis-builder/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/mis-builder/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/mis-builder/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/mis-builder/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/mis-builder)
[![Translation Status](https://translation.odoo-community.org/widgets/mis-builder-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/mis-builder-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# MIS Builder

Management Information System reports for Odoo: easily build super fast,
beautiful, custom reports such as P&L, Balance Sheets and more.

**This is the 14.0 branch. Please note the development of new features occurs mainly on
the 10.0 branch, to be forward-ported to 14.0. Please submit pull requests to the 10.0
branch in priority, unless they are 14.0 specific bugs, or they rely on
Odoo features that are not present in 10.0.**

This project implements a class of reports where KPI (Key Performance Indicators)
are displayed in rows, and time periods in columns. It focuses on very fast reporting
on accounting data but can also use data from any other Odoo model.

It features the following key characteristics:

- User configurable: end users can create new report templates without development,
  using simple Excel-like formulas.
- Very fast balance reporting for accounting data, even on million lines databases
  and very complex account charts.
- Use the same template for different reports.
- Compare data over different time periods.
- User-configurable styles, rendered perfectly in the UI as well as Excel and PDF exports.
- Interactive display with drill-down.
- Export to PDF and Excel.
- A budgeting module.
- Evaluate KPI over various data sources, such as actuals, simulation, committed costs
  (some custom development is required to create the data source).
- For developers, the accounting balance computation engine is exposed as an easy
  to use API.

Here are some presentations:

- Odoo Experience 2017 ([slides](https://www.slideshare.net/acsone/budget-control-with-misbuilder-3-2017), [video](https://youtu.be/0PpxGAf2l-0))
- Odoo Experience 2016 ([slides](https://www.slideshare.net/acsone/misbuilder-2016))
- Odoo Experience 2015 ([slides](https://www.slideshare.net/acsone/misbuilder))

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[mis_builder](mis_builder/) | 14.0.4.3.0 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Build 'Management Information System' Reports and Dashboards
[mis_builder_budget](mis_builder_budget/) | 14.0.4.0.3 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Create budgets for MIS reports
[mis_builder_demo](mis_builder_demo/) | 14.0.3.1.3 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Demo addon for MIS Builder

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/mis-builder-contrib


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/mis-builder-contrib&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/mis-builder-contrib/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/mis-builder-contrib/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/mis-builder-contrib/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/mis-builder-contrib/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/mis-builder-contrib/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/mis-builder-contrib)
[![Translation Status](https://translation.odoo-community.org/widgets/mis-builder-contrib-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/mis-builder-contrib-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# mis-builder-contrib

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[mis_builder_analytic](mis_builder_analytic/) | 14.0.1.0.1 |  | Provide account analytic lines for MIS builder reports

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/multi-company


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Multi company modules
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/multi-company&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/multi-company/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/multi-company/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/multi-company/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/multi-company/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/multi-company/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/multi-company)
[![Translation Status](https://translation.odoo-community.org/widgets/multi-company-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/multi-company-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Addons for the management of multi company instances as well as

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_invoice_consolidated](account_invoice_consolidated/) | 14.0.1.0.4 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/swapnesh-serpentcs'><img src='https://github.com/swapnesh-serpentcs.png' width='32' height='32' style='border-radius:50%;' alt='swapnesh-serpentcs'/></a> | Consolidate your invoices across companies
[account_invoice_inter_company](account_invoice_inter_company/) | 14.0.1.6.1 |  | Intercompany invoice rules
[account_invoice_inter_company_queued](account_invoice_inter_company_queued/) | 14.0.1.0.1 |  | Generate invoices using jobs
[account_invoice_inter_company_sale](account_invoice_inter_company_sale/) | 14.0.1.0.0 |  | Show sale related fields
[account_move_change_company](account_move_change_company/) | 14.0.1.0.2 |  | Allow to change company of account moves
[account_multicompany_easy_creation](account_multicompany_easy_creation/) | 14.0.1.0.2 |  | This module adds a wizard to create companies easily
[account_payment_other_company](account_payment_other_company/) | 14.0.1.0.2 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> | Create Payments for Other Companies
[base_multi_company](base_multi_company/) | 14.0.2.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Provides a base for adding multi-company support to models.
[company_dependent_attribute](company_dependent_attribute/) | 14.0.1.0.0 |  | Display company dependent attribute on fields
[company_dependent_flag](company_dependent_flag/) | 14.0.1.0.1 |  | Apply css style to company dependent fields
[intercompany_shared_contact](intercompany_shared_contact/) | 14.0.1.1.3 | <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> | User of each company are contact of a company partner. All child address of a company are automatically shared
[ir_config_parameter_multi_company](ir_config_parameter_multi_company/) | 14.0.1.0.1 | <a href='https://github.com/deniscraciungabriel'><img src='https://github.com/deniscraciungabriel.png' width='32' height='32' style='border-radius:50%;' alt='deniscraciungabriel'/></a> <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Add res company field in ir config parameter
[login_all_company](login_all_company/) | 14.0.1.0.1 |  | Access all your companies when you log in
[mail_multicompany](mail_multicompany/) | 14.0.0.1.0 |  | Email Gateway Multi company
[mail_template_multi_company](mail_template_multi_company/) | 14.0.1.1.1 | <a href='https://github.com/Olivier-LAURENT'><img src='https://github.com/Olivier-LAURENT.png' width='32' height='32' style='border-radius:50%;' alt='Olivier-LAURENT'/></a> | Mail Template Multi Company
[multicompany_configuration](multicompany_configuration/) | 14.0.1.0.0 |  | Simplify the configuration on multicompany environments
[partner_contact_company_propagation](partner_contact_company_propagation/) | 14.0.1.0.0 |  | Propagate company info to children contacts
[partner_multi_company](partner_multi_company/) | 14.0.1.1.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Select individually the partner visibility on each company
[partner_multi_company_pos](partner_multi_company_pos/) | 14.0.1.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Partner Multi Company POS
[product_category_inter_company](product_category_inter_company/) | 14.0.1.1.0 |  | Product categories as company dependent
[product_multi_company](product_multi_company/) | 14.0.1.1.1 |  | Select individually the product template visibility on each company
[product_supplierinfo_group_intercompany](product_supplierinfo_group_intercompany/) | 14.0.1.1.3 |  | Add sequence field on grouped pricelist items
[product_supplierinfo_intercompany](product_supplierinfo_intercompany/) | 14.0.1.1.4 | <a href='https://github.com/PierrickBrun'><img src='https://github.com/PierrickBrun.png' width='32' height='32' style='border-radius:50%;' alt='PierrickBrun'/></a> <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> <a href='https://github.com/kevinkhao'><img src='https://github.com/kevinkhao.png' width='32' height='32' style='border-radius:50%;' alt='kevinkhao'/></a> | Product SupplierInfo Intercompany
[product_supplierinfo_intercompany_multi_company](product_supplierinfo_intercompany_multi_company/) | 14.0.1.3.1 |  | Compatibility of product_multi_company and product_supplierinfo_intercompany
[product_tax_multicompany_default](product_tax_multicompany_default/) | 14.0.1.2.0 | <a href='https://github.com/Shide'><img src='https://github.com/Shide.png' width='32' height='32' style='border-radius:50%;' alt='Shide'/></a> | Product Tax Multi Company Default
[purchase_quick_intercompany](purchase_quick_intercompany/) | 14.0.0.1.1 |  | Purchase Quick Intercompany
[purchase_sale_inter_company](purchase_sale_inter_company/) | 14.0.2.4.1 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Intercompany PO/SO rules
[res_company_code](res_company_code/) | 14.0.1.0.1 |  | Add 'code' field on company model
[stock_intercompany](stock_intercompany/) | 14.0.1.1.1 |  | Stock Intercompany Delivery-Reception

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/oca-custom


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/oca-custom&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/oca-custom/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/oca-custom/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/oca-custom/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/oca-custom/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/oca-custom/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/oca-custom)
[![Translation Status](https://translation.odoo-community.org/widgets/oca-custom-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/oca-custom-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Custom Modules for Odoo Community Association

This project aims to deal with modules related to the Odoo instance of the OCA.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[oca_all](oca_all/) | 14.0.0.0.3 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | All oca modules dependencies
[oca_custom](oca_custom/) | 14.0.1.0.0 |  | Custom Settings for OCA Instance
[oca_event_badge](oca_event_badge/) | 14.0.1.0.0 |  | Creates Custom Event Badges based on the Partner Tags
[oca_psc_team](oca_psc_team/) | 14.0.1.0.0 |  | This module allows you to store PSC details in project.These details will be displayed in PSC Teams in website.
[project_members](project_members/) | 14.0.1.0.0 |  | add members to projects
[website_oca_integrator](website_oca_integrator/) | 14.0.1.0.1 |  | Displays Integrators in website.
[website_oca_psc_team](website_oca_psc_team/) | 14.0.1.0.0 |  | Displays PSC Teams in website.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/odoo-pim


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/odoo-pim&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/odoo-pim/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/odoo-pim/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/odoo-pim/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/odoo-pim/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/odoo-pim/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/odoo-pim)
[![Translation Status](https://translation.odoo-community.org/widgets/odoo-pim-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/odoo-pim-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Product Information Manager

Addons to add PIM functions to Odoo

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[attribute_set](attribute_set/) | 14.0.1.4.0 |  | Attribute Set
[attribute_set_completeness](attribute_set_completeness/) | 14.0.2.0.0 |  | Attribute Set Completeness
[attribute_set_mass_edit](attribute_set_mass_edit/) | 14.0.1.1.0 |  | Attribute Set Mass Edit
[attribute_set_searchable](attribute_set_searchable/) | 14.0.1.0.1 |  | Attribute Set Searchable
[pim](pim/) | 14.0.1.1.0 |  | Product Information Management
[product_attribute_set](product_attribute_set/) | 14.0.1.1.0 |  | Product Attribute Set
[product_attribute_set_completeness](product_attribute_set_completeness/) | 14.0.2.0.0 |  | Product Attribute Set Completeness
[product_search_multi_value](product_search_multi_value/) | 14.0.1.0.1 |  | Product Search Multi Value

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/operating-unit


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# operating-unit
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/operating-unit&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/operating-unit/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/operating-unit/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/operating-unit/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/operating-unit/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/operating-unit/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/operating-unit)
[![Translation Status](https://translation.odoo-community.org/widgets/operating-unit-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/operating-unit-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Operating Units Addons

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_asset_operating_unit](account_asset_operating_unit/) | 14.0.1.0.2 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | This module adds operating unit information to assets.
[account_asset_operating_unit_access_all](account_asset_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Access all OUs' Assets
[account_financial_report_operating_unit](account_financial_report_operating_unit/) | 14.0.1.0.2 |  | Introduces Operating Unit (OU) in financial reports
[account_operating_unit](account_operating_unit/) | 14.0.1.2.0 |  | Introduces Operating Unit (OU) in invoices and Accounting Entries with clearing account
[account_operating_unit_access_all](account_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' Accounting
[agreement_operating_unit](agreement_operating_unit/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | This module adds operating unit information to agreements and service profiles.
[analytic_operating_unit](analytic_operating_unit/) | 14.0.1.0.1 |  | Analytic Operating Unit
[analytic_operating_unit_access_all](analytic_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' Analytics
[contract_operating_unit](contract_operating_unit/) | 14.0.1.1.0 |  | Contract Operating Unit
[contract_operating_unit_access_all](contract_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' Contracts
[crm_operating_unit](crm_operating_unit/) | 14.0.1.0.0 |  | Operating Unit in CRM
[fieldservice_operating_unit](fieldservice_operating_unit/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | This module adds operating unit information to Field Service orders.
[hr_contract_operating_unit](hr_contract_operating_unit/) | 14.0.1.0.0 |  | HR Contract Operating Unit
[hr_expense_operating_unit](hr_expense_operating_unit/) | 14.0.1.0.0 |  | HR Expense Operating Unit
[hr_expense_operating_unit_access_all](hr_expense_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' Expenses
[hr_operating_unit](hr_operating_unit/) | 14.0.1.1.0 |  | HR Operating Unit
[hr_payroll_account_operating_unit](hr_payroll_account_operating_unit/) | 14.0.1.0.0 |  | HR Payroll Account Operating Unit
[mail_template_operating_unit](mail_template_operating_unit/) | 14.0.1.0.0 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Mail Template Operating Unit
[mis_builder_budget_operating_unit](mis_builder_budget_operating_unit/) | 14.0.1.0.0 |  | MIS Builder Budget with Operating Unit
[mis_builder_operating_unit](mis_builder_operating_unit/) | 14.0.1.1.0 |  | MIS Builder with Operating Unit
[mis_builder_operating_unit_access_all](mis_builder_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' MIS Builder
[mrp_operating_unit](mrp_operating_unit/) | 14.0.1.1.0 |  | Operating Unit in MRP
[operating_unit](operating_unit/) | 14.0.1.2.1 |  | An operating unit (OU) is an organizational entity part of a company
[operating_unit_access_all](operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all Operating Units
[pos_operating_unit](pos_operating_unit/) | 14.0.1.0.0 |  | POS Operating Unit Access
[product_operating_unit](product_operating_unit/) | 14.0.1.0.3 |  | Adds the concept of operating unit (OU) in products
[project_operating_unit](project_operating_unit/) | 14.0.1.0.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | This module adds operating unit information to projects and tasks.
[purchase_operating_unit](purchase_operating_unit/) | 14.0.2.1.0 |  | Adds the concecpt of operating unit (OU) in purchase order management
[purchase_operating_unit_access_all](purchase_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' Purchase Orders
[purchase_request_operating_unit](purchase_request_operating_unit/) | 14.0.1.0.0 |  | Operating Unit in Purchase Requests
[purchase_request_operating_unit_access_all](purchase_request_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' Purchase Requests
[purchase_request_to_requisition_operating_unit](purchase_request_to_requisition_operating_unit/) | 14.0.1.0.0 |  | Purchase Request to Call for Bids with Operating Units
[purchase_requisition_operating_unit](purchase_requisition_operating_unit/) | 14.0.1.1.0 |  | Operating Unit in Purchase Requisitions
[purchase_requisition_operating_unit_access_all](purchase_requisition_operating_unit_access_all/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' Purchase Agreement
[report_qweb_operating_unit](report_qweb_operating_unit/) | 14.0.1.1.0 |  | Qweb Report With Operating Unit
[sale_crm_operating_unit](sale_crm_operating_unit/) | 14.0.1.0.0 |  | Sale CRM Operating Unit
[sale_operating_unit](sale_operating_unit/) | 14.0.1.2.0 |  | An operating unit (OU) is an organizational entity part of a company
[sale_stock_operating_unit](sale_stock_operating_unit/) | 14.0.1.0.0 |  | An operating unit (OU) is an organizational entity part of a company
[sale_template_operating_unit](sale_template_operating_unit/) | 14.0.1.0.0 |  | An operating unit (OU) is an organizational entity part of a company
[sales_team_operating_unit](sales_team_operating_unit/) | 14.0.1.0.0 |  | Sales Team Operating Unit
[stock_operating_unit](stock_operating_unit/) | 14.0.1.1.0 |  | Adds the concept of operating unit (OU) in stock management
[stock_operating_unit_access_all](stock_operating_unit_access_all/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Access all OUs' Stock

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/partner-contact


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/partner-contact&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/partner-contact/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/partner-contact/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/partner-contact/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/partner-contact/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/partner-contact/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/partner-contact)
[![Translation Status](https://translation.odoo-community.org/widgets/partner-contact-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/partner-contact-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# All functionalities around partners.

This repository is for all functionality around partners.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[animal](animal/) | 14.0.1.2.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Manage animals information
[animal_owner](animal_owner/) | 14.0.1.2.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Add owner to the animal
[base_country_state_translatable](base_country_state_translatable/) | 14.0.1.0.1 |  | Translate Country States
[base_location](base_location/) | 14.0.1.2.5 |  | Enhanced zip/npa management system
[base_location_geonames_import](base_location_geonames_import/) | 14.0.1.0.2 |  | Import zip entries from Geonames
[base_location_nuts](base_location_nuts/) | 14.0.1.1.0 | <a href='https://github.com/rafaelbn'><img src='https://github.com/rafaelbn.png' width='32' height='32' style='border-radius:50%;' alt='rafaelbn'/></a> <a href='https://github.com/edlopen'><img src='https://github.com/edlopen.png' width='32' height='32' style='border-radius:50%;' alt='edlopen'/></a> | NUTS Regions
[base_partner_sequence](base_partner_sequence/) | 14.0.1.0.2 |  | Sets customer's code from a sequence
[partner_address_street3](partner_address_street3/) | 14.0.1.0.0 |  | Add a third address line on partners
[partner_address_version](partner_address_version/) | 14.0.1.0.0 |  | Partner Address Version
[partner_affiliate](partner_affiliate/) | 14.0.1.0.1 |  | Partner Affiliates
[partner_bank_acc_type_constraint](partner_bank_acc_type_constraint/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Adds constraint on bank account type
[partner_bank_code](partner_bank_code/) | 14.0.1.1.0 |  | Add fields information in banks
[partner_capital](partner_capital/) | 14.0.1.0.0 |  | Partners Capital
[partner_category_security](partner_category_security/) | 14.0.1.0.1 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Partner category security
[partner_category_security_crm](partner_category_security_crm/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Partner category security (crm extension)
[partner_coc](partner_coc/) | 14.0.1.0.1 | <a href='https://github.com/bosd'><img src='https://github.com/bosd.png' width='32' height='32' style='border-radius:50%;' alt='bosd'/></a> | Adds field 'Chamber Of Commerce Registration Number'
[partner_company_group](partner_company_group/) | 14.0.1.2.0 |  | Adds the possibility to add a company group to a company
[partner_company_type](partner_company_type/) | 14.0.1.0.1 |  | Adds a company type to partner that are companies
[partner_contact_access_link](partner_contact_access_link/) | 14.0.1.0.0 | <a href='https://github.com/Yajo'><img src='https://github.com/Yajo.png' width='32' height='32' style='border-radius:50%;' alt='Yajo'/></a> | Allow to visit the full contact form from a company
[partner_contact_address_default](partner_contact_address_default/) | 14.0.1.1.0 |  | Set a default delivery and invoice address for contacts
[partner_contact_age_range](partner_contact_age_range/) | 14.0.1.0.1 |  | Age Range for Contact's
[partner_contact_birthdate](partner_contact_birthdate/) | 14.0.1.0.0 |  | Contact's birthdate
[partner_contact_birthplace](partner_contact_birthplace/) | 14.0.1.0.0 |  | This module allows to define a birthplace for partners.
[partner_contact_department](partner_contact_department/) | 14.0.1.0.1 |  | Assign contacts to departments
[partner_contact_gender](partner_contact_gender/) | 14.0.1.0.1 |  | Add gender field to contacts
[partner_contact_in_several_companies](partner_contact_in_several_companies/) | 14.0.1.1.1 |  | Allow to have one contact in several partners
[partner_contact_job_position](partner_contact_job_position/) | 14.0.1.0.0 |  | Categorize job positions for contacts
[partner_contact_lang](partner_contact_lang/) | 14.0.1.0.0 |  | Manage language in contacts
[partner_contact_nationality](partner_contact_nationality/) | 14.0.1.0.1 |  | Add nationality field to contacts
[partner_contact_personal_information_page](partner_contact_personal_information_page/) | 14.0.1.0.0 |  | Add a page to contacts form to put personal information
[partner_country_lang](partner_country_lang/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Partner language according country
[partner_create_format_phone](partner_create_format_phone/) | 14.0.1.0.0 |  | Auto mobile number format for Partner
[partner_data_vies_populator](partner_data_vies_populator/) | 14.0.1.0.3 |  | Using VIES webservice, name and address information will be fetched and added to the partner.
[partner_deduplicate_acl](partner_deduplicate_acl/) | 14.0.1.0.0 |  | Contact deduplication with fine-grained permission control
[partner_deduplicate_by_ref](partner_deduplicate_by_ref/) | 14.0.1.0.0 |  | Deduplicate Contacts by reference
[partner_deduplicate_by_website](partner_deduplicate_by_website/) | 14.0.1.0.0 |  | Deduplicate Contacts by Website
[partner_deduplicate_filter](partner_deduplicate_filter/) | 14.0.1.0.0 |  | Exclude records from the deduplication
[partner_default_sale_discount](partner_default_sale_discount/) | 14.0.1.0.0 |  | Default sales discount per partner
[partner_disable_gravatar](partner_disable_gravatar/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Disable automatic connection to gravatar.com
[partner_duns](partner_duns/) | 14.0.1.0.1 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Set DUNS (Data Universal Numbering System) on partners
[partner_email_check](partner_email_check/) | 14.0.1.1.1 |  | Validate email address field
[partner_email_duplicate_warn](partner_email_duplicate_warn/) | 14.0.1.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Warning banner on partner form if another partner has the same email
[partner_employee_quantity](partner_employee_quantity/) | 14.0.1.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Know how many employees a partner has
[partner_external_map](partner_external_map/) | 14.0.1.0.0 |  | Add Map and Map Routing buttons on partner form to open GMaps, OSM, Bing and others
[partner_fax](partner_fax/) | 14.0.1.0.0 |  | Add fax number on partner
[partner_firstname](partner_firstname/) | 14.0.1.1.0 |  | Split first name and last name for non company partners
[partner_helper](partner_helper/) | 14.0.1.0.1 |  | Add specific helper methods
[partner_identification](partner_identification/) | 14.0.1.4.0 |  | Partner Identification Numbers
[partner_identification_gln](partner_identification_gln/) | 14.0.1.0.1 |  | This addon extends "Partner Identification Numbers" to provide a number category for GLN registration
[partner_identification_notification](partner_identification_notification/) | 14.0.1.0.0 |  | Partner Identification Notification
[partner_identification_unique_by_category](partner_identification_unique_by_category/) | 14.0.1.0.1 |  | Partner Identification Numbers Unique By Category
[partner_industry_secondary](partner_industry_secondary/) | 14.0.1.0.0 |  | Add secondary partner industries
[partner_iterative_archive](partner_iterative_archive/) | 14.0.1.0.1 |  | Archive all contacts when parent is archived
[partner_label](partner_label/) | 14.0.1.0.1 |  | Print partner labels
[partner_manual_rank](partner_manual_rank/) | 14.0.1.2.0 |  | Be able to manually flag partners as customer or supplier.
[partner_mobile_duplicate_warn](partner_mobile_duplicate_warn/) | 14.0.1.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Warning banner on partner form if another partner has the same mobile
[partner_mobile_unique](partner_mobile_unique/) | 14.0.1.0.0 | <a href='https://github.com/AshishHirapara'><img src='https://github.com/AshishHirapara.png' width='32' height='32' style='border-radius:50%;' alt='AshishHirapara'/></a> | Restriction on partner creation if another partner has the same mobile
[partner_multi_relation](partner_multi_relation/) | 14.0.1.1.0 |  | Partner Relations
[partner_phone_extension](partner_phone_extension/) | 14.0.1.0.1 |  | Partner Phone Number Extension
[partner_phone_secondary](partner_phone_secondary/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Adds a secondary phone number on partners
[partner_phonecall_schedule](partner_phonecall_schedule/) | 14.0.1.0.0 |  | Track the time and days your partners expect phone calls
[partner_pricelist_search](partner_pricelist_search/) | 14.0.1.0.2 |  | Partner pricelist search
[partner_priority](partner_priority/) | 14.0.1.0.0 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Adds priority to partners.
[partner_ref_unique](partner_ref_unique/) | 14.0.1.0.0 |  | Add an unique constraint to partner ref field
[partner_second_lastname](partner_second_lastname/) | 14.0.1.1.0 |  | Have split first and second lastnames
[partner_sequence_address_type](partner_sequence_address_type/) | 14.0.1.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Partner Sequence Address Type
[partner_stage](partner_stage/) | 14.0.2.1.1 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Add lifecycle Stages to Partners
[partner_tier_validation](partner_tier_validation/) | 14.0.3.0.3 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Support a tier validation process for Contacts
[partner_title_order](partner_title_order/) | 14.0.1.0.0 |  | Makes partner title sortable by sequence
[partner_tz](partner_tz/) | 14.0.1.0.1 |  | Remove partner timezone default value and display on form
[partner_vat_unique](partner_vat_unique/) | 14.0.1.0.1 |  | Module to make the VAT number unique for customers and suppliers.
[portal_partner_select_all](portal_partner_select_all/) | 14.0.1.1.0 |  | Portal Partner Select All
[sale_customer_rank](sale_customer_rank/) | 14.0.1.0.0 |  | Update Customer Rank when creating a Sale Order

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/payroll


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Addons to manage your Payroll in Odoo
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/payroll&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/payroll/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/payroll/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/payroll/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/payroll/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/payroll/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/payroll)
[![Translation Status](https://translation.odoo-community.org/widgets/payroll-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/payroll-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Addons to manage your Payroll in Odoo

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[hr_payroll_period](hr_payroll_period/) | 14.0.1.1.0 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> | Add payroll periods
[payroll](payroll/) | 14.0.6.2.4 | <a href='https://github.com/appstogrow'><img src='https://github.com/appstogrow.png' width='32' height='32' style='border-radius:50%;' alt='appstogrow'/></a> <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> | Manage your employee payroll records
[payroll_account](payroll_account/) | 14.0.2.1.2 | <a href='https://github.com/appstogrow'><img src='https://github.com/appstogrow.png' width='32' height='32' style='border-radius:50%;' alt='appstogrow'/></a> <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> | Manage your payroll to accounting
[payroll_contract_advantages](payroll_contract_advantages/) | 14.0.3.0.1 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> | Allow to define contract advantages for employees.
[payroll_hr_public_holidays](payroll_hr_public_holidays/) | 14.0.2.0.0 | <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> | Integration between payroll and hr_public_holidays
[payroll_rule_time_parameter](payroll_rule_time_parameter/) | 14.0.2.0.2 | <a href='https://github.com/appstogrow'><img src='https://github.com/appstogrow.png' width='32' height='32' style='border-radius:50%;' alt='appstogrow'/></a> <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> | Payroll Rule Time Parameter

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/pms


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/pms&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/pms/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/pms/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/pms/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/pms/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/pms/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/pms)
[![Translation Status](https://translation.odoo-community.org/widgets/pms-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/pms-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Property Management System

All-in-One Property Management System (PMS) focused on medium-sizeations.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_asset_pms](account_asset_pms/) | 14.0.1.0.0 |  | Add property in assets configuration
[mis_builder_pms](mis_builder_pms/) | 14.0.1.0.0 |  | Add property in mis builder
[multi_pms_properties](multi_pms_properties/) | 14.0.1.0.0 |  | Multi Properties Manager
[pms](pms/) | 14.0.3.51.0 |  | A property management system
[pms_account_move_budget](pms_account_move_budget/) | 14.0.1.0.0 |  | Add Property Field in Account Move Budget
[pms_housekeeping](pms_housekeeping/) | 14.0.1.0.1 |  | Housekeeping
[pms_hr_property](pms_hr_property/) | 14.0.1.1.0 |  | Adds to the employee the property on which he works.
[pms_l10n_es](pms_l10n_es/) | 14.0.3.5.0 |  | PMS Spanish Adaptation
[pms_l10n_es_sii](pms_l10n_es_sii/) | 14.0.1.1.0 |  | PMS AEAT SII Integration
[pms_rooming_xls](pms_rooming_xls/) | 14.0.1.0.0 |  | Rooming xlsx Management
[pos_pms_link](pos_pms_link/) | 14.0.1.0.0 |  | Allows to use PMS reservations on the POS interface

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/pos


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/pos&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/pos/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/pos/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/pos/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/pos/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/pos/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/pos)
[![Translation Status](https://translation.odoo-community.org/widgets/pos-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/pos-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Point of Sale

This project aims to deal with Odoo modules related to the Point of Sale.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[pos_access_right](pos_access_right/) | 14.0.1.0.2 |  | Point of Sale - Extra Access Right for certain actions
[pos_backend_communication](pos_backend_communication/) | 14.0.1.0.1 | <a href='https://github.com/hparfr'><img src='https://github.com/hparfr.png' width='32' height='32' style='border-radius:50%;' alt='hparfr'/></a> | Communicate with odoo's backend from POS.
[pos_cash_move_reason](pos_cash_move_reason/) | 14.0.1.1.2 |  | POS cash in-out reason
[pos_config_logo](pos_config_logo/) | 14.0.1.0.0 |  | Set logotypes different from the company's one
[pos_customer_display](pos_customer_display/) | 14.0.1.1.0 |  | Manage LED Customer Display device from POS front end
[pos_customer_required](pos_customer_required/) | 14.0.1.0.0 |  | Point of Sale Require Customer
[pos_customer_tree_view_vat](pos_customer_tree_view_vat/) | 14.0.1.0.1 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> | Point of Sale: Show VAT number at Customer Tree View
[pos_default_partner](pos_default_partner/) | 14.0.1.0.0 |  | Add a default customer in pos order
[pos_disable_pricelist_selection](pos_disable_pricelist_selection/) | 14.0.2.0.1 | <a href='https://github.com/ilyasprogrammer'><img src='https://github.com/ilyasprogrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasprogrammer'/></a> | Disable Pricelist selection button in POS
[pos_edit_order_line](pos_edit_order_line/) | 14.0.1.0.2 |  | POS Edit Order Line
[pos_empty_home](pos_empty_home/) | 14.0.1.0.0 |  | Point of Sale - Hide products if no category is selected
[pos_escpos_status](pos_escpos_status/) | 14.0.1.0.0 |  | Point of sale: fetch status for 'escpos' driver
[pos_fixed_discount](pos_fixed_discount/) | 14.0.1.0.3 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Allow to apply discounts with fixed amount
[pos_global_discount_in_line](pos_global_discount_in_line/) | 14.0.1.0.0 |  | Order discount in line instead of discount product
[pos_hide_banknote_button](pos_hide_banknote_button/) | 14.0.1.0.1 |  | Hide useless Banknote buttons in the PoS (+10, +20, +50)
[pos_margin](pos_margin/) | 14.0.1.0.4 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Margin on PoS Order
[pos_no_cash_bank_statement](pos_no_cash_bank_statement/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Generate bank statements for all payment methods, not only cash
[pos_order_mgmt](pos_order_mgmt/) | 14.0.1.0.2 |  | Manage old POS Orders from the frontend
[pos_order_product_search](pos_order_product_search/) | 14.0.1.0.0 |  | Search for orders by product fields
[pos_order_remove_line](pos_order_remove_line/) | 14.0.1.0.0 | <a href='https://github.com/robyf70'><img src='https://github.com/robyf70.png' width='32' height='32' style='border-radius:50%;' alt='robyf70'/></a> | Add button to remove POS order line.
[pos_order_return](pos_order_return/) | 14.0.1.0.4 |  | Point of Sale Order Return
[pos_order_to_sale_order](pos_order_to_sale_order/) | 14.0.1.0.2 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | PoS Order To Sale Order
[pos_partner_birthdate](pos_partner_birthdate/) | 14.0.1.0.2 | <a href='https://github.com/ecino'><img src='https://github.com/ecino.png' width='32' height='32' style='border-radius:50%;' alt='ecino'/></a> | Adds the birthdate in the customer screen of POS
[pos_partner_firstname](pos_partner_firstname/) | 14.0.1.0.1 | <a href='https://github.com/robyf70'><img src='https://github.com/robyf70.png' width='32' height='32' style='border-radius:50%;' alt='robyf70'/></a> | POS Support of partner firstname
[pos_payment_change](pos_payment_change/) | 14.0.1.0.4 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Allow cashier to change order payments, as long as the session is not closed.
[pos_payment_method_cashdro](pos_payment_method_cashdro/) | 14.0.1.0.1 |  | Allows to pay with CashDro Terminals on the Point of Sale
[pos_payment_terminal](pos_payment_terminal/) | 14.0.2.1.0 |  | Point of sale: support generic payment terminal
[pos_picking_delayed](pos_picking_delayed/) | 14.0.1.0.0 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Delay the creation of the picking when PoS order is created
[pos_pricelist_show_discount](pos_pricelist_show_discount/) | 14.0.1.0.5 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | PoS: show appropriate discount when discounting from pricelist
[pos_product_display_default_code](pos_product_display_default_code/) | 14.0.1.0.1 |  | pos: display product default code before product name
[pos_product_multi_barcode](pos_product_multi_barcode/) | 14.0.1.0.2 |  | Make product multi barcodes usable in the point of sale
[pos_product_sort](pos_product_sort/) | 14.0.1.0.0 |  | sort the products by name in the point of sale instead of sorting them by the sequence field.
[pos_product_template](pos_product_template/) | 14.0.1.0.3 |  | Manage Product Template in Front End Point Of Sale
[pos_product_template_configurator](pos_product_template_configurator/) | 14.0.1.0.0 | <a href='https://github.com/GabbasovDinar'><img src='https://github.com/GabbasovDinar.png' width='32' height='32' style='border-radius:50%;' alt='GabbasovDinar'/></a> <a href='https://github.com/isserver1'><img src='https://github.com/isserver1.png' width='32' height='32' style='border-radius:50%;' alt='isserver1'/></a> | Manage Product Template in Front End Point Of Sale via Configurator
[pos_receipt_hide_price](pos_receipt_hide_price/) | 14.0.1.0.1 |  | Add button to remove price from receipt.
[pos_report_discount](pos_report_discount/) | 14.0.1.0.0 | <a href='https://github.com/dessanhemrayev'><img src='https://github.com/dessanhemrayev.png' width='32' height='32' style='border-radius:50%;' alt='dessanhemrayev'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | POS Report Discount
[pos_report_session_summary](pos_report_session_summary/) | 14.0.1.0.3 |  | Adds a Session Summary PDF report on the POS session
[pos_require_product_quantity](pos_require_product_quantity/) | 14.0.1.0.0 |  | A popup is shown if product quantity is set to 0 for one or more order lines when clicking on "Payment" button.
[pos_reset_search](pos_reset_search/) | 14.0.1.0.1 | <a href='https://github.com/fkawala'><img src='https://github.com/fkawala.png' width='32' height='32' style='border-radius:50%;' alt='fkawala'/></a> | Point of Sale - Clear product search when user clicks on a product.
[pos_return_voucher](pos_return_voucher/) | 14.0.1.0.0 |  | Point of Sale - Manage return vouchers
[pos_reuse_pricelist](pos_reuse_pricelist/) | 14.0.1.0.1 |  | PoS reuse pricelist
[pos_sale_order_load](pos_sale_order_load/) | 14.0.1.0.4 |  | Point of sale: Import a sales order in an active session of POS
[pos_session_pay_invoice](pos_session_pay_invoice/) | 14.0.1.1.0 |  | Pay and receive invoices from PoS Session
[pos_show_clock](pos_show_clock/) | 14.0.1.0.0 | <a href='https://github.com/mileo'><img src='https://github.com/mileo.png' width='32' height='32' style='border-radius:50%;' alt='mileo'/></a> <a href='https://github.com/ygcarvalh'><img src='https://github.com/ygcarvalh.png' width='32' height='32' style='border-radius:50%;' alt='ygcarvalh'/></a> <a href='https://github.com/felipezago'><img src='https://github.com/felipezago.png' width='32' height='32' style='border-radius:50%;' alt='felipezago'/></a> | Point of Sale: Display Current Date and Time on POS sreen
[pos_show_config_name](pos_show_config_name/) | 14.0.1.0.0 |  | Point of sale: show pos config name
[pos_supplierinfo_barcode](pos_supplierinfo_barcode/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Search products by supplier barcode
[pos_supplierinfo_search](pos_supplierinfo_search/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Search products by supplier data
[pos_ticket_without_price](pos_ticket_without_price/) | 14.0.1.0.0 |  | Adds receipt ticket without price or taxes
[pos_timeout](pos_timeout/) | 14.0.1.0.0 |  | Set the timeout of the point of sale
[pos_user_restriction](pos_user_restriction/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Restrict some users to see and use only certain points of sale
[pos_warning_exiting](pos_warning_exiting/) | 14.0.1.0.0 |  | Add warning at exiting the PoS front office UI if there are pending draft orders

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/product-attribute


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# product-attribute
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/product-attribute&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/product-attribute/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/product-attribute/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/product-attribute/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/product-attribute/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/product-attribute/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/product-attribute)
[![Translation Status](https://translation.odoo-community.org/widgets/product-attribute-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/product-attribute-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_product_mass_addition](base_product_mass_addition/) | 14.0.1.2.1 |  | Base Product Mass Addition
[packaging_uom](packaging_uom/) | 14.0.1.0.1 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Use uom in package
[pos_product_cost_security](pos_product_cost_security/) | 14.0.1.0.2 |  | Compatibility between Point of Sale and Product Cost Security
[product_assortment](product_assortment/) | 14.0.1.1.1 |  | Adds the ability to manage products assortment
[product_assortment_description](product_assortment_description/) | 14.0.1.0.1 |  | Description field for assortment
[product_attribute_archive](product_attribute_archive/) | 14.0.1.0.0 |  | Add an active field on product attributes
[product_attribute_value_menu](product_attribute_value_menu/) | 14.0.2.0.2 |  | Product attributes values tree and form. Import attribute values.
[product_attribute_variant_rules](product_attribute_variant_rules/) | 14.0.1.0.1 |  | Add better rules for product variants generation from attributes
[product_barcode_required](product_barcode_required/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Make product barcode required when enabled
[product_bom_revision](product_bom_revision/) | 14.0.1.0.1 |  | Store the revision of a product and a BOM
[product_categ_image](product_categ_image/) | 14.0.1.0.0 |  | Add image on product category
[product_category_active](product_category_active/) | 14.0.1.0.0 |  | Add option to archive product categories
[product_category_code](product_category_code/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to define a code on product categories
[product_category_code_unique](product_category_code_unique/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to set product category code field as unique
[product_category_description](product_category_description/) | 14.0.1.0.0 | <a href='https://github.com/MarcBForgeFlow'><img src='https://github.com/MarcBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='MarcBForgeFlow'/></a> | Allows to add a detailed description for a product category.
[product_category_product_link](product_category_product_link/) | 14.0.1.0.1 |  | Allows to get products from a category
[product_category_type](product_category_type/) | 14.0.1.0.1 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Add Type field on Product Categories to distinguish between parent and final categories
[product_code_mandatory](product_code_mandatory/) | 14.0.1.0.1 |  | Set Product Internal Reference as a required field
[product_code_unique](product_code_unique/) | 14.0.1.0.0 |  | Set Product Internal Reference as Unique
[product_cost_security](product_cost_security/) | 14.0.1.0.0 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Product cost security restriction view
[product_custom_info](product_custom_info/) | 14.0.1.0.1 |  | Add custom field in products
[product_dimension](product_dimension/) | 14.0.1.0.0 |  | Product Dimension
[product_eprel](product_eprel/) | 14.0.1.0.0 |  | Manage EPREL model identifiers and energy label data for products.
[product_expiry_configurable](product_expiry_configurable/) | 14.0.1.0.0 |  | This model allows setting expiry times on category and to use the 'end_of_life' date for the computation of lot dates
[product_form_pricelist](product_form_pricelist/) | 14.0.1.0.1 |  | Show/edit pricelist in product form
[product_internal_reference_generator](product_internal_reference_generator/) | 14.0.1.1.1 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> | Product template and variant reference based on sequence
[product_logistics_uom](product_logistics_uom/) | 14.0.1.0.2 | <a href='https://github.com/hparfr'><img src='https://github.com/hparfr.png' width='32' height='32' style='border-radius:50%;' alt='hparfr'/></a> | Configure product weights and volume UoM
[product_lot_sequence](product_lot_sequence/) | 14.0.1.1.0 |  | Adds ability to define a lot sequence from the product
[product_main_supplierinfo](product_main_supplierinfo/) | 14.0.1.0.2 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Display the main vendor of a product.
[product_manufacturer](product_manufacturer/) | 14.0.1.0.2 |  | Adds manufacturers and attributes on the product view.
[product_medical](product_medical/) | 14.0.1.0.1 |  | Base structure to handle medical products
[product_model_viewer](product_model_viewer/) | 14.0.1.0.1 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | 3D model viewer for products
[product_multi_category](product_multi_category/) | 14.0.1.0.1 |  | Product - Many Categories
[product_multi_image](product_multi_image/) | 14.0.1.0.1 |  | Multiple Images in Products
[product_multi_price](product_multi_price/) | 14.0.1.0.0 |  | Product Multi Price
[product_net_weight](product_net_weight/) | 14.0.1.0.1 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Add 'Net Weight' on product models
[product_order_noname](product_order_noname/) | 14.0.2.0.0 | <a href='https://github.com/WR-96'><img src='https://github.com/WR-96.png' width='32' height='32' style='border-radius:50%;' alt='WR-96'/></a> <a href='https://github.com/moylop260'><img src='https://github.com/moylop260.png' width='32' height='32' style='border-radius:50%;' alt='moylop260'/></a> <a href='https://github.com/luisg123v'><img src='https://github.com/luisg123v.png' width='32' height='32' style='border-radius:50%;' alt='luisg123v'/></a> | Speedup product retrieve
[product_packaging_dimension](product_packaging_dimension/) | 14.0.1.1.0 |  | Manage packaging dimensions and weight
[product_packaging_type](product_packaging_type/) | 14.0.0.2.0 |  | Product Packaging Type
[product_packaging_type_pallet](product_packaging_type_pallet/) | 14.0.1.0.1 |  | Manage packaging of pallet type
[product_packaging_type_required](product_packaging_type_required/) | 14.0.1.1.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> <a href='https://github.com/dcrier'><img src='https://github.com/dcrier.png' width='32' height='32' style='border-radius:50%;' alt='dcrier'/></a> | Product Packaging Type Required
[product_packaging_type_vendor](product_packaging_type_vendor/) | 14.0.1.0.0 |  | Allows to mark a packaging type as vendor specific
[product_packaging_unit_price_calculator](product_packaging_unit_price_calculator/) | 14.0.1.1.1 |  | Wizard to calculate a unit price from a packaging price
[product_pricelist_assortment](product_pricelist_assortment/) | 14.0.2.2.0 |  | Product assortment and pricelist
[product_pricelist_button_box](product_pricelist_button_box/) | 14.0.1.0.1 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to define a button_box section on pricelist form
[product_pricelist_direct_print](product_pricelist_direct_print/) | 14.0.2.0.0 |  | Print price list from menu option, product templates, products variants or price lists
[product_pricelist_direct_print_company_group](product_pricelist_direct_print_company_group/) | 14.0.1.0.0 |  | Print Pricelist items using the company group model
[product_pricelist_revision](product_pricelist_revision/) | 14.0.1.0.2 |  | Product Pricelist Revision
[product_pricelist_supplierinfo](product_pricelist_supplierinfo/) | 14.0.1.1.1 |  | Allows to create priceslists based on supplier info
[product_product_template_navigation](product_product_template_navigation/) | 14.0.1.0.1 |  | Adds a button in product to view the template
[product_profile](product_profile/) | 14.0.1.0.1 | <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> <a href='https://github.com/kevinkhao'><img src='https://github.com/kevinkhao.png' width='32' height='32' style='border-radius:50%;' alt='kevinkhao'/></a> | Allow to configure a product in 1 click
[product_readonly_security](product_readonly_security/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Product Readonly Security
[product_restricted_type](product_restricted_type/) | 14.0.1.0.1 |  | Product Restricted Type
[product_route_mto](product_route_mto/) | 14.0.1.0.0 |  | This module allows to compute if a product is an 'MTO' one from its configured routes
[product_sale_manufactured_for](product_sale_manufactured_for/) | 14.0.1.1.0 |  | Allows to indicate in products that they were made specifically for some customers.
[product_search_by_display_name](product_search_by_display_name/) | 14.0.1.0.0 | <a href='https://github.com/cuongnmtm'><img src='https://github.com/cuongnmtm.png' width='32' height='32' style='border-radius:50%;' alt='cuongnmtm'/></a> | Product Search By Display Name
[product_seasonality](product_seasonality/) | 14.0.1.3.0 |  | Define rules for products' seasonal availability
[product_secondary_unit](product_secondary_unit/) | 14.0.1.0.4 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Set a secondary unit per product
[product_sequence](product_sequence/) | 14.0.2.0.1 |  | Product Sequence
[product_state](product_state/) | 14.0.1.1.5 | <a href='https://github.com/emagdalenaC2i'><img src='https://github.com/emagdalenaC2i.png' width='32' height='32' style='border-radius:50%;' alt='emagdalenaC2i'/></a> | Module introducing a state field on product template
[product_state_active](product_state_active/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to define option on product state to activate or inactivate product
[product_state_history](product_state_history/) | 14.0.1.0.2 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to store product state history for reporting purpose
[product_status](product_status/) | 14.0.1.0.3 |  | Product Status Computed From Fields
[product_stock_state](product_stock_state/) | 14.0.1.1.0 | <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> <a href='https://github.com/kevinkhao'><img src='https://github.com/kevinkhao.png' width='32' height='32' style='border-radius:50%;' alt='kevinkhao'/></a> | Compute the state of a product's stockthe stock level and sale_ok field
[product_supplierinfo_archive](product_supplierinfo_archive/) | 14.0.1.1.0 | <a href='https://github.com/GuillemCForgeFlow'><img src='https://github.com/GuillemCForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='GuillemCForgeFlow'/></a> <a href='https://github.com/AlvaroTForgeFlow'><img src='https://github.com/AlvaroTForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='AlvaroTForgeFlow'/></a> <a href='https://github.com/OriolVForgeFlow'><img src='https://github.com/OriolVForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='OriolVForgeFlow'/></a> | Add the active field to the product supplier info
[product_supplierinfo_for_customer](product_supplierinfo_for_customer/) | 14.0.2.0.3 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Allows to define prices for customers in the products
[product_supplierinfo_for_customer_group](product_supplierinfo_for_customer_group/) | 14.0.1.0.0 |  | Fixes compatibility of product_supplierinfo_for_customer and product_supplierinfo_group
[product_supplierinfo_group](product_supplierinfo_group/) | 14.0.2.0.3 |  | Product Supplierinfo Group
[product_supplierinfo_revision](product_supplierinfo_revision/) | 14.0.1.0.0 |  | Product Supplierinfo Revision
[product_supplierinfo_stock_picking_type](product_supplierinfo_stock_picking_type/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Product supplierinfo stock picking type
[product_template_tags](product_template_tags/) | 14.0.1.2.0 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | This addon allow to add tags on products
[product_template_tags_code](product_template_tags_code/) | 14.0.1.0.1 |  | This addon allow to add code on products tags
[product_tier_validation](product_tier_validation/) | 14.0.2.0.2 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Support a tier validation process for Products
[product_total_weight_from_packaging](product_total_weight_from_packaging/) | 14.0.1.1.1 |  | Compute estimated weight based on product's packaging weights
[product_uom_updatable](product_uom_updatable/) | 14.0.1.0.1 |  | allows products uom to be modified after be used in a stock picking if the product uom is of the same category
[product_variant_attribute_name_manager](product_variant_attribute_name_manager/) | 14.0.1.1.1 | <a href='https://github.com/JordiMForgeFlow'><img src='https://github.com/JordiMForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiMForgeFlow'/></a> | Manage how to display the attributes on the product variant name.
[product_variant_company](product_variant_company/) | 14.0.1.0.0 | <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> <a href='https://github.com/Volodiay622'><img src='https://github.com/Volodiay622.png' width='32' height='32' style='border-radius:50%;' alt='Volodiay622'/></a> | Product Company Storage
[product_video_link](product_video_link/) | 14.0.1.0.2 |  | Link Video on product and category
[product_weight](product_weight/) | 14.0.1.0.1 |  | Allows to calculate products weight from its components.
[product_weight_logistics_uom](product_weight_logistics_uom/) | 14.0.1.0.0 | <a href='https://github.com/hparfr'><img src='https://github.com/hparfr.png' width='32' height='32' style='border-radius:50%;' alt='hparfr'/></a> | Glue module for product_weight and product_logistics_uom
[purchase_product_template_tags](purchase_product_template_tags/) | 14.0.1.1.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Show product tags menu in Purchase app
[sale_product_template_tags](sale_product_template_tags/) | 14.0.1.1.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Show product tags menu in Sale app
[stock_product_template_tags](stock_product_template_tags/) | 14.0.1.1.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Show product tags menu in Inventory app
[uom_extra_data](uom_extra_data/) | 14.0.1.0.1 |  | Have mm, ml, week, work_week uom

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/product-configurator


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/product-configurator&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/product-configurator.svg?branch=14.0)](https://travis-ci.com/OCA/product-configurator)
[![codecov](https://codecov.io/gh/OCA/product-configurator/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/product-configurator)
[![Translation Status](https://translation.odoo-community.org/widgets/product-configurator-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/product-configurator-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Product Configurator

Advanced Product Configurator, based on the Pledra project,
https://github.com/pledra/odoo-product-configurator.

This repository supports Odoo versions 14.0 and later.
For previous Odoo versions, please refer to the Pledra repository.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[product_configurator](product_configurator/) | 14.0.1.4.0 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | Base for product configuration interface modules
[product_configurator_mrp](product_configurator_mrp/) | 14.0.1.3.0 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | BOM Support for configurable products
[product_configurator_mrp_component](product_configurator_mrp_component/) | 14.0.1.1.3 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | BOM Support for configurable products
[product_configurator_purchase](product_configurator_purchase/) | 14.0.1.1.0 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | Product configuration interface for Purchase
[product_configurator_restriction_policy](product_configurator_restriction_policy/) | 14.0.1.0.0 |  | Adds a Restriction Policy for processing restrictions.
[product_configurator_sale](product_configurator_sale/) | 14.0.1.2.0 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | Product configuration interface modules for Sale
[product_configurator_sale_mrp](product_configurator_sale_mrp/) | 14.0.1.0.2 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | BOM Support for sales wizard
[product_configurator_stock](product_configurator_stock/) | 14.0.1.1.0 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | Product configuration interface module for Stock
[website_product_configurator](website_product_configurator/) | 14.0.1.2.0 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | Configure products in e-shop
[website_product_configurator_mrp](website_product_configurator_mrp/) | 14.0.1.0.0 | <a href='https://github.com/PCatinean'><img src='https://github.com/PCatinean.png' width='32' height='32' style='border-radius:50%;' alt='PCatinean'/></a> | Website integration of MRP

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/product-pack


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/product-pack&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/product-pack/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/product-pack/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/product-pack/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/product-pack/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/product-pack/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/product-pack)
[![Translation Status](https://translation.odoo-community.org/widgets/product-pack-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/product-pack-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Product pack

Sale and manage product pack (it's closed to kit nomenclature concept with more options)

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[pos_product_pack](pos_product_pack/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to sell product packs on POS sessions
[product_pack](product_pack/) | 14.0.1.1.2 | <a href='https://github.com/ernestotejeda'><img src='https://github.com/ernestotejeda.png' width='32' height='32' style='border-radius:50%;' alt='ernestotejeda'/></a> | This module allows you to set a product as a Pack
[sale_product_pack](sale_product_pack/) | 14.0.1.1.2 | <a href='https://github.com/ernestotejeda'><img src='https://github.com/ernestotejeda.png' width='32' height='32' style='border-radius:50%;' alt='ernestotejeda'/></a> | This module allows you to sell product packs
[stock_product_pack](stock_product_pack/) | 14.0.1.0.1 | <a href='https://github.com/ernestotejeda'><img src='https://github.com/ernestotejeda.png' width='32' height='32' style='border-radius:50%;' alt='ernestotejeda'/></a> | This module allows you to get the right available quantities of the packs

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/product-variant


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# product-variant
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/product-variant&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/product-variant/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/product-variant/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/product-variant/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/product-variant/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/product-variant/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/product-variant)
[![Translation Status](https://translation.odoo-community.org/widgets/product-variant-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/product-variant-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[product_matrix_show_color](product_matrix_show_color/) | 14.0.1.0.0 |  | Technical module: Show attribute color in product matrix table
[product_matrix_sticky_header](product_matrix_sticky_header/) | 14.0.1.0.1 |  | Technical module: Add sticky header for Matrix Product
[product_variant_configurator](product_variant_configurator/) | 14.0.1.0.0 |  | Provides an abstract model for product variant configuration.
[product_variant_configurator_manual_creation](product_variant_configurator_manual_creation/) | 14.0.1.0.1 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Provides a wizards to make variants on demand
[product_variant_default_code](product_variant_default_code/) | 14.0.3.0.4 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | Product Variant Default Code
[product_variant_inactive](product_variant_inactive/) | 14.0.2.0.3 |  | Product Variant Inactive
[product_variant_sale_price](product_variant_sale_price/) | 14.0.1.0.0 |  | Allows to write fixed prices in product variants
[product_variant_tree_qty_available](product_variant_tree_qty_available/) | 14.0.1.0.0 | <a href='https://github.com/dessanhemrayev'><img src='https://github.com/dessanhemrayev.png' width='32' height='32' style='border-radius:50%;' alt='dessanhemrayev'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Adds the 'QTY' button to product variant tree view
[sale_order_line_variant_description](sale_order_line_variant_description/) | 14.0.1.0.0 |  | Sale order line variant description

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/project


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# project
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/project&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/project/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/project/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/project/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/project/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/project/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/project)
[![Translation Status](https://translation.odoo-community.org/widgets/project-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/project-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[project_analytic_code](project_analytic_code/) | 14.0.1.0.0 |  | Search projects by analytic account code.
[project_category](project_category/) | 14.0.1.0.0 |  | Project Types
[project_deadline](project_deadline/) | 14.0.1.0.0 |  | Start date and deadline of projects.
[project_duplicate_subtask](project_duplicate_subtask/) | 14.0.1.0.0 |  | The module adds an action to duplicate tasks with the child subtasks
[project_forecast_line](project_forecast_line/) | 14.0.1.0.6 | <a href='https://github.com/ntsirintanis'><img src='https://github.com/ntsirintanis.png' width='32' height='32' style='border-radius:50%;' alt='ntsirintanis'/></a> | Project Forecast Lines
[project_forecast_line_bokeh_chart](project_forecast_line_bokeh_chart/) | 14.0.1.0.2 | <a href='https://github.com/ntsirintanis'><img src='https://github.com/ntsirintanis.png' width='32' height='32' style='border-radius:50%;' alt='ntsirintanis'/></a> | Project Forecast Lines Bokeh Chart
[project_forecast_line_deadline](project_forecast_line_deadline/) | 14.0.1.0.0 | <a href='https://github.com/ntsirintanis'><img src='https://github.com/ntsirintanis.png' width='32' height='32' style='border-radius:50%;' alt='ntsirintanis'/></a> | Project Forecast end date based on deadline of task.
[project_forecast_line_milestone](project_forecast_line_milestone/) | 14.0.1.0.0 | <a href='https://github.com/ntsirintanis'><img src='https://github.com/ntsirintanis.png' width='32' height='32' style='border-radius:50%;' alt='ntsirintanis'/></a> | Project Forecast Line dates according to Milestone target date
[project_forecast_line_priority](project_forecast_line_priority/) | 14.0.1.0.1 | <a href='https://github.com/ntsirintanis'><img src='https://github.com/ntsirintanis.png' width='32' height='32' style='border-radius:50%;' alt='ntsirintanis'/></a> | Project Forecast Line dates according to task priority
[project_gtd](project_gtd/) | 14.0.1.0.1 |  | Personal Tasks, Contexts, Timeboxes
[project_hr](project_hr/) | 14.0.1.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Link HR with project
[project_key](project_key/) | 14.0.1.0.2 |  | Module decorates projects and tasks with Project Key
[project_list](project_list/) | 14.0.1.0.0 |  | Projects list view
[project_mail_chatter](project_mail_chatter/) | 14.0.1.1.0 |  | Add message chatter on the Project form.
[project_milestone](project_milestone/) | 14.0.1.4.1 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Project Milestones
[project_parent_task_filter](project_parent_task_filter/) | 14.0.1.2.1 |  | Add filters to show the parent or non parent tasks
[project_purchase_link](project_purchase_link/) | 14.0.1.0.0 | <a href='https://github.com/udesai'><img src='https://github.com/udesai.png' width='32' height='32' style='border-radius:50%;' alt='udesai'/></a> <a href='https://github.com/OCA'><img src='https://github.com/OCA.png' width='32' height='32' style='border-radius:50%;' alt='OCA'/></a> | Project Purchase Link
[project_recalculate](project_recalculate/) | 14.0.1.0.0 |  | Project Recalculate
[project_role](project_role/) | 14.0.1.0.1 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Project role-based roster
[project_sequence](project_sequence/) | 14.0.0.2.0 | <a href='https://github.com/yajo'><img src='https://github.com/yajo.png' width='32' height='32' style='border-radius:50%;' alt='yajo'/></a> <a href='https://github.com/anddago78'><img src='https://github.com/anddago78.png' width='32' height='32' style='border-radius:50%;' alt='anddago78'/></a> | Add a sequence field to projects, filled automatically
[project_stage_closed](project_stage_closed/) | 14.0.2.0.1 |  | Project Task Stage Closed
[project_stage_mgmt](project_stage_mgmt/) | 14.0.1.0.0 | <a href='https://github.com/DavidJForgeFlow'><img src='https://github.com/DavidJForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='DavidJForgeFlow'/></a> | Allows to assign and create stages on project creation wizard
[project_stage_state](project_stage_state/) | 14.0.1.1.0 |  | Restore State attribute removed from Project Stages in 8.0
[project_status](project_status/) | 14.0.1.0.1 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Project Status
[project_stock](project_stock/) | 14.0.1.1.4 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Project Stock
[project_stock_product_set](project_stock_product_set/) | 14.0.1.0.3 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Project Stock Product Set
[project_stock_request](project_stock_request/) | 14.0.1.0.0 |  | Create stock requests from a projects and project tasks
[project_tag](project_tag/) | 14.0.1.1.0 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Project Tags
[project_task_add_very_high](project_task_add_very_high/) | 14.0.1.1.0 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> | Adds extra options 'High' and 'Very High' on tasks
[project_task_code](project_task_code/) | 14.0.1.0.2 |  | Sequential Code for Tasks
[project_task_default_stage](project_task_default_stage/) | 14.0.1.1.0 |  | Recovery default task stages for projects from v8
[project_task_dependency](project_task_dependency/) | 14.0.1.1.0 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> | Enables to define dependencies (other tasks) of a task
[project_task_description_template](project_task_description_template/) | 14.0.1.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Module for Task Templates
[project_task_digitized_signature](project_task_digitized_signature/) | 14.0.1.0.0 |  | Project Task Digitized Signature
[project_task_material](project_task_material/) | 14.0.1.0.1 |  | Record products spent in a Task
[project_task_note](project_task_note/) | 14.0.1.0.0 | <a href='https://github.com/carolina-fernandez'><img src='https://github.com/carolina-fernandez.png' width='32' height='32' style='border-radius:50%;' alt='carolina-fernandez'/></a> | Add notes in project tasks
[project_task_project_required](project_task_project_required/) | 14.0.1.0.0 |  | Set project on task as a mandatory field
[project_task_pull_request](project_task_pull_request/) | 14.0.1.2.0 |  | Adds a field for a PR URI to project tasks
[project_task_recurring_activity](project_task_recurring_activity/) | 14.0.1.0.0 | <a href='https://github.com/dessanhemrayev'><img src='https://github.com/dessanhemrayev.png' width='32' height='32' style='border-radius:50%;' alt='dessanhemrayev'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Project Task Recurring Activity
[project_task_send_by_mail](project_task_send_by_mail/) | 14.0.1.0.0 |  | Send task report by email
[project_template](project_template/) | 14.0.1.2.0 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Project Templates
[project_template_milestone](project_template_milestone/) | 14.0.1.0.0 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Adds function to copy of milestones when creating a project from template
[project_timeline](project_timeline/) | 14.0.2.2.0 |  | Timeline view for projects
[project_timeline_hr_timesheet](project_timeline_hr_timesheet/) | 14.0.1.0.1 |  | Shows the progress of tasks on the timeline view.
[project_timeline_task_dependency](project_timeline_task_dependency/) | 14.0.1.0.0 |  | Render arrows between dependencies.
[project_timesheet_time_control](project_timesheet_time_control/) | 14.0.1.1.1 | <a href='https://github.com/ernestotejeda'><img src='https://github.com/ernestotejeda.png' width='32' height='32' style='border-radius:50%;' alt='ernestotejeda'/></a> | Project timesheet time control
[project_timesheet_time_control_sale](project_timesheet_time_control_sale/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> <a href='https://github.com/bosd'><img src='https://github.com/bosd.png' width='32' height='32' style='border-radius:50%;' alt='bosd'/></a> | Make 'Project timesheet time control' and 'Sales Timesheet' work together
[project_wbs](project_wbs/) | 14.0.1.0.4 |  | Apply Work Breakdown Structure
[sale_project_service_tracking_copy_tasks](sale_project_service_tracking_copy_tasks/) | 14.0.1.0.1 | <a href='https://github.com/shide'><img src='https://github.com/shide.png' width='32' height='32' style='border-radius:50%;' alt='shide'/></a> <a href='https://github.com/EmilioPascual'><img src='https://github.com/EmilioPascual.png' width='32' height='32' style='border-radius:50%;' alt='EmilioPascual'/></a> | Copy tasks into sale order's project

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/project-agile


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/project-agile&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/project-agile.svg?branch=14.0)](https://travis-ci.com/OCA/project-agile)
[![codecov](https://codecov.io/gh/OCA/project-agile/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/project-agile)
[![Translation Status](https://translation.odoo-community.org/widgets/project-agile-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/project-agile-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# project-agile

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[project_scrum](project_scrum/) | 14.0.1.0.0 |  | Use Scrum Method to manage your project

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/project-reporting


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/project-reporting&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/project-reporting.svg?branch=14.0)](https://travis-ci.com/OCA/project-reporting)
[![codecov](https://codecov.io/gh/OCA/project-reporting/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/project-reporting)
[![Translation Status](https://translation.odoo-community.org/widgets/project-reporting-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/project-reporting-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# project-reporting

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[project_task_report](project_task_report/) | 14.0.1.0.0 |  | Basic report for project tasks.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/purchase-reporting


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/purchase-reporting&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/purchase-reporting.svg?branch=14.0)](https://travis-ci.com/OCA/purchase-reporting)
[![codecov](https://codecov.io/gh/OCA/purchase-reporting/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/purchase-reporting)
[![Translation Status](https://translation.odoo-community.org/widgets/purchase-reporting-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/purchase-reporting-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# purchase-reporting

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[purchase_backorder](purchase_backorder/) | 14.0.1.1.1 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> | Report of Un-Invoiced Goods Received and Backorders
[purchase_comment_template](purchase_comment_template/) | 14.0.1.0.0 |  | Comments texts templates on Purchase documents
[purchase_incoming_product](purchase_incoming_product/) | 14.0.1.0.0 |  | Module that generates a view for incoming products
[purchase_report_date_format](purchase_report_date_format/) | 14.0.1.0.0 |  | Purchase Report Date Format
[purchase_requisition_blanket_order_report](purchase_requisition_blanket_order_report/) | 14.0.1.0.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Improvement of call for tenders report for blanket orders

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/purchase-workflow


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# purchase-workflow
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/purchase-workflow&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/purchase-workflow/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/purchase-workflow/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/purchase-workflow/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/purchase-workflow/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/purchase-workflow/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/purchase-workflow)
[![Translation Status](https://translation.odoo-community.org/widgets/purchase-workflow-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/purchase-workflow-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[partner_supplierinfo_smartbutton](partner_supplierinfo_smartbutton/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Access supplied products from the vendor
[procurement_batch_generator](procurement_batch_generator/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Wizard to replenish from product tree view
[procurement_purchase_no_grouping](procurement_purchase_no_grouping/) | 14.0.1.1.0 |  | Procurement Purchase No Grouping
[product_form_purchase_link](product_form_purchase_link/) | 14.0.2.2.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Add an option to display the purchases lines from product
[product_supplier_code_purchase](product_supplier_code_purchase/) | 14.0.1.0.0 |  | This module adds to the purchase order line the supplier code defined in the product.
[product_supplierinfo_qty_multiplier](product_supplierinfo_qty_multiplier/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Product supplierinfo qty multiplier
[purchase_advance_payment](purchase_advance_payment/) | 14.0.1.1.3 |  | Allow to add advance payments on purchase orders
[purchase_allowed_product](purchase_allowed_product/) | 14.0.2.3.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | This module allows to select only products that can be supplied by the vendor
[purchase_analytic_global](purchase_analytic_global/) | 14.0.1.0.0 |  | Purchase - Analytic Account Global
[purchase_auto_validation](purchase_auto_validation/) | 14.0.1.0.0 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | Purchase Auto Validation with rules
[purchase_blanket_order](purchase_blanket_order/) | 14.0.2.0.1 |  | Purchase Blanket Orders
[purchase_cancel_confirm](purchase_cancel_confirm/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Purchase Cancel Confirm
[purchase_cancel_reason](purchase_cancel_reason/) | 14.0.1.0.1 |  | Purchase Cancel Reason
[purchase_cancel_remaining_delivery](purchase_cancel_remaining_delivery/) | 14.0.1.0.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Purchase Cancel Remaining Delivery
[purchase_commercial_partner](purchase_commercial_partner/) | 14.0.1.0.0 |  | Add stored related field 'Commercial Supplier' on POs
[purchase_default_terms_conditions](purchase_default_terms_conditions/) | 14.0.1.0.2 |  | This module allows purchase default terms & conditions
[purchase_delivery_split_date](purchase_delivery_split_date/) | 14.0.1.2.0 |  | Allows Purchase Order you confirm to generate one Incoming Shipment for each expected date indicated in the Purchase Order Lines
[purchase_deposit](purchase_deposit/) | 14.0.1.1.2 |  | Option to create deposit from purchase order
[purchase_discount](purchase_discount/) | 14.0.1.2.1 |  | Purchase order lines with discounts
[purchase_exception](purchase_exception/) | 14.0.1.0.0 |  | Custom exceptions on purchase order
[purchase_fop_shipping](purchase_fop_shipping/) | 14.0.1.1.0 |  | Purchase Free-Of-Payment shipping
[purchase_force_invoiced](purchase_force_invoiced/) | 14.0.1.0.2 |  | Allows to force the billing status of the purchase order to "Invoiced"
[purchase_invoice_create_security_group](purchase_invoice_create_security_group/) | 14.0.1.0.0 |  | Allows to not display invoicing button on a purchase order if not in group
[purchase_invoice_method](purchase_invoice_method/) | 14.0.1.0.0 |  | Allow to force the invoice method of a purchase
[purchase_invoice_plan](purchase_invoice_plan/) | 14.0.1.3.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Add to purchases order, ability to manage future invoice plan
[purchase_invoice_plan_deposit](purchase_invoice_plan_deposit/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Add to purchase invoice plan, the deposit invoice
[purchase_invoice_plan_retention](purchase_invoice_plan_retention/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Add to purchase invoice plan, the retention on each invoice
[purchase_isolated_rfq](purchase_isolated_rfq/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Purchase Isolated RFQ
[purchase_last_price_info](purchase_last_price_info/) | 14.0.2.0.2 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Purchase Product Last Price Info
[purchase_line_procurement_group](purchase_line_procurement_group/) | 14.0.1.0.0 |  | Group purchase order line according to procurement group
[purchase_line_service_qty_received](purchase_line_service_qty_received/) | 14.0.1.0.0 |  | Changes the Received Quantity (qty_received) of a service purchase.order.lineif one other purchase.order.line is received the qty_received of the service lineis changed to its Quantity (product_uom_qty)
[purchase_location_by_line](purchase_location_by_line/) | 14.0.1.1.0 |  | Allows to define a specific destination location on each PO line
[purchase_lot](purchase_lot/) | 14.0.1.0.0 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> | Purchase Lot
[purchase_manual_currency](purchase_manual_currency/) | 14.0.1.0.0 |  | Allows to manual currency of Purchase
[purchase_manual_delivery](purchase_manual_delivery/) | 14.0.1.0.1 |  | Prevents pickings to be auto generated upon Purchase Order confirmation and adds the ability to manually generate them as the supplier confirms the different purchase order lines.
[purchase_mass_mail](purchase_mass_mail/) | 14.0.1.0.0 | <a href='https://github.com/yajo'><img src='https://github.com/yajo.png' width='32' height='32' style='border-radius:50%;' alt='yajo'/></a> <a href='https://github.com/anddago78'><img src='https://github.com/anddago78.png' width='32' height='32' style='border-radius:50%;' alt='anddago78'/></a> | Automatically send massive emails to many purchase orders
[purchase_minimum_amount](purchase_minimum_amount/) | 14.0.1.0.2 |  | Purchase Minimum Amount
[purchase_open_qty](purchase_open_qty/) | 14.0.1.1.2 |  | Allows to identify the purchase orders that have quantities pending to invoice or to receive.
[purchase_order_approval_block](purchase_order_approval_block/) | 14.0.1.0.4 |  | Purchase Order Approval Block
[purchase_order_approved](purchase_order_approved/) | 14.0.1.2.1 |  | Add a new state 'Approved' in purchase orders.
[purchase_order_archive](purchase_order_archive/) | 14.0.1.1.0 |  | Archive Purchase Orders
[purchase_order_general_discount](purchase_order_general_discount/) | 14.0.1.0.0 |  | General discount per purchase order
[purchase_order_line_deep_sort](purchase_order_line_deep_sort/) | 14.0.1.0.0 |  | Purchase Order Line Sort
[purchase_order_line_description_picking](purchase_order_line_description_picking/) | 14.0.1.0.0 |  | Purchase Order Line Name To Picking
[purchase_order_line_image](purchase_order_line_image/) | 14.0.1.0.1 |  | Order Line Product Image In Purchase Order.
[purchase_order_line_invoicing](purchase_order_line_invoicing/) | 14.0.1.0.0 |  | Allows to invoice lines of multiple purchase orders
[purchase_order_line_menu](purchase_order_line_menu/) | 14.0.1.0.0 |  | Adds Purchase Order Lines Menu
[purchase_order_line_packaging_qty](purchase_order_line_packaging_qty/) | 14.0.1.0.1 |  | Define quantities according to product packaging on purchase order lines
[purchase_order_line_price_history](purchase_order_line_price_history/) | 14.0.1.1.0 |  | Purchase order line price history
[purchase_order_line_price_history_discount](purchase_order_line_price_history_discount/) | 14.0.1.0.0 |  | Purchase order line price history discount
[purchase_order_line_sequence](purchase_order_line_sequence/) | 14.0.2.0.1 |  | Adds sequence to PO lines and propagates it toInvoice lines and Stock Moves
[purchase_order_line_stock_available](purchase_order_line_stock_available/) | 14.0.1.0.0 |  | Purchase order line stock available
[purchase_order_partner_manual_rank](purchase_order_partner_manual_rank/) | 14.0.2.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Purchase Order Partner Manual Rank
[purchase_order_payment_term_report](purchase_order_payment_term_report/) | 14.0.1.0.1 |  | Display Purchase Payment Terms in PO Report
[purchase_order_price_recalculation](purchase_order_price_recalculation/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Price recalculation in purchases orders
[purchase_order_product_attachment_mgmt](purchase_order_product_attachment_mgmt/) | 14.0.1.0.1 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Purchase Order Product Attachment Mgmt
[purchase_order_qty_change_no_recompute](purchase_order_qty_change_no_recompute/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Prevent recompute if only quantity has changed in purchase order line
[purchase_order_secondary_unit](purchase_order_secondary_unit/) | 14.0.2.0.1 |  | Purchase product in a secondary unit
[purchase_order_shipping_date](purchase_order_shipping_date/) | 14.0.1.0.1 |  | Add field Shipping Date in PO and Report
[purchase_order_type](purchase_order_type/) | 14.0.1.0.5 |  | Purchase Order Type
[purchase_order_type_dashboard](purchase_order_type_dashboard/) | 14.0.1.0.0 | <a href='https://github.com/dalonsod'><img src='https://github.com/dalonsod.png' width='32' height='32' style='border-radius:50%;' alt='dalonsod'/></a> | Purchase Order Type Dashboard
[purchase_order_uninvoiced_amount](purchase_order_uninvoiced_amount/) | 14.0.1.2.1 |  | Show uninvoiced amount on purchase order tree.
[purchase_order_vendor_product](purchase_order_vendor_product/) | 14.0.1.1.0 |  | Show only products from the selected vendor in PO line
[purchase_order_weight_volume](purchase_order_weight_volume/) | 14.0.1.0.1 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> | Display purchase order weight and volume
[purchase_partner_approval](purchase_partner_approval/) | 14.0.1.0.0 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Control Partners that can be used in Purchase Orders
[purchase_partner_incoterm](purchase_partner_incoterm/) | 14.0.3.0.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Add a an incoterm field for supplier and use it on purchase order
[purchase_picking_state](purchase_picking_state/) | 14.0.1.1.1 |  | Purchase Picking State
[purchase_product_usage](purchase_product_usage/) | 14.0.1.1.1 |  | Purchase Product Usage
[purchase_propagate_qty](purchase_propagate_qty/) | 14.0.1.0.3 |  | Quantity decrease on purchase line are propagated to the corresponding stock.move
[purchase_quick](purchase_quick/) | 14.0.1.1.0 |  | Quick Purchase order
[purchase_reception_notify](purchase_reception_notify/) | 14.0.1.0.0 |  | Purchase Reception Notify
[purchase_reception_status](purchase_reception_status/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Add reception status on purchase orders
[purchase_report_menu_move](purchase_report_menu_move/) | 14.0.1.0.0 | <a href='https://github.com/newtratip'><img src='https://github.com/newtratip.png' width='32' height='32' style='border-radius:50%;' alt='newtratip'/></a> | Purchase Report Menu Move
[purchase_representative](purchase_representative/) | 14.0.1.0.0 |  | Purchase Representatives will be the point of contact for RFQ's and PO's
[purchase_request](purchase_request/) | 14.0.2.2.1 |  | Use this module to have notification of requirements of materials and/or external services and keep track of such requirements.
[purchase_request_cancel_confirm](purchase_request_cancel_confirm/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Purchase Request Cancel Confirm
[purchase_request_department](purchase_request_department/) | 14.0.1.0.0 |  | Purchase Request Department
[purchase_request_exception](purchase_request_exception/) | 14.0.1.0.0 |  | Custom exceptions on purchase request
[purchase_request_substate](purchase_request_substate/) | 14.0.1.0.0 |  | Purchase Request Sub State
[purchase_request_tier_validation](purchase_request_tier_validation/) | 14.0.2.1.0 |  | Extends the functionality of Purchase Requests to support a tier validation process.
[purchase_request_to_requisition](purchase_request_to_requisition/) | 14.0.1.0.1 |  | Purchase Request to Purchase Agreement
[purchase_request_type](purchase_request_type/) | 14.0.1.0.2 |  | Purchase Request Type
[purchase_requisition_auto_rfq](purchase_requisition_auto_rfq/) | 14.0.1.1.1 |  | Automatically create RFQs from a purchase requisition
[purchase_requisition_line_description](purchase_requisition_line_description/) | 14.0.1.0.0 |  | Extends the functionality of Purchase Agreements to show line description.
[purchase_requisition_tier_validation](purchase_requisition_tier_validation/) | 14.0.1.0.0 |  | Extends the functionality of Purchase Agreements to support a tier validation process.
[purchase_rfq_number](purchase_rfq_number/) | 14.0.1.1.2 |  | Different sequence for purchase for quotations
[purchase_security](purchase_security/) | 14.0.1.0.0 | <a href='https://github.com/joao-p-marques'><img src='https://github.com/joao-p-marques.png' width='32' height='32' style='border-radius:50%;' alt='joao-p-marques'/></a> | See only your purchase orders
[purchase_stock_price_unit_sync](purchase_stock_price_unit_sync/) | 14.0.1.0.2 |  | Update cost price in stock moves already done
[purchase_stock_secondary_unit](purchase_stock_secondary_unit/) | 14.0.1.0.0 |  | Get product quantities in a secondary unit
[purchase_stock_tier_validation](purchase_stock_tier_validation/) | 14.0.1.0.0 |  | Exclude RFQs pending to validate when procuring
[purchase_stock_vendor_bill_breakdown](purchase_stock_vendor_bill_breakdown/) | 14.0.1.0.0 | <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Purchase Stock Vendor Bill Product Breakdown
[purchase_substate](purchase_substate/) | 14.0.1.0.0 |  | Purchase Sub State
[purchase_supplierinfo_product_breakdown](purchase_supplierinfo_product_breakdown/) | 14.0.1.0.1 |  | Purchase Supplierinfo Product Breakdown
[purchase_tag](purchase_tag/) | 14.0.1.0.1 |  | Allows to add multiple tags to purchase orders
[purchase_tier_validation](purchase_tier_validation/) | 14.0.2.1.0 |  | Extends the functionality of Purchase Orders to support a tier validation process.
[purchase_triple_discount](purchase_triple_discount/) | 14.0.1.1.0 |  | Manage triple discount on purchase order lines
[purchase_vendor_bill_breakdown](purchase_vendor_bill_breakdown/) | 14.0.1.0.1 | <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Purchase Vendor Bill Breakdown
[purchase_work_acceptance](purchase_work_acceptance/) | 14.0.1.3.1 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Purchase Work Acceptance
[purchase_work_acceptance_evaluation](purchase_work_acceptance_evaluation/) | 14.0.2.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Purchase Work Acceptance Evaluation
[purchase_work_acceptance_invoice_plan](purchase_work_acceptance_invoice_plan/) | 14.0.1.1.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Purchase Work Acceptance Invoice Plan
[purchase_work_acceptance_late_fines](purchase_work_acceptance_late_fines/) | 14.0.1.1.0 | <a href='https://github.com/Saran440'><img src='https://github.com/Saran440.png' width='32' height='32' style='border-radius:50%;' alt='Saran440'/></a> | Purchase Work Acceptance - Late Delivery Fines
[purchase_work_acceptance_tier_validation](purchase_work_acceptance_tier_validation/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Extends the functionality of Work Acceptance to support a tier validation process.
[sale_purchase_force_vendor](sale_purchase_force_vendor/) | 14.0.2.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Sale Purchase Force Vendor
[subcontracted_service](subcontracted_service/) | 14.0.1.0.0 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Subcontracted service
[supplier_calendar](supplier_calendar/) | 14.0.1.0.1 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Supplier Calendar
[vendor_transport_lead_time](vendor_transport_lead_time/) | 14.0.1.0.1 |  | Purchase delay based on transport and supplier delays

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/queue


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# queue
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/queue&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/queue/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/queue/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/queue/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/queue/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/queue/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/queue)
[![Translation Status](https://translation.odoo-community.org/widgets/queue-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/queue-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Advanced async jobs management for Odoo

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_export_async](base_export_async/) | 14.0.1.1.0 |  | Asynchronous export with job queue
[base_import_async](base_import_async/) | 14.0.1.0.2 |  | Import CSV files in the background
[export_async_schedule](export_async_schedule/) | 14.0.1.0.1 | <a href='https://github.com/guewen'><img src='https://github.com/guewen.png' width='32' height='32' style='border-radius:50%;' alt='guewen'/></a> | Generate and send exports by emails on a schedule
[queue_job](queue_job/) | 14.0.3.16.0 | <a href='https://github.com/guewen'><img src='https://github.com/guewen.png' width='32' height='32' style='border-radius:50%;' alt='guewen'/></a> | Job Queue
[queue_job_batch](queue_job_batch/) | 14.0.1.0.2 |  | Job Queue Batch
[queue_job_context](queue_job_context/) | 14.0.1.0.1 | <a href='https://github.com/AshishHirapara'><img src='https://github.com/AshishHirapara.png' width='32' height='32' style='border-radius:50%;' alt='AshishHirapara'/></a> | Queue Job, prepare context before enqueue keys
[queue_job_cron](queue_job_cron/) | 14.0.2.0.0 |  | Scheduled Actions as Queue Jobs
[queue_job_cron_jobrunner](queue_job_cron_jobrunner/) | 14.0.1.0.3 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Run jobs without a dedicated JobRunner
[queue_job_subscribe](queue_job_subscribe/) | 14.0.1.0.1 |  | Control which users are subscribed to queue job notifications
[test_base_import_async](test_base_import_async/) | 14.0.1.0.1 |  | Test suite for base_import_async. Normally you don't need to install this.
[test_queue_job](test_queue_job/) | 14.0.3.5.0 |  | Queue Job Tests
[test_queue_job_batch](test_queue_job_batch/) | 14.0.1.0.0 |  | Test Job Queue Batch

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/report-print-send


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/report-print-send&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/report-print-send/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/report-print-send/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/report-print-send/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/report-print-send/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/report-print-send/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/report-print-send)
[![Translation Status](https://translation.odoo-community.org/widgets/report-print-send-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/report-print-send-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# report-print-send

This project aims to deal with the printing of documents on external devices.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_report_to_label_printer](base_report_to_label_printer/) | 14.0.1.0.0 |  | Report to label printer
[base_report_to_printer](base_report_to_printer/) | 14.0.2.0.2 |  | Report to printer
[base_report_to_printer_mail](base_report_to_printer_mail/) | 14.0.1.0.0 |  | Report to printer - Mail extension
[printer_zpl2](printer_zpl2/) | 14.0.2.1.1 |  | Add a ZPL II label printing feature
[printing_auto_base](printing_auto_base/) | 14.0.1.0.1 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Printing Auto Base
[printing_auto_label_printer](printing_auto_label_printer/) | 14.0.1.0.0 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Printing Auto Label Printer
[remote_report_to_printer](remote_report_to_printer/) | 14.0.1.1.1 |  | Report to printer on remotes
[server_env_printing_server](server_env_printing_server/) | 14.0.1.0.1 |  | Server Environment for Printing Server

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/reporting-engine


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/reporting-engine&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/reporting-engine/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/reporting-engine/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/reporting-engine/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/reporting-engine/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/reporting-engine/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/reporting-engine)
[![Translation Status](https://translation.odoo-community.org/widgets/reporting-engine-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/reporting-engine-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# reporting-engine

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_comment_template](base_comment_template/) | 14.0.4.0.2 |  | Add conditional mako template to any reporton models that inherits comment.template.
[bi_sql_editor](bi_sql_editor/) | 14.0.1.1.0 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | BI Views builder, based on Materialized or Normal SQL Views
[bi_view_editor](bi_view_editor/) | 14.0.1.0.0 |  | Graphical BI views builder for Odoo
[kpi_dashboard](kpi_dashboard/) | 14.0.1.2.1 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Create Dashboards using kpis
[kpi_dashboard_bokeh](kpi_dashboard_bokeh/) | 14.0.1.0.0 |  | Create dashboards using bokeh
[report_async](report_async/) | 14.0.1.1.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Central place to run reports live or async
[report_context](report_context/) | 14.0.1.0.3 |  | Adding context to reports
[report_csv](report_csv/) | 14.0.1.1.0 |  | Base module to create csv report
[report_fillpdf](report_fillpdf/) | 14.0.1.0.1 |  | Base module that fills PDFs
[report_label](report_label/) | 14.0.1.0.4 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Print configurable self-adhesive labels reports
[report_layout_config](report_layout_config/) | 14.0.1.0.1 |  | Add possibility to easily modify the global report layout
[report_py3o](report_py3o/) | 14.0.1.0.4 |  | Reporting engine based on Libreoffice (ODT -> ODT, ODT -> PDF, ODT -> DOC, ODT -> DOCX, ODS -> ODS, etc.)
[report_py3o_fusion_server](report_py3o_fusion_server/) | 14.0.1.0.1 |  | Let the fusion server handle format conversion.
[report_qr](report_qr/) | 14.0.1.0.1 |  | Web QR Manager
[report_qweb_element_page_visibility](report_qweb_element_page_visibility/) | 14.0.1.1.2 |  | Report Qweb Element Page Visibility
[report_qweb_encrypt](report_qweb_encrypt/) | 14.0.1.1.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Allow to encrypt qweb pdfs
[report_qweb_parameter](report_qweb_parameter/) | 14.0.1.0.0 |  | Add new parameters for qweb templates in order to reduce field length and check minimal length
[report_qweb_pdf_watermark](report_qweb_pdf_watermark/) | 14.0.1.0.2 |  | Add watermarks to your QWEB PDF reports
[report_qweb_signer](report_qweb_signer/) | 14.0.2.0.3 |  | Sign Qweb PDFs usign a PKCS#12 certificate
[report_wkhtmltopdf_param](report_wkhtmltopdf_param/) | 14.0.1.0.0 |  | Add new parameters for a paper format to be used by wkhtmltopdf command as arguments.
[report_xlsx](report_xlsx/) | 14.0.1.0.11 |  | Base module to create xlsx report
[report_xlsx_helper](report_xlsx_helper/) | 14.0.1.0.2 |  | Report xlsx helpers
[report_xlsx_helper_demo](report_xlsx_helper_demo/) | 14.0.1.0.0 |  | Report xlsx helpers - demo
[report_xml](report_xml/) | 14.0.1.0.3 |  | Allow to generate XML reports

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/rest-framework


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/rest-framework&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/rest-framework/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/rest-framework/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/rest-framework/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/rest-framework/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/rest-framework/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/rest-framework)
[![Translation Status](https://translation.odoo-community.org/widgets/rest-framework-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/rest-framework-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# REST frameworks

This repo holds addons developed to ease the development of REST services into Odoo.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_rest](base_rest/) | 14.0.4.8.6 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Develop your own high level REST APIs for Odoo thanks to this addon.
[base_rest_auth_api_key](base_rest_auth_api_key/) | 14.0.1.0.2 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Base Rest: Add support for the auth_api_key security policy into the openapi documentation
[base_rest_auth_jwt](base_rest_auth_jwt/) | 14.0.1.1.0 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Base Rest: Add support for the auth_jwt security policy into the openapi documentation
[base_rest_auth_user_service](base_rest_auth_user_service/) | 14.0.1.1.0 |  | Login/logout from session using a REST call
[base_rest_datamodel](base_rest_datamodel/) | 14.0.4.3.0 |  | Datamodel binding for base_rest
[base_rest_demo](base_rest_demo/) | 14.0.4.2.5 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Demo addon for Base REST
[base_rest_pydantic](base_rest_pydantic/) | 14.0.4.3.4 |  | Pydantic binding for base_rest
[datamodel](datamodel/) | 14.0.3.0.5 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | This addon allows you to define simple data models supporting serialization/deserialization
[extendable](extendable/) | 14.0.1.0.1 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Extendable classes registry loader for Odoo
[extendable_fastapi](extendable_fastapi/) | 14.0.1.0.1 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Allows the use of extendable into fastapi apps
[fastapi](fastapi/) | 14.0.1.0.0 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Odoo FastAPI endpoint
[graphql_base](graphql_base/) | 14.0.1.0.0 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Base GraphQL/GraphiQL controller
[graphql_demo](graphql_demo/) | 14.0.1.0.0 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | GraphQL Demo
[model_serializer](model_serializer/) | 14.0.1.0.1 | <a href='https://github.com/fdegrave'><img src='https://github.com/fdegrave.png' width='32' height='32' style='border-radius:50%;' alt='fdegrave'/></a> | Automatically translate Odoo models into Datamodels for (de)serialization
[pydantic](pydantic/) | 14.0.1.1.2 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Utility addon to ease mapping between Pydantic and Odoo models
[rest_log](rest_log/) | 14.0.1.4.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Track REST API calls into DB

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/rma


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/rma&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/rma/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/rma/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/rma/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/rma/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/rma/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/rma)
[![Translation Status](https://translation.odoo-community.org/widgets/rma-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/rma-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# rma

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[product_warranty](product_warranty/) | 14.0.1.0.1 | <a href='https://github.com/osi-scampbell'><img src='https://github.com/osi-scampbell.png' width='32' height='32' style='border-radius:50%;' alt='osi-scampbell'/></a> <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Product Warranty
[rma](rma/) | 14.0.3.3.0 | <a href='https://github.com/ernestotejeda'><img src='https://github.com/ernestotejeda.png' width='32' height='32' style='border-radius:50%;' alt='ernestotejeda'/></a> | Return Merchandise Authorization (RMA)
[rma_delivery](rma_delivery/) | 14.0.1.0.0 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> | Allow to choose a default delivery carrier for returns
[rma_sale](rma_sale/) | 14.0.2.3.2 | <a href='https://github.com/ernestotejeda'><img src='https://github.com/ernestotejeda.png' width='32' height='32' style='border-radius:50%;' alt='ernestotejeda'/></a> | Sale Order - Return Merchandise Authorization (RMA)
[rma_sale_mrp](rma_sale_mrp/) | 14.0.1.1.0 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> | Allow doing RMAs from MRP kits
[website_rma](website_rma/) | 14.0.1.0.1 | <a href='https://github.com/ernestotejeda'><img src='https://github.com/ernestotejeda.png' width='32' height='32' style='border-radius:50%;' alt='ernestotejeda'/></a> | Return Merchandise Authorization (RMA)

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/sale-prebook


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/sale-prebook&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/sale-prebook/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/sale-prebook/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/sale-prebook/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/sale-prebook/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/sale-prebook/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/sale-prebook)
[![Translation Status](https://translation.odoo-community.org/widgets/sale-prebook-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/sale-prebook-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# sale-prebook

sale-prebook

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[sale_exception_stock_prebook](sale_exception_stock_prebook/) | 14.0.1.1.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Glue Addon to no release reservation if sale order has exceptions
[sale_stock_prebook](sale_stock_prebook/) | 14.0.1.1.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Add process to prebook a sale order's stock before confirming it
[sale_stock_prebook_stock_available_to_promise_release](sale_stock_prebook_stock_available_to_promise_release/) | 14.0.1.1.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Extends the previous available qty to promised with moves of a reservation

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/sale-promotion


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/sale-promotion&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/sale-promotion/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/sale-promotion/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/sale-promotion/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/sale-promotion/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/sale-promotion/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/sale-promotion)
[![Translation Status](https://translation.odoo-community.org/widgets/sale-promotion-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/sale-promotion-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Sales promotion management

Odoo addons for handling promotions on the sales funnel.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[coupon_copy_product](coupon_copy_product/) | 14.0.1.0.0 | <a href='https://github.com/SirPyTech'><img src='https://github.com/SirPyTech.png' width='32' height='32' style='border-radius:50%;' alt='SirPyTech'/></a> | Duplicated Coupon Rewards share the same Product
[coupon_limit](coupon_limit/) | 14.0.1.0.0 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> | Restrict number of promotions per customer or salesman
[sale_coupon_auto_refresh](sale_coupon_auto_refresh/) | 14.0.2.0.1 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> <a href='https://github.com/SilvioC2C'><img src='https://github.com/SilvioC2C.png' width='32' height='32' style='border-radius:50%;' alt='SilvioC2C'/></a> | Allows to auto-apply the coupons with no user intervention
[sale_coupon_criteria_multi_product](sale_coupon_criteria_multi_product/) | 14.0.1.0.0 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> | Allows to set as promotion criteria multi-product conditions
[sale_coupon_criteria_order_based](sale_coupon_criteria_order_based/) | 14.0.1.0.0 |  | Allows to set a sales order related domain for coupon
[sale_coupon_delivery_auto_refresh](sale_coupon_delivery_auto_refresh/) | 14.0.1.0.1 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Allows to auto-apply the coupons after adding delivery line
[sale_coupon_domain_product_discount](sale_coupon_domain_product_discount/) | 14.0.1.1.0 |  | Apply discount only to the domain matching products
[sale_coupon_domain_product_discount_in_field](sale_coupon_domain_product_discount_in_field/) | 14.0.1.0.1 | <a href='https://github.com/isserver1'><img src='https://github.com/isserver1.png' width='32' height='32' style='border-radius:50%;' alt='isserver1'/></a> <a href='https://github.com/GabbasovDinar'><img src='https://github.com/GabbasovDinar.png' width='32' height='32' style='border-radius:50%;' alt='GabbasovDinar'/></a> | Apply discount only to the domain matching products to discount field
[sale_coupon_domain_product_reward_fixed_price](sale_coupon_domain_product_reward_fixed_price/) | 14.0.1.0.0 | <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> <a href='https://github.com/dessanhemrayev'><img src='https://github.com/dessanhemrayev.png' width='32' height='32' style='border-radius:50%;' alt='dessanhemrayev'/></a> | Sale Coupon Domain Product Reward Fixed Price
[sale_coupon_free_shipping_default_product](sale_coupon_free_shipping_default_product/) | 14.0.1.0.0 |  | avoids creating multiple free shipping products
[sale_coupon_limit](sale_coupon_limit/) | 14.0.1.0.0 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> | Restrict number of promotions per customer or salesman
[sale_coupon_multi_gift](sale_coupon_multi_gift/) | 14.0.1.0.0 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> | Allows to configure multiple gift rewards per promotion
[sale_coupon_order_line_link](sale_coupon_order_line_link/) | 14.0.1.0.2 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> | Adds a link between coupons and their generated order lines for easing tracking
[sale_coupon_partner](sale_coupon_partner/) | 14.0.1.0.0 |  | Sale Coupon Partner
[sale_coupon_product_exclude](sale_coupon_product_exclude/) | 14.0.1.0.0 |  | Apply a discount to the order, excluding products matching the domain
[sale_coupon_reward_add_product](sale_coupon_reward_add_product/) | 14.0.1.0.0 | <a href='https://github.com/jcoux'><img src='https://github.com/jcoux.png' width='32' height='32' style='border-radius:50%;' alt='jcoux'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Sale Coupon Automatic free product as normal
[sale_coupon_reward_fixed_price](sale_coupon_reward_fixed_price/) | 14.0.1.1.0 |  | Apply fixed price for domain matching products
[sale_coupon_reward_fixed_price_order_line_link](sale_coupon_reward_fixed_price_order_line_link/) | 14.0.1.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Bridge module to track promotions on SOL with the discount in field
[sale_promotion_discount_in_field](sale_promotion_discount_in_field/) | 14.0.1.1.1 | <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> <a href='https://github.com/Volodiay622'><img src='https://github.com/Volodiay622.png' width='32' height='32' style='border-radius:50%;' alt='Volodiay622'/></a> | Put promotion discount into discount field
[sale_promotion_discount_in_field_order_line_link](sale_promotion_discount_in_field_order_line_link/) | 14.0.1.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Bridge module to track promotions on SOL with the discount in field

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/sale-reporting


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# sale-reporting
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/sale-reporting&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/sale-reporting/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/sale-reporting/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/sale-reporting/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/sale-reporting/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/sale-reporting/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/sale-reporting)
[![Translation Status](https://translation.odoo-community.org/widgets/sale-reporting-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/sale-reporting-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[sale_backorder](sale_backorder/) | 14.0.1.0.0 | <a href='https://github.com/smangukiya'><img src='https://github.com/smangukiya.png' width='32' height='32' style='border-radius:50%;' alt='smangukiya'/></a> | Report of Un-Invoice Goods Delivered and Backorders
[sale_comment_template](sale_comment_template/) | 14.0.2.1.2 |  | Comments texts templates on Sale documents
[sale_layout_category_hide_detail](sale_layout_category_hide_detail/) | 14.0.1.0.4 |  | Hide details for sections in sale orders and invoices for reports and customer portal
[sale_order_invoice_date](sale_order_invoice_date/) | 14.0.1.0.1 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Display the invoice date on Sales Order analysis reports
[sale_order_line_position](sale_order_line_position/) | 14.0.1.2.0 |  | Adds position number on sale order line.
[sale_order_report_product_image](sale_order_report_product_image/) | 14.0.1.0.0 |  | Show product images on Sale documents
[sale_order_weight](sale_order_weight/) | 14.0.1.0.0 |  | Add products weight in report for sale order
[sale_outgoing_product](sale_outgoing_product/) | 14.0.1.0.0 |  | Module that generates a view for outgoing product
[sale_report_commitment_date](sale_report_commitment_date/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Display the commitment date on Sales Order analysis reports
[sale_report_crossed_out_original_price](sale_report_crossed_out_original_price/) | 14.0.1.1.0 |  | Sale report crossed out original price when a discount exists
[sale_report_delivered](sale_report_delivered/) | 14.0.1.0.0 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Sale Report Delivered
[sale_report_delivered_brand](sale_report_delivered_brand/) | 14.0.1.0.0 | <a href='https://github.com/CarlosRoca13'><img src='https://github.com/CarlosRoca13.png' width='32' height='32' style='border-radius:50%;' alt='CarlosRoca13'/></a> | Sale Report Delivered Brand
[sale_report_delivered_subtotal](sale_report_delivered_subtotal/) | 14.0.1.0.0 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Sale Report Delivered subtotal
[sale_report_delivery_date](sale_report_delivery_date/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Display the delivery date on Sales Order analysis reports

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/sale-workflow


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Odoo Sales, Workflow and Organization
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/sale-workflow&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/sale-workflow/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/sale-workflow/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/sale-workflow/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/sale-workflow/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/sale-workflow/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/sale-workflow)
[![Translation Status](https://translation.odoo-community.org/widgets/sale-workflow-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/sale-workflow-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

This project aim to deal with modules related to manage sale and their related workflow.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[partner_prospect](partner_prospect/) | 14.0.1.0.0 |  | Partner Prospect
[portal_sale_personal_data_only](portal_sale_personal_data_only/) | 14.0.1.0.0 |  | Portal Sale Personal Data Only
[pricelist_cache](pricelist_cache/) | 14.0.1.6.0 |  | Provide a new model to cache price lists and update it, to make it easier to retrieve them.
[pricelist_cache_rest](pricelist_cache_rest/) | 14.0.1.0.0 |  | Provides an endpoint to get product prices for a given customer
[product_form_sale_link](product_form_sale_link/) | 14.0.1.1.1 |  | Adds a button on product forms to access Sale Lines
[product_supplierinfo_for_customer_elaboration](product_supplierinfo_for_customer_elaboration/) | 14.0.1.0.0 |  | Allows to define default elaborations and elaboration notes on product customerinfos
[product_supplierinfo_for_customer_sale](product_supplierinfo_for_customer_sale/) | 14.0.1.3.0 |  | Loads in every sale order line the customer code defined in the product
[product_supplierinfo_for_customer_sale_blanket_order](product_supplierinfo_for_customer_sale_blanket_order/) | 14.0.1.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Product Supplierinfo for Customer Sale Blanket Order
[product_supplierinfo_for_customer_sale_quick](product_supplierinfo_for_customer_sale_quick/) | 14.0.1.0.0 | <a href='https://github.com/toita86'><img src='https://github.com/toita86.png' width='32' height='32' style='border-radius:50%;' alt='toita86'/></a> | Adapts the new fields added by Product Supplierinfo for Customer Salewith the Sale Quick module.
[sale_advance_payment](sale_advance_payment/) | 14.0.1.1.4 |  | Allow to add advance payments on sales and then use them on invoices
[sale_amount_payment_link](sale_amount_payment_link/) | 14.0.1.0.1 |  | Reduce Amount to be paid while Payment Link is generated on Sale Order, depending on done Transactions.
[sale_automatic_workflow](sale_automatic_workflow/) | 14.0.1.5.0 |  | Sale Automatic Workflow
[sale_automatic_workflow_delivery_state](sale_automatic_workflow_delivery_state/) | 14.0.1.0.0 |  | Glue module for sale_automatic_workflow and sale_delivery_state
[sale_automatic_workflow_ignore_exception](sale_automatic_workflow_ignore_exception/) | 14.0.1.0.2 |  | Sale automatic workflow ignore exception
[sale_automatic_workflow_invoice_default_value](sale_automatic_workflow_invoice_default_value/) | 14.0.1.0.0 |  | Sale automatic workflow invoice default values
[sale_automatic_workflow_job](sale_automatic_workflow_job/) | 14.0.1.0.3 |  | Execute sale automatic workflows in queue jobs
[sale_automatic_workflow_payment_mode](sale_automatic_workflow_payment_mode/) | 14.0.1.1.1 |  | Sale Automatic Workflow - Payment Mode
[sale_automatic_workflow_periodicity](sale_automatic_workflow_periodicity/) | 14.0.1.1.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Adds a period for the execution of a workflow.
[sale_automatic_workflow_stock_location_route](sale_automatic_workflow_stock_location_route/) | 14.0.1.0.0 | <a href='https://github.com/nayatec'><img src='https://github.com/nayatec.png' width='32' height='32' style='border-radius:50%;' alt='nayatec'/></a> | Allows to set a specific route on sale order lines at confirmation time.
[sale_blanket_order](sale_blanket_order/) | 14.0.2.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Blanket Orders
[sale_blanket_order_revision](sale_blanket_order_revision/) | 14.0.1.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Revision feture for Blanket Orders
[sale_by_packaging](sale_by_packaging/) | 14.0.2.1.1 |  | Manage sale of packaging
[sale_cancel_confirm](sale_cancel_confirm/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Sales Cancel Confirm
[sale_cancel_reason](sale_cancel_reason/) | 14.0.1.1.1 |  | Sale Cancel Reason
[sale_commercial_partner](sale_commercial_partner/) | 14.0.1.0.1 |  | Add stored related field 'Commercial Entity' on sale orders
[sale_commitment_date_mandatory](sale_commitment_date_mandatory/) | 14.0.1.1.0 |  | Set commitment data mandatory and don't allowto add lines unless this field is filled
[sale_company_currency](sale_company_currency/) | 14.0.1.0.1 |  | Company Currency in Sale Orders
[sale_contact_type](sale_contact_type/) | 14.0.1.0.0 |  | Define ordering contact type
[sale_coupon_order_discount_fast_change_ui](sale_coupon_order_discount_fast_change_ui/) | 14.0.1.0.1 |  | This module adds an option related to the reward lines to the Sale Order Discount Fast Change UI module
[sale_default_uom](sale_default_uom/) | 14.0.1.1.1 | <a href='https://github.com/ashishhirapara'><img src='https://github.com/ashishhirapara.png' width='32' height='32' style='border-radius:50%;' alt='ashishhirapara'/></a> | Set default Unit of Measure value of a product in sales order lines.
[sale_delivery_date](sale_delivery_date/) | 14.0.1.1.0 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Postpones delivery dates based on customer preferences, and/or warehouse configuration.
[sale_delivery_split_date](sale_delivery_split_date/) | 14.0.1.0.1 |  | Sale Deliveries split by date
[sale_delivery_state](sale_delivery_state/) | 14.0.2.1.1 |  | Show the delivery state on the sale order
[sale_discount_display_amount](sale_discount_display_amount/) | 14.0.2.1.0 |  | This addon intends to display the amount of the discount computed on sale_order_line and sale_order level
[sale_elaboration](sale_elaboration/) | 14.0.1.0.1 |  | Set an elaboration for any sale line
[sale_exception](sale_exception/) | 14.0.1.2.0 |  | Custom exceptions on sale order
[sale_exception_product_sale_manufactured_for](sale_exception_product_sale_manufactured_for/) | 14.0.1.1.0 |  | The partner set in the sales order can order only if he/she has a commercial entity that is listed as one of the partners for which the products can be manufactured for.
[sale_fixed_discount](sale_fixed_discount/) | 14.0.1.0.2 |  | Allows to apply fixed amount discounts in sales orders.
[sale_force_invoiced](sale_force_invoiced/) | 14.0.1.1.2 |  | Allows to force the invoice status of the sales order to Invoiced
[sale_global_discount](sale_global_discount/) | 14.0.1.1.1 |  | Sale Global Discount
[sale_invoice_auto_deliver](sale_invoice_auto_deliver/) | 14.0.1.0.1 |  | Sale Invoice Automatic Deliver
[sale_invoice_blocking](sale_invoice_blocking/) | 14.0.1.0.1 |  | Allow you to block the creation of invoices from a sale order.
[sale_invoice_delivery_state](sale_invoice_delivery_state/) | 14.0.1.0.1 |  | Sale Invoice Delivery State
[sale_invoice_no_mail](sale_invoice_no_mail/) | 14.0.1.0.1 |  | Sale Invoice No Mail
[sale_invoice_plan](sale_invoice_plan/) | 14.0.1.0.5 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Add to sales order, ability to manage future invoice plan
[sale_invoice_policy](sale_invoice_policy/) | 14.0.1.0.0 |  | Sales Management: let the user choose the invoice policy on the order
[sale_isolated_quotation](sale_isolated_quotation/) | 14.0.2.1.0 | <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Sale Isolated Quotation
[sale_last_price_info](sale_last_price_info/) | 14.0.1.0.1 |  | Product Last Price Info - Sale
[sale_line_service_qty_delivered](sale_line_service_qty_delivered/) | 14.0.1.0.1 |  | Changes the Delivered Quantity (qty_delivered) of a service sale.order.lineif one other sale.order.line is delivered the qty_delivered of the service lineis changed to its Quantity (product_uom_qty)
[sale_mail_autosubscribe](sale_mail_autosubscribe/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Automatically subscribe partners to their company's sale orders
[sale_manual_delivery](sale_manual_delivery/) | 14.0.1.0.1 |  | Create manually your deliveries
[sale_mrp_bom](sale_mrp_bom/) | 14.0.1.0.1 |  | Allows define a BOM in the sales lines.
[sale_multi_payment_confirm](sale_multi_payment_confirm/) | 14.0.1.0.1 |  | Allows confirming sale orders when more than 1 payment transaction is associated to them
[sale_order_amount_to_invoice](sale_order_amount_to_invoice/) | 14.0.1.0.0 |  | Show total amount to invoice in quotations/sales orders
[sale_order_archive](sale_order_archive/) | 14.0.1.0.0 |  | Archive Sale Orders
[sale_order_carrier_auto_assign](sale_order_carrier_auto_assign/) | 14.0.1.0.1 |  | Auto assign delivery carrier on sale order confirmation
[sale_order_change_analytic_account](sale_order_change_analytic_account/) | 14.0.1.0.0 |  | This addon allow user to update analytic account on sale orders and related journal entries.
[sale_order_digitized_signature](sale_order_digitized_signature/) | 14.0.1.0.0 | <a href='https://github.com/mgosai'><img src='https://github.com/mgosai.png' width='32' height='32' style='border-radius:50%;' alt='mgosai'/></a> | Capture customer signature on the sales order
[sale_order_disable_user_autosubscribe](sale_order_disable_user_autosubscribe/) | 14.0.1.0.0 |  | Remove the salesperson from autosubscribed sale followers
[sale_order_discount_fast_change_ui](sale_order_discount_fast_change_ui/) | 14.0.1.0.1 |  | This module disables the slow odoo discount change wizard interface and replaces it with a non transactional faster one
[sale_order_general_discount](sale_order_general_discount/) | 14.0.3.0.1 |  | General discount per sale order
[sale_order_general_discount_payment_term](sale_order_general_discount_payment_term/) | 14.0.2.0.0 | <a href='https://github.com/odooNextev'><img src='https://github.com/odooNextev.png' width='32' height='32' style='border-radius:50%;' alt='odooNextev'/></a> | General discount per sale order set on payment term
[sale_order_general_discount_triple](sale_order_general_discount_triple/) | 14.0.2.0.1 | <a href='https://github.com/ashishhirapara'><img src='https://github.com/ashishhirapara.png' width='32' height='32' style='border-radius:50%;' alt='ashishhirapara'/></a> | General discount per sale order with triple
[sale_order_invoice_amount](sale_order_invoice_amount/) | 14.0.1.0.1 |  | Display the invoiced and uninvoiced total in the sale order
[sale_order_invoicing_finished_task](sale_order_invoicing_finished_task/) | 14.0.1.1.1 |  | Control invoice order lines if their related task has been set to invoiceable
[sale_order_line_cancel](sale_order_line_cancel/) | 14.0.1.0.0 |  | Sale cancel remaining
[sale_order_line_chained_move](sale_order_line_chained_move/) | 14.0.1.1.1 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | This module adds a field on sale order line to get all related move lines
[sale_order_line_date](sale_order_line_date/) | 14.0.1.2.1 |  | Adds a commitment date to each sale order line.
[sale_order_line_delivery_state](sale_order_line_delivery_state/) | 14.0.1.1.0 |  | Show the delivery state on the sale order line
[sale_order_line_description](sale_order_line_description/) | 14.0.1.0.0 |  | Sale order line description
[sale_order_line_description_single_attribute](sale_order_line_description_single_attribute/) | 14.0.1.0.0 |  | Shows single value attributes name in the sale order line description
[sale_order_line_discount_validation](sale_order_line_discount_validation/) | 14.0.2.0.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Review discounts before sales order are printed, sent or confirmed
[sale_order_line_display_stock_per_warehouse](sale_order_line_display_stock_per_warehouse/) | 14.0.1.0.0 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | Sale Order Line Display Stock Per Warehouse
[sale_order_line_initial_quantity](sale_order_line_initial_quantity/) | 14.0.1.0.1 |  | Allows to display the initial quantity when the quantity has been modified on the command line.
[sale_order_line_input](sale_order_line_input/) | 14.0.1.0.1 |  | Search, create or modify directly sale order lines
[sale_order_line_menu](sale_order_line_menu/) | 14.0.1.0.0 |  | Adds a Sale Order Lines Menu
[sale_order_line_note](sale_order_line_note/) | 14.0.1.0.1 |  | Note on sale order line
[sale_order_line_packaging_qty](sale_order_line_packaging_qty/) | 14.0.1.1.1 |  | Define quantities according to product packaging on sale order lines
[sale_order_line_price_history](sale_order_line_price_history/) | 14.0.1.0.1 |  | Sale order line price history
[sale_order_line_sequence](sale_order_line_sequence/) | 14.0.2.0.0 |  | Propagates SO line sequence to invoices and stock picking.
[sale_order_lot_generator](sale_order_lot_generator/) | 14.0.1.0.2 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> <a href='https://github.com/mourad-ehm'><img src='https://github.com/mourad-ehm.png' width='32' height='32' style='border-radius:50%;' alt='mourad-ehm'/></a> <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Sale Order Lot Generator
[sale_order_lot_selection](sale_order_lot_selection/) | 14.0.1.2.1 | <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Sale Order Lot Selection
[sale_order_lot_selection_by_quant](sale_order_lot_selection_by_quant/) | 14.0.1.0.1 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> | Sale Order Lot Selection By Quant
[sale_order_mass_action](sale_order_mass_action/) | 14.0.1.0.0 |  | Allows to easy mass operations on sale orders.
[sale_order_note_template](sale_order_note_template/) | 14.0.1.0.1 |  | Add sale orders terms and conditions template that can be used to quickly fullfill sale order terms and conditions
[sale_order_partner_restrict](sale_order_partner_restrict/) | 14.0.1.1.0 | <a href='https://github.com/OriolVForgeFlow'><img src='https://github.com/OriolVForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='OriolVForgeFlow'/></a> | Apply restrictions when selecting from the list of customers on SO.
[sale_order_price_recalculation](sale_order_price_recalculation/) | 14.0.1.0.0 |  | Recalculate prices / Reset descriptions on sale order lines
[sale_order_priority](sale_order_priority/) | 14.0.1.0.0 |  | Define priority on sale orders
[sale_order_product_assortment](sale_order_product_assortment/) | 14.0.2.0.0 | <a href='https://github.com/CarlosRoca13'><img src='https://github.com/CarlosRoca13.png' width='32' height='32' style='border-radius:50%;' alt='CarlosRoca13'/></a> | Module that allows to use the assortments on sale orders
[sale_order_product_assortment_quick](sale_order_product_assortment_quick/) | 14.0.1.0.0 | <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> | Bridge module between sale_order_product_assortment and sale_quick
[sale_order_qty_change_no_recompute](sale_order_qty_change_no_recompute/) | 14.0.1.0.2 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Prevent recompute if only quantity has changed in sale order line
[sale_order_qty_to_invoice_cancelled](sale_order_qty_to_invoice_cancelled/) | 14.0.1.0.1 |  | This module sets the sale order quantity to invoice to the quantity invoiced when the sale order is cancelled on lines with order as invoice_policy.
[sale_order_report_without_price](sale_order_report_without_price/) | 14.0.1.0.1 |  | Allow you to generate quotation and order reports without price.
[sale_order_revision](sale_order_revision/) | 14.0.1.1.1 |  | Keep track of revised quotations
[sale_order_secondary_unit](sale_order_secondary_unit/) | 14.0.1.0.1 |  | Sale product in a secondary unit
[sale_order_split_strategy](sale_order_split_strategy/) | 14.0.1.0.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Define strategies to split sales orders
[sale_order_tag](sale_order_tag/) | 14.0.1.0.2 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Adds Tags to Sales Orders.
[sale_order_type](sale_order_type/) | 14.0.3.2.0 |  | Sale Order Type
[sale_order_warn_message](sale_order_warn_message/) | 14.0.1.1.0 |  | Add a popup warning on sale to ensure warning is populated
[sale_partner_approval](sale_partner_approval/) | 14.0.2.0.0 | <a href='https://github.com/dreispt'><img src='https://github.com/dreispt.png' width='32' height='32' style='border-radius:50%;' alt='dreispt'/></a> | Control Partners that can be used in Sales Orders
[sale_partner_incoterm](sale_partner_incoterm/) | 14.0.1.2.0 |  | Set the customer preferred incoterm on each sales order
[sale_partner_shipping_invoice_domain](sale_partner_shipping_invoice_domain/) | 14.0.1.0.2 |  | Adds a sensible domain to the shipping and invoicing addresses on sale form view
[sale_partner_version](sale_partner_version/) | 14.0.2.0.0 |  | Sale Partner Version
[sale_pricelist_discount_decimal_precision](sale_pricelist_discount_decimal_precision/) | 14.0.1.0.1 |  | Use Discount decimal precision for pricelist items
[sale_pricelist_from_commitment_date](sale_pricelist_from_commitment_date/) | 14.0.1.0.2 |  | Use sale order commitment date to compute line price from pricelist
[sale_pricelist_item_advanced](sale_pricelist_item_advanced/) | 14.0.1.0.0 |  | Pricelist items menu
[sale_probability_amount](sale_probability_amount/) | 14.0.1.0.1 |  | add a win probability on quotation
[sale_procurement_amendment](sale_procurement_amendment/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allow to reflect confirmed sale lines quantity amendments to procurements
[sale_procurement_group_by_commitment_date](sale_procurement_group_by_commitment_date/) | 14.0.1.0.0 |  | Groups pickings based on commitment date of order line
[sale_procurement_group_by_line](sale_procurement_group_by_line/) | 14.0.1.0.3 |  | Base module for multiple procurement group by Sale order
[sale_product_brand_exception](sale_product_brand_exception/) | 14.0.1.0.0 |  | Define rules for sale order and brands
[sale_product_category_menu](sale_product_category_menu/) | 14.0.1.0.1 |  | Shows 'Product Categories' menu item in Sales
[sale_product_multi_add](sale_product_multi_add/) | 14.0.1.1.0 |  | Sale Product Multi Add
[sale_product_rating_verified](sale_product_rating_verified/) | 14.0.1.0.2 |  | Verify if a user has previously bought a product
[sale_product_seasonality](sale_product_seasonality/) | 14.0.1.2.0 |  | Integrates rules for products' seasonal availability with sales
[sale_product_set](sale_product_set/) | 14.0.1.6.0 |  | Sale product set
[sale_product_set_packaging_qty](sale_product_set_packaging_qty/) | 14.0.1.1.0 |  | Manage packaging and quantities on product set lines
[sale_product_set_sale_by_packaging](sale_product_set_sale_by_packaging/) | 14.0.1.0.2 |  | Glue module between `sale_by_packaging` and `sale_product_set_packaging_qty`.
[sale_production_state](sale_production_state/) | 14.0.1.0.1 |  | Show the production state on the sale order
[sale_promotion_rule](sale_promotion_rule/) | 14.0.1.0.1 |  | Module to manage promotion rule on sale order
[sale_promotion_rule_assortment](sale_promotion_rule_assortment/) | 14.0.1.0.0 |  | This addon allows to reduce the appliance of a promotion rule to a set of products
[sale_promotion_rule_delivery](sale_promotion_rule_delivery/) | 14.0.1.0.0 |  | Manage promotion rule with delivery
[sale_promotion_rule_display_discount_amount](sale_promotion_rule_display_discount_amount/) | 14.0.1.0.1 |  | This addon allows you to display the amount of the discount applied by the sale promotion rules on the sale order
[sale_purchase_requisition](sale_purchase_requisition/) | 14.0.1.0.1 | <a href='https://github.com/shide'><img src='https://github.com/shide.png' width='32' height='32' style='border-radius:50%;' alt='shide'/></a> <a href='https://github.com/anddago78'><img src='https://github.com/anddago78.png' width='32' height='32' style='border-radius:50%;' alt='anddago78'/></a> <a href='https://github.com/yajo'><img src='https://github.com/yajo.png' width='32' height='32' style='border-radius:50%;' alt='yajo'/></a> | Connect your quotations with a purchase agreement
[sale_quick](sale_quick/) | 14.0.1.0.4 |  | Quick Sale order
[sale_quick_blanket_order](sale_quick_blanket_order/) | 14.0.1.0.1 | <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> | Quick Sale Blanket Orders
[sale_quick_seasonality](sale_quick_seasonality/) | 14.0.1.0.0 |  | Quick Sale order seasonality
[sale_quotation_number](sale_quotation_number/) | 14.0.2.0.2 |  | Different sequence for sale quotations
[sale_quotation_template_product_multi_add](sale_quotation_template_product_multi_add/) | 14.0.1.0.1 |  | Feature to add multiple products to quotation template
[sale_rental](sale_rental/) | 14.0.1.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Manage Rental of Products
[sale_require_po_doc](sale_require_po_doc/) | 14.0.1.0.1 |  | Sale Orders Require PO or Sales Documentation
[sale_restricted_qty](sale_restricted_qty/) | 14.0.1.1.4 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Sale order min quantity
[sale_shipping_info_helper](sale_shipping_info_helper/) | 14.0.1.0.0 |  | Add shipping amounts on sale order
[sale_start_end_dates](sale_start_end_dates/) | 14.0.1.0.1 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Adds start date and end date on sale order lines
[sale_stock_delivery_address](sale_stock_delivery_address/) | 14.0.1.0.3 |  | Sale Stock Delivery Address
[sale_stock_line_customer_ref](sale_stock_line_customer_ref/) | 14.0.1.0.0 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Allow you to add a customer reference on order lines propagaged to move operations.
[sale_stock_line_sequence](sale_stock_line_sequence/) | 14.0.1.0.0 |  | Glue Module for Sale Order Line Sequence and Stock Picking Line Sequence
[sale_stock_picking_blocking](sale_stock_picking_blocking/) | 14.0.1.1.2 |  | Allow you to block the creation of deliveries from a sale order.
[sale_stock_picking_note](sale_stock_picking_note/) | 14.0.1.0.0 |  | Add picking note in sale and purchase order
[sale_stock_reconcile_valuation_kit](sale_stock_reconcile_valuation_kit/) | 14.0.1.0.0 |  | Sale Stock Reconcile Valuation Kit
[sale_stock_return_request](sale_stock_return_request/) | 14.0.1.1.1 | <a href='https://github.com/chienandalu'><img src='https://github.com/chienandalu.png' width='32' height='32' style='border-radius:50%;' alt='chienandalu'/></a> | Sale Stock Return Request
[sale_stock_secondary_unit](sale_stock_secondary_unit/) | 14.0.1.0.0 |  | Get product quantities in a secondary unit
[sale_stock_service_level](sale_stock_service_level/) | 14.0.0.1.0 |  | Sale stock service level
[sale_substate](sale_substate/) | 14.0.1.0.0 |  | Sale Sub State
[sale_tier_validation](sale_tier_validation/) | 14.0.1.1.0 |  | Extends the functionality of Sale Orders to support a tier validation process.
[sale_transaction_form_link](sale_transaction_form_link/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to display a link to payment transactions on Sale Order form view.
[sale_triple_discount](sale_triple_discount/) | 14.0.3.0.2 |  | Manage triple discount on sale order lines
[sale_validity](sale_validity/) | 14.0.1.0.2 |  | Set a default validity delay on quotations
[sale_validity_auto_cancel](sale_validity_auto_cancel/) | 14.0.1.0.0 | <a href='https://github.com/JordiMForgeFlow'><img src='https://github.com/JordiMForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiMForgeFlow'/></a> | Automatically cancel quotations after validity period.
[sale_wishlist](sale_wishlist/) | 14.0.1.0.2 |  | Handle sale wishlist for partners
[sales_team_security](sales_team_security/) | 14.0.2.0.1 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | New group for seeing only sales channel's documents
[sales_team_security_crm](sales_team_security_crm/) | 14.0.3.0.1 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Integrates sales_team_security with crm
[sales_team_security_sale](sales_team_security_sale/) | 14.0.3.0.1 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Integrates sales_team_security with sale

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/search-engine


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/search-engine&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/search-engine/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/search-engine/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/search-engine/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/search-engine/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/search-engine/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/search-engine)
[![Translation Status](https://translation.odoo-community.org/widgets/search-engine-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/search-engine-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# search-engine

External search engine connectors

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[connector_algolia](connector_algolia/) | 14.0.2.3.0 |  | Connector For Algolia Search Engine
[connector_elasticsearch](connector_elasticsearch/) | 14.0.2.6.1 |  | Connector For Elasticsearch Search Engine
[connector_search_engine](connector_search_engine/) | 14.0.2.9.0 |  | Connector Search Engine

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/server-auth


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/server-auth&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/server-auth/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-auth/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/server-auth/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-auth/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/server-auth/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/server-auth)
[![Translation Status](https://translation.odoo-community.org/widgets/server-auth-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/server-auth-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# server-auth

Odoo server side authentication modules

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[auth_admin_passkey](auth_admin_passkey/) | 14.0.1.0.1 |  | Allows system administrator to authenticate with any account
[auth_api_key](auth_api_key/) | 14.0.3.0.1 |  | Authenticate http requests from an API key
[auth_api_key_group](auth_api_key_group/) | 14.0.1.1.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Allow grouping API keys together. Grouping per se does nothing. This feature is supposed to be used by other modules to limit access to services or records based on groups of keys.
[auth_api_key_server_env](auth_api_key_server_env/) | 14.0.1.1.0 |  | Configure api keys via server env. This can be very useful to avoid mixing your keys between your various environments when restoring databases. All you have to do is to add a new section to your configuration file according to the following convention:
[auth_dynamic_groups](auth_dynamic_groups/) | 14.0.1.0.0 |  | Have membership conditions for certain groups
[auth_jwt](auth_jwt/) | 14.0.2.1.2 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | JWT bearer token authentication.
[auth_jwt_demo](auth_jwt_demo/) | 14.0.1.3.0 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Test/demo module for auth_jwt.
[auth_ldaps](auth_ldaps/) | 14.0.1.0.1 |  | Allows to use LDAP over SSL authentication
[auth_oauth_autologin](auth_oauth_autologin/) | 14.0.1.0.1 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Automatically redirect to the OAuth provider for login
[auth_oauth_multi_token](auth_oauth_multi_token/) | 14.0.1.0.0 |  | Allow multiple connection with the same OAuth account
[auth_oidc](auth_oidc/) | 14.0.1.2.0 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Allow users to login through OpenID Connect Provider
[auth_oidc_environment](auth_oidc_environment/) | 14.0.1.0.1 |  | This module allows to use server env for OIDC configuration
[auth_saml](auth_saml/) | 14.0.1.2.2 |  | SAML2 Authentication
[auth_session_timeout](auth_session_timeout/) | 14.0.1.0.2 |  | This module disable all inactive sessions since a given delay
[auth_signup_verify_email](auth_signup_verify_email/) | 14.0.1.0.1 |  | Force uninvited users to use a good email for signup
[auth_user_case_insensitive](auth_user_case_insensitive/) | 14.0.1.0.1 |  | Makes the user login field case insensitive
[base_user_empty_password](base_user_empty_password/) | 14.0.1.0.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Allows to empty password of users
[base_user_show_email](base_user_show_email/) | 14.0.1.0.0 |  | Untangle user login and email
[impersonate_login](impersonate_login/) | 14.0.1.0.1 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | tools
[password_security](password_security/) | 14.0.1.1.0 |  | Allow admin to set password security requirements.
[user_log_view](user_log_view/) | 14.0.1.0.0 | <a href='https://github.com/trojikman'><img src='https://github.com/trojikman.png' width='32' height='32' style='border-radius:50%;' alt='trojikman'/></a> | Allow to see user's actions log
[users_ldap_groups](users_ldap_groups/) | 14.0.1.0.1 |  | Adds user accounts to groups based on rules defined by the administrator.
[users_ldap_mail](users_ldap_mail/) | 14.0.1.0.1 | <a href='https://github.com/joao-p-marques'><img src='https://github.com/joao-p-marques.png' width='32' height='32' style='border-radius:50%;' alt='joao-p-marques'/></a> | LDAP mapping for user name and e-mail
[users_ldap_populate](users_ldap_populate/) | 14.0.1.0.0 | <a href='https://github.com/joao-p-marques'><img src='https://github.com/joao-p-marques.png' width='32' height='32' style='border-radius:50%;' alt='joao-p-marques'/></a> | LDAP Populate
[vault](vault/) | 14.0.1.9.0 |  | Password vault integration in Odoo
[vault_share](vault_share/) | 14.0.1.2.1 |  | Implementation of a mechanism to share secrets

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/server-backend


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# server-backend
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/server-backend&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/server-backend/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-backend/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/server-backend/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-backend/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/server-backend/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/server-backend)
[![Translation Status](https://translation.odoo-community.org/widgets/server-backend-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/server-backend-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_external_dbsource](base_external_dbsource/) | 14.0.1.0.2 |  | External Database Sources
[base_global_discount](base_global_discount/) | 14.0.1.0.1 |  | Base Global Discount
[base_import_match](base_import_match/) | 14.0.1.0.2 |  | Try to avoid duplicates before importing
[base_user_role](base_user_role/) | 14.0.2.5.3 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> <a href='https://github.com/jcdrubay'><img src='https://github.com/jcdrubay.png' width='32' height='32' style='border-radius:50%;' alt='jcdrubay'/></a> <a href='https://github.com/novawish'><img src='https://github.com/novawish.png' width='32' height='32' style='border-radius:50%;' alt='novawish'/></a> | User roles
[base_user_role_company](base_user_role_company/) | 14.0.2.0.2 |  | User roles by company
[base_user_role_profile](base_user_role_profile/) | 14.0.1.1.0 |  | User profiles
[server_action_navigate](server_action_navigate/) | 14.0.1.0.3 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> <a href='https://github.com/ashishhirpara'><img src='https://github.com/ashishhirpara.png' width='32' height='32' style='border-radius:50%;' alt='ashishhirpara'/></a> | Navigate between any items of any Odoo Models

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/server-brand


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/server-brand&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/server-brand/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-brand/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/server-brand/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-brand/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/server-brand/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/server-brand)
[![Translation Status](https://translation.odoo-community.org/widgets/server-brand-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/server-brand-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Server Brand

(De)branding related modules.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[disable_odoo_online](disable_odoo_online/) | 14.0.1.0.0 |  | Remove odoo.com Bindings
[hr_expense_remove_mobile_link](hr_expense_remove_mobile_link/) | 14.0.1.0.0 |  | Remove Odoo Enterprise mobile app download links
[portal_odoo_debranding](portal_odoo_debranding/) | 14.0.1.0.1 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Remove Odoo Branding from Portal
[remove_odoo_enterprise](remove_odoo_enterprise/) | 14.0.2.0.0 |  | Remove enterprise modules and setting items

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/server-env


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/server-env&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/server-env.svg?branch=14.0)](https://travis-ci.com/OCA/server-env)
[![codecov](https://codecov.io/gh/OCA/server-env/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/server-env)
[![Translation Status](https://translation.odoo-community.org/widgets/server-env-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/server-env-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# server-env

None

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[auth_saml_environment](auth_saml_environment/) | 14.0.1.0.2 |  | Allows system administrator to authenticate with any account
[data_encryption](data_encryption/) | 14.0.1.0.0 |  | Store accounts and credentials encrypted by environment
[mail_environment](mail_environment/) | 14.0.1.0.1 |  | Configure mail servers with server_environment_files
[mail_environment_google_gmail](mail_environment_google_gmail/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Configure Gmail mail servers with server_environment_files
[mail_environment_office365](mail_environment_office365/) | 14.0.1.0.0 |  | Configure Office365 parameters with environment variables via server_environment
[payment_environment](payment_environment/) | 14.0.1.0.2 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Configure payment acquirers with server_environment
[server_environment](server_environment/) | 14.0.2.3.0 |  | move some configurations out of the database
[server_environment_data_encryption](server_environment_data_encryption/) | 14.0.1.0.2 |  | Server Environment Data Encryption
[server_environment_iap](server_environment_iap/) | 14.0.1.0.0 |  | Configure IAP Account with server_environment_files
[server_environment_ir_config_parameter](server_environment_ir_config_parameter/) | 14.0.1.1.1 |  | Override System Parameters from server environment file

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/server-tools


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Tools for server environment(s)
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/server-tools&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/server-tools/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-tools/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/server-tools/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-tools/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/server-tools/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/server-tools)
[![Translation Status](https://translation.odoo-community.org/widgets/server-tools-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/server-tools-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

This project aims to deal with modules related to manage Odoo server environment and provide useful tools.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[attachment_delete_restrict](attachment_delete_restrict/) | 14.0.1.0.2 | <a href='https://github.com/yostashiro'><img src='https://github.com/yostashiro.png' width='32' height='32' style='border-radius:50%;' alt='yostashiro'/></a> <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | Restrict Deletion of Attachments
[attachment_queue](attachment_queue/) | 14.0.1.0.2 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> | Base module adding the concept of queue for processing files
[attachment_synchronize](attachment_synchronize/) | 14.0.1.0.3 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> <a href='https://github.com/GSLabIt'><img src='https://github.com/GSLabIt.png' width='32' height='32' style='border-radius:50%;' alt='GSLabIt'/></a> <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Attachment Synchronize
[attachment_unindex_content](attachment_unindex_content/) | 14.0.1.0.1 | <a href='https://github.com/moylop260'><img src='https://github.com/moylop260.png' width='32' height='32' style='border-radius:50%;' alt='moylop260'/></a> <a href='https://github.com/ebirbe'><img src='https://github.com/ebirbe.png' width='32' height='32' style='border-radius:50%;' alt='ebirbe'/></a> <a href='https://github.com/luisg123v'><img src='https://github.com/luisg123v.png' width='32' height='32' style='border-radius:50%;' alt='luisg123v'/></a> | Disable indexing of attachments
[auditlog](auditlog/) | 14.0.2.0.2 |  | Audit Log
[auto_backup](auto_backup/) | 14.0.1.0.1 |  | Backups database
[autovacuum_message_attachment](autovacuum_message_attachment/) | 14.0.1.0.1 |  | Automatically delete old mail messages and attachments
[base_changeset](base_changeset/) | 14.0.2.0.2 | <a href='https://github.com/astirpe'><img src='https://github.com/astirpe.png' width='32' height='32' style='border-radius:50%;' alt='astirpe'/></a> | Track record changesets
[base_conditional_image](base_conditional_image/) | 14.0.2.0.1 |  | This module extends the functionality to support conditional images
[base_contextvars](base_contextvars/) | 14.0.1.0.4 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Patch Odoo threadlocals to use contextvars instead.
[base_cron_exclusion](base_cron_exclusion/) | 14.0.1.0.0 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Allow you to select scheduled actions that should not run simultaneously.
[base_custom_info](base_custom_info/) | 14.0.1.0.3 |  | Add custom field in models
[base_deterministic_session_gc](base_deterministic_session_gc/) | 14.0.1.0.1 |  | Provide a deterministic session garbage collection instead of the default random one
[base_exception](base_exception/) | 14.0.3.0.0 | <a href='https://github.com/hparfr'><img src='https://github.com/hparfr.png' width='32' height='32' style='border-radius:50%;' alt='hparfr'/></a> <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> | This module provide an abstract model to manage customizable exceptions to be applied on different models (sale order, invoice, ...)
[base_fontawesome](base_fontawesome/) | 14.0.5.15.5 |  | Up to date Fontawesome resources.
[base_force_record_noupdate](base_force_record_noupdate/) | 14.0.1.0.0 |  | Manually force noupdate=True on models
[base_future_response](base_future_response/) | 14.0.1.0.2 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Backport Odoo 16 FutureReponse mechanism.
[base_generate_code](base_generate_code/) | 14.0.1.1.1 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | Code Generator
[base_import_odoo](base_import_odoo/) | 14.0.1.0.0 |  | Import records from another Odoo instance
[base_jsonify](base_jsonify/) | 14.0.2.0.0 |  | Base module that provide the jsonify method on all models. WARNING: since version 14.0.2.0.0 the module have been renamed to `jsonifier`. This module now depends on it only for backward compatibility. It will be discarded in v15 likely.
[base_kanban_stage](base_kanban_stage/) | 14.0.1.0.2 |  | Provides stage model and abstract logic for inheritance
[base_kanban_stage_state](base_kanban_stage_state/) | 14.0.1.0.0 |  | Maps stages from base_kanban_stage to states
[base_m2m_custom_field](base_m2m_custom_field/) | 14.0.1.1.0 |  | Customizations of Many2many
[base_model_restrict_update](base_model_restrict_update/) | 14.0.1.1.0 |  | Update Restrict Model
[base_multi_image](base_multi_image/) | 14.0.1.0.2 |  | Allow multiple images for database objects
[base_name_search_improved](base_name_search_improved/) | 14.0.1.1.2 |  | Friendlier search when typing in relation fields
[base_name_search_multi_lang](base_name_search_multi_lang/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Name search by multiple active language
[base_order_by_related](base_order_by_related/) | 14.0.1.0.0 | <a href='https://github.com/thomaspaulb'><img src='https://github.com/thomaspaulb.png' width='32' height='32' style='border-radius:50%;' alt='thomaspaulb'/></a> | Order by non-stored related fields
[base_remote](base_remote/) | 14.0.1.0.1 |  | Remote Base
[base_report_auto_create_qweb](base_report_auto_create_qweb/) | 14.0.1.0.1 |  | Report qweb auto generation
[base_search_fuzzy](base_search_fuzzy/) | 14.0.1.0.3 |  | Fuzzy search with the PostgreSQL trigram extension
[base_sequence_default](base_sequence_default/) | 14.0.1.0.0 | <a href='https://github.com/Shide'><img src='https://github.com/Shide.png' width='32' height='32' style='border-radius:50%;' alt='Shide'/></a> <a href='https://github.com/yajo'><img src='https://github.com/yajo.png' width='32' height='32' style='border-radius:50%;' alt='yajo'/></a> | Use sequences for default values of fields when creating a new record
[base_sequence_option](base_sequence_option/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Alternative sequence options for specific models
[base_sparse_field_list_support](base_sparse_field_list_support/) | 14.0.1.0.1 |  | add list support to convert_to_cache()
[base_technical_user](base_technical_user/) | 14.0.1.0.2 |  | Add a technical user parameter on the company
[base_time_parameter](base_time_parameter/) | 14.0.3.1.1 | <a href='https://github.com/appstogrow'><img src='https://github.com/appstogrow.png' width='32' height='32' style='border-radius:50%;' alt='appstogrow'/></a> <a href='https://github.com/nimarosa'><img src='https://github.com/nimarosa.png' width='32' height='32' style='border-radius:50%;' alt='nimarosa'/></a> | Time dependent parameters Adds the feature to define parameters with time based versions.
[base_time_window](base_time_window/) | 14.0.1.0.1 |  | Base model to handle time windows
[base_video_link](base_video_link/) | 14.0.1.1.2 |  | Add the possibility to link video on record
[base_view_full_arch](base_view_full_arch/) | 14.0.1.0.0 |  | Allows displaying the full, compiled architecture for all views
[base_view_inheritance_extension](base_view_inheritance_extension/) | 14.0.2.0.1 |  | Adds more operators for view inheritance
[bus_alt_connection](bus_alt_connection/) | 14.0.1.0.0 |  | Needed when using PgBouncer as a connection pooler
[configuration_helper](configuration_helper/) | 14.0.1.0.1 |  | Configuration Helper
[cron_daylight_saving_time_resistant](cron_daylight_saving_time_resistant/) | 14.0.1.0.0 |  | Run cron on fixed hours
[database_cleanup](database_cleanup/) | 14.0.1.1.2 |  | Database cleanup
[datetime_formatter](datetime_formatter/) | 14.0.1.0.0 |  | Helper functions to give correct format to date[time] fields
[dbfilter_from_header](dbfilter_from_header/) | 14.0.1.0.1 |  | Filter databases with HTTP headers
[excel_import_export](excel_import_export/) | 14.0.1.1.2 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Base module for developing Excel import/export/report
[excel_import_export_demo](excel_import_export_demo/) | 14.0.1.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Excel Import/Export/Report Demo
[fetchmail_incoming_log](fetchmail_incoming_log/) | 14.0.1.0.0 |  | Log all messages received, before they start to be processed.
[fetchmail_notify_error_to_sender](fetchmail_notify_error_to_sender/) | 14.0.1.0.0 |  | If fetching mails gives error, send an email to sender
[fetchmail_notify_error_to_sender_test](fetchmail_notify_error_to_sender_test/) | 14.0.1.0.0 |  | Test for Fetchmail Notify Error to Sender
[fix_compute_trans_implied_groups](fix_compute_trans_implied_groups/) | 14.0.1.0.0 |  | Fix transitively implied groups computation
[html_image_url_extractor](html_image_url_extractor/) | 14.0.1.0.1 |  | Extract images found in any HTML field
[html_text](html_text/) | 14.0.1.0.1 |  | Generate excerpts from any HTML field
[iap_alternative_provider](iap_alternative_provider/) | 14.0.1.0.0 | <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> | Base module for providing alternative provider for iap apps
[jsonifier](jsonifier/) | 14.0.1.2.3 |  | JSON-ify data for all models
[jsonifier_stored](jsonifier_stored/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Pre-compute and store JSON data on any model
[letsencrypt](letsencrypt/) | 14.0.1.0.2 |  | Request SSL certificates from letsencrypt.org
[mail_cleanup](mail_cleanup/) | 14.0.1.0.0 |  | Mark as read or delete mails after a set time
[model_read_only](model_read_only/) | 14.0.3.0.3 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> | Model Read Only
[module_analysis](module_analysis/) | 14.0.1.0.3 |  | Add analysis tools regarding installed modules to know which installed modules comes from Odoo Core, OCA, or are custom modules
[module_auto_update](module_auto_update/) | 14.0.1.1.1 |  | Automatically update Odoo modules
[module_change_auto_install](module_change_auto_install/) | 14.0.1.0.3 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Customize auto installables modules by configuration
[module_prototyper](module_prototyper/) | 14.0.1.0.1 |  | Prototype your module.
[nsca_client](nsca_client/) | 14.0.1.0.2 |  | Send passive alerts to monitor your Odoo application.
[onchange_helper](onchange_helper/) | 14.0.1.0.4 |  | Technical module that ease execution of onchange in Python code
[profiler](profiler/) | 14.0.1.0.0 | <a href='https://github.com/thomaspaulb'><img src='https://github.com/thomaspaulb.png' width='32' height='32' style='border-radius:50%;' alt='thomaspaulb'/></a> | profiler
[rpc_helper](rpc_helper/) | 14.0.1.2.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Helpers for disabling RPC calls
[scheduler_error_mailer](scheduler_error_mailer/) | 14.0.1.2.1 |  | Scheduler Error Mailer
[sentry](sentry/) | 14.0.3.0.2 | <a href='https://github.com/barsi'><img src='https://github.com/barsi.png' width='32' height='32' style='border-radius:50%;' alt='barsi'/></a> <a href='https://github.com/naglis'><img src='https://github.com/naglis.png' width='32' height='32' style='border-radius:50%;' alt='naglis'/></a> <a href='https://github.com/versada'><img src='https://github.com/versada.png' width='32' height='32' style='border-radius:50%;' alt='versada'/></a> <a href='https://github.com/moylop260'><img src='https://github.com/moylop260.png' width='32' height='32' style='border-radius:50%;' alt='moylop260'/></a> <a href='https://github.com/fernandahf'><img src='https://github.com/fernandahf.png' width='32' height='32' style='border-radius:50%;' alt='fernandahf'/></a> | Report Odoo errors to Sentry
[sequence_python](sequence_python/) | 14.0.1.0.0 |  | Calculate a sequence number from a Python expression
[session_db](session_db/) | 14.0.1.0.2 | <a href='https://github.com/sbidoul'><img src='https://github.com/sbidoul.png' width='32' height='32' style='border-radius:50%;' alt='sbidoul'/></a> | Store sessions in DB
[slow_statement_logger](slow_statement_logger/) | 14.0.1.0.1 |  | Log slow SQL statements
[sql_export](sql_export/) | 14.0.1.2.2 |  | Export data in csv file with SQL requests
[sql_export_excel](sql_export_excel/) | 14.0.1.1.1 |  | Allow to export a sql query to an excel file.
[sql_export_mail](sql_export_mail/) | 14.0.1.0.0 |  | Send csv file generated by sql query by mail.
[sql_request_abstract](sql_request_abstract/) | 14.0.1.3.0 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Abstract Model to manage SQL Requests
[test_base_time_window](test_base_time_window/) | 14.0.1.0.1 |  | Test Base model to handle time windows
[tracking_manager](tracking_manager/) | 14.0.1.3.0 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> | This module tracks all fields of a model, including one2many and many2many ones.
[upgrade_analysis](upgrade_analysis/) | 14.0.3.0.0 |  | Performs a difference analysis between modules installed on two different Odoo instances
[url_attachment_search_fuzzy](url_attachment_search_fuzzy/) | 14.0.1.0.1 | <a href='https://github.com/mariadforgelow'><img src='https://github.com/mariadforgelow.png' width='32' height='32' style='border-radius:50%;' alt='mariadforgelow'/></a> | Fuzzy Search of URL in Attachments

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/server-ux


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Server UX
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/server-ux&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/server-ux/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-ux/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/server-ux/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/server-ux/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/server-ux/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/server-ux)
[![Translation Status](https://translation.odoo-community.org/widgets/server-ux-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/server-ux-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Server side features for usability and user experience related.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[barcode_action](barcode_action/) | 14.0.1.0.3 |  | Allows to use barcodes as a launcher
[base_action_visibility_restriction](base_action_visibility_restriction/) | 14.0.1.0.0 | <a href='https://github.com/JordiMForgeFlow'><img src='https://github.com/JordiMForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiMForgeFlow'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Restrict (with groups) action visibilty
[base_action_visibility_restriction_domain](base_action_visibility_restriction_domain/) | 14.0.1.0.0 | <a href='https://github.com/ilyasprogrammer'><img src='https://github.com/ilyasprogrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasprogrammer'/></a> | Restrict with groups and domain action access
[base_archive_date](base_archive_date/) | 14.0.1.0.0 | <a href='https://github.com/GuillemCForgeFlow'><img src='https://github.com/GuillemCForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='GuillemCForgeFlow'/></a> | Adds an archive timestamp and user doing the archiving to all models.
[base_cancel_confirm](base_cancel_confirm/) | 14.0.1.1.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Base Cancel Confirm
[base_custom_filter](base_custom_filter/) | 14.0.1.0.1 | <a href='https://github.com/AshishHirapara'><img src='https://github.com/AshishHirapara.png' width='32' height='32' style='border-radius:50%;' alt='AshishHirapara'/></a> <a href='https://github.com/ForgeFlow'><img src='https://github.com/ForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ForgeFlow'/></a> | Add custom filters in standard filters and group by dropdowns
[base_export_manager](base_export_manager/) | 14.0.1.1.0 |  | Manage model export profiles
[base_import_security_group](base_import_security_group/) | 14.0.1.0.1 |  | Group-based permissions for importing CSV files
[base_menu_visibility_restriction](base_menu_visibility_restriction/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Restrict (with groups) menu visibilty
[base_optional_quick_create](base_optional_quick_create/) | 14.0.1.0.0 |  | Avoid "quick create" on m2o fields, on a "by model" basis
[base_recurrence](base_recurrence/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Allows to define base methods for recurrence computation
[base_revision](base_revision/) | 14.0.1.1.1 |  | Keep track of revised document
[base_rule_visibility_restriction](base_rule_visibility_restriction/) | 14.0.1.0.0 | <a href='https://github.com/GuillemCForgeFlow'><img src='https://github.com/GuillemCForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='GuillemCForgeFlow'/></a> | Exclude Record Rules for certain groups
[base_search_custom_field_filter](base_search_custom_field_filter/) | 14.0.1.1.1 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Add custom filters for fields via UI
[base_substate](base_substate/) | 14.0.1.0.0 |  | Base Sub State
[base_technical_features](base_technical_features/) | 14.0.1.1.1 |  | Access to technical features without activating debug mode
[base_tier_validation](base_tier_validation/) | 14.0.4.1.1 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Implement a validation process based on tiers.
[base_tier_validation_correction](base_tier_validation_correction/) | 14.0.1.0.2 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Correct tier.review data after it has been created.
[base_tier_validation_formula](base_tier_validation_formula/) | 14.0.2.0.1 |  | Formulas for Base tier validation
[base_tier_validation_forward](base_tier_validation_forward/) | 14.0.1.0.2 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Forward option for base tiers
[base_tier_validation_report](base_tier_validation_report/) | 14.0.1.1.2 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Reports related to tier validation
[base_tier_validation_server_action](base_tier_validation_server_action/) | 14.0.2.0.0 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Add option to call server action when a tier is validated
[base_tier_validation_waiting](base_tier_validation_waiting/) | 14.0.1.0.0 |  | Base Tier Validation Extension to add waiting status
[base_user_locale](base_user_locale/) | 14.0.1.2.0 |  | User Locale Settings
[chained_swapper](chained_swapper/) | 14.0.1.0.2 |  | Chained Swapper
[date_range](date_range/) | 14.0.2.2.0 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Manage all kind of date range
[date_range_account](date_range_account/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Add Date Range menu entry in Invoicing app
[default_multi_user](default_multi_user/) | 14.0.1.0.0 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Allows to share user-defined defaults among several users.
[document_quick_access](document_quick_access/) | 14.0.1.0.0 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Document quick access
[document_quick_access_folder_auto_classification](document_quick_access_folder_auto_classification/) | 14.0.2.1.3 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Auto classification of Documents after reading a QR
[filter_multi_user](filter_multi_user/) | 14.0.1.0.0 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Allows to share user-defined filters filters among several users.
[mass_editing](mass_editing/) | 14.0.1.1.4 |  | Mass Editing
[mass_operation_abstract](mass_operation_abstract/) | 14.0.1.0.2 |  | Abstract Tools used for modules that realize operation on many items
[multi_step_wizard](multi_step_wizard/) | 14.0.1.0.0 |  | Multi-Steps Wizards
[sequence_check_digit](sequence_check_digit/) | 14.0.1.0.2 |  | Adds a check digit on sequences
[sequence_range_end](sequence_range_end/) | 14.0.1.0.1 |  | Sequence prefix/suffix option, 'range_end_', to use the beginning of the range
[sequence_reset_period](sequence_reset_period/) | 14.0.1.0.0 |  | Auto-generate yearly/monthly/weekly/daily sequence period ranges
[server_action_domain](server_action_domain/) | 14.0.1.0.0 |  | Apply a domain filter before executing server actions on records
[test_base_tier_validation](test_base_tier_validation/) | 14.0.1.0.2 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Test Base Tier Validation
[web_archive_date](web_archive_date/) | 14.0.1.0.1 | <a href='https://github.com/GuillemCForgeFlow'><img src='https://github.com/GuillemCForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='GuillemCForgeFlow'/></a> | Reflects the Latest Archived Date and Latest Archived by on the record metadata.
[web_tree_customized_field_list](web_tree_customized_field_list/) | 14.0.1.0.0 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> | Add fields into list view

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/shift-planning


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/shift-planning&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/shift-planning/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/shift-planning/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/shift-planning/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/shift-planning/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/shift-planning/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/shift-planning)
[![Translation Status](https://translation.odoo-community.org/widgets/shift-planning-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/shift-planning-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Shift Planning

Define shift planning and organise the work of your organization's members.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[hr_shift](hr_shift/) | 14.0.1.0.0 |  | Define shifts for employees
[hr_shift_holidays_public](hr_shift_holidays_public/) | 14.0.1.0.0 |  | Avoid planning shifts on holidays

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/sign


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/sign&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/sign/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/sign/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/sign/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/sign/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/sign/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/sign)
[![Translation Status](https://translation.odoo-community.org/widgets/sign-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/sign-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Odoo modules for signing purposes

Here are OCA modules that have digital signature functionalities.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[maintenance_sign_oca](maintenance_sign_oca/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Maintenance Sign Oca
[project_task_sign_oca](project_task_sign_oca/) | 14.0.1.0.0 |  | Project Task Sign Oca
[sale_order_sign_oca](sale_order_sign_oca/) | 14.0.1.0.0 |  | KMEE
[sign_oca](sign_oca/) | 14.0.2.4.7 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> | Allow to sign documents inside Odoo CE

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/social


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Social addons for Odoo
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/social&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/social/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/social/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/social/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/social/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/social/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/social)
[![Translation Status](https://translation.odoo-community.org/widgets/social-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/social-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Addons concerning Odoo's social ERP features and messaging in general.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[base_search_mail_content](base_search_mail_content/) | 14.0.1.0.1 |  | Base Search Mail Content
[email_template_configurator](email_template_configurator/) | 14.0.1.0.1 |  | Simplifies use of placeholders in email templates
[email_template_qweb](email_template_qweb/) | 14.0.1.0.1 |  | Use the QWeb templating mechanism for emails
[fetchmail_thread_default](fetchmail_thread_default/) | 14.0.1.0.0 |  | Post unkonwn messages to an existing thread
[mail_activity_board](mail_activity_board/) | 14.0.1.1.1 |  | Add Activity Boards
[mail_activity_creator](mail_activity_creator/) | 14.0.1.0.1 |  | Show activities creator
[mail_activity_done](mail_activity_done/) | 14.0.1.0.2 |  | Mail Activity Done
[mail_activity_partner](mail_activity_partner/) | 14.0.1.0.0 |  | Add Partner to Activities
[mail_activity_reply_creator](mail_activity_reply_creator/) | 14.0.1.0.1 |  | Assign new to its creator
[mail_activity_team](mail_activity_team/) | 14.0.1.2.0 |  | Add Teams to Activities
[mail_activity_unlink_log](mail_activity_unlink_log/) | 14.0.1.0.0 |  | Leave a message when an activity is unlinked
[mail_allow_portal_internal_note](mail_allow_portal_internal_note/) | 14.0.1.0.2 |  | Portal users can access internal messages related to own or other companies
[mail_attach_existing_attachment](mail_attach_existing_attachment/) | 14.0.1.0.0 |  | Adding attachment on the object by sending this one
[mail_attach_existing_attachment_account](mail_attach_existing_attachment_account/) | 14.0.1.0.1 |  | Module to use attach existing attachment for account module
[mail_autogenerated_header](mail_autogenerated_header/) | 14.0.1.0.0 |  | Add headers to Odoo's mails indicating they are autogenerated
[mail_autosubscribe](mail_autosubscribe/) | 14.0.1.0.0 |  | Automatically subscribe partners to its company's business documents
[mail_chatter_company_tracking](mail_chatter_company_tracking/) | 14.0.1.0.0 | <a href='https://github.com/adasatorres'><img src='https://github.com/adasatorres.png' width='32' height='32' style='border-radius:50%;' alt='adasatorres'/></a> | This add-on includes the company name in the email chatter tracking when it is a company-dependent field.
[mail_chatter_thread_colour](mail_chatter_thread_colour/) | 14.0.1.0.1 |  | Allow to change the colour of threads
[mail_contact_type](mail_contact_type/) | 14.0.1.0.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Mail Contact Type
[mail_debrand](mail_debrand/) | 14.0.2.2.4 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> <a href='https://github.com/joao-p-marques'><img src='https://github.com/joao-p-marques.png' width='32' height='32' style='border-radius:50%;' alt='joao-p-marques'/></a> | Remove Odoo branding in sent emails Removes anchor <a href odoo.com togheder with it's parent ( for powerd by) form all the templates removes any 'odoo' that are in tempalte texts > 20characters
[mail_drop_target](mail_drop_target/) | 14.0.1.0.3 |  | Attach emails to Odoo by dragging them from your desktop
[mail_filter_adressee_by_contact](mail_filter_adressee_by_contact/) | 14.0.1.1.0 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | Adresses filter by partner contacts and users
[mail_full_expand](mail_full_expand/) | 14.0.1.0.0 |  | Expand mail in a big window
[mail_improved_tracking_value](mail_improved_tracking_value/) | 14.0.1.0.1 |  | Improves tracking changed values for certain type of fields.Adds a user-friendly view to consult them.
[mail_inline_css](mail_inline_css/) | 14.0.1.0.0 |  | Convert style tags in inline style in your mails
[mail_layout_force](mail_layout_force/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Force a mail layout on selected email templates
[mail_layout_preview](mail_layout_preview/) | 14.0.1.0.1 |  | Preview email templates in the browser
[mail_notification_clean_status_error](mail_notification_clean_status_error/) | 14.0.1.0.1 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Extend Odoo scheduled action to also delete notifications in error.
[mail_notification_custom_subject](mail_notification_custom_subject/) | 14.0.1.0.1 | <a href='https://github.com/joao-p-marques'><img src='https://github.com/joao-p-marques.png' width='32' height='32' style='border-radius:50%;' alt='joao-p-marques'/></a> | Apply a custom subject to mail notifications
[mail_notification_with_history](mail_notification_with_history/) | 14.0.1.0.1 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Add the previous chatter discussion into new email notifications.
[mail_optional_autofollow](mail_optional_autofollow/) | 14.0.1.0.1 |  | Choose if you want to automatically add new recipients as followers on mail.compose.message
[mail_optional_follower_notification](mail_optional_follower_notification/) | 14.0.1.1.0 |  | Choose to notify followers on mail.compose.message
[mail_outbound_static](mail_outbound_static/) | 14.0.2.0.1 |  | Allows you to configure the from header for a mail server.
[mail_partner_opt_out](mail_partner_opt_out/) | 14.0.1.0.0 |  | Add the partner's email to the blackmailed list
[mail_preview_audio](mail_preview_audio/) | 14.0.1.0.0 |  | Allow to preview audio files
[mail_preview_base](mail_preview_base/) | 14.0.1.0.0 |  | Base to add more previewing options
[mail_quoted_reply](mail_quoted_reply/) | 14.0.1.0.1 |  | Make a reply using a message
[mail_restrict_follower_selection](mail_restrict_follower_selection/) | 14.0.1.1.0 |  | Define a domain from which followers can be selected
[mail_restrict_send_button](mail_restrict_send_button/) | 14.0.1.1.1 |  | Security for Send Message Button on Chatter Area
[mail_send_copy](mail_send_copy/) | 14.0.1.0.1 |  | Send to you a copy of each mail sent by Odoo
[mail_server_by_user](mail_server_by_user/) | 14.0.1.0.0 | <a href='https://github.com/ChrisOForgeFlow'><img src='https://github.com/ChrisOForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='ChrisOForgeFlow'/></a> | Email Server By User
[mail_show_follower](mail_show_follower/) | 14.0.1.1.0 |  | Show CC document followers in mails.
[mail_template_multi_attachment](mail_template_multi_attachment/) | 14.0.1.1.0 |  | Module that allows to generate multi attachments on an email template.
[mail_thread_create_nolog](mail_thread_create_nolog/) | 14.0.1.0.0 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Display a fake (non-stored) create log in the chatter.
[mail_tracking](mail_tracking/) | 14.0.3.2.1 |  | Email tracking system for all mails sent
[mail_tracking_mailgun](mail_tracking_mailgun/) | 14.0.2.1.0 |  | Mail tracking and Mailgun webhooks integration
[mail_tracking_mass_mailing](mail_tracking_mass_mailing/) | 14.0.1.1.1 |  | Improve mass mailing email tracking
[mass_mailing_company_newsletter](mass_mailing_company_newsletter/) | 14.0.1.0.1 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Easily manage partner's subscriptions to your main mailing list.
[mass_mailing_contact_partner](mass_mailing_contact_partner/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Links mailing.contacts with res.partners.
[mass_mailing_custom_unsubscribe](mass_mailing_custom_unsubscribe/) | 14.0.1.0.1 |  | Know and track (un)subscription reasons, GDPR compliant
[mass_mailing_event_registration_exclude](mass_mailing_event_registration_exclude/) | 14.0.1.0.0 |  | Link mass mailing with event for excluding recipients
[mass_mailing_list_dynamic](mass_mailing_list_dynamic/) | 14.0.1.0.0 |  | Mass mailing lists that get autopopulated
[mass_mailing_partner](mass_mailing_partner/) | 14.0.1.1.0 |  | Link partners with mass-mailing
[mass_mailing_resend](mass_mailing_resend/) | 14.0.1.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Resend mass mailings
[mass_mailing_subscription_date](mass_mailing_subscription_date/) | 14.0.1.0.0 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Track contact's subscription date to mailing lists
[mass_mailing_subscription_email](mass_mailing_subscription_email/) | 14.0.1.0.4 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Send notification emails when contacts subscription changes.
[mass_mailing_unique](mass_mailing_unique/) | 14.0.1.0.0 |  | Avoids duplicate mailing lists and contacts
[microsoft_outlook_single_tenant](microsoft_outlook_single_tenant/) | 14.0.2.0.0 |  | Microsoft Outlook Single Tenant (DEPRECATED)
[website_mass_mailing_name](website_mass_mailing_name/) | 14.0.1.0.0 |  | Ask for name when subscribing, and create and/or link partner

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/stock-logistics-barcode


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/stock-logistics-barcode&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/stock-logistics-barcode/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-barcode/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/stock-logistics-barcode/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-barcode/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/stock-logistics-barcode/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/stock-logistics-barcode)
[![Translation Status](https://translation.odoo-community.org/widgets/stock-logistics-barcode-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/stock-logistics-barcode-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# stock-logistics-barcode

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[barcode_generator_product_variant](barcode_generator_product_variant/) | 14.0.1.0.1 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Barcode Generator Product Variant
[barcodes_generator_abstract](barcodes_generator_abstract/) | 14.0.1.0.4 |  | Generate Barcodes for Any Models
[barcodes_generator_location](barcodes_generator_location/) | 14.0.1.0.0 |  | Generate Barcodes for Stock Locations
[barcodes_generator_package](barcodes_generator_package/) | 14.0.1.0.1 |  | Generate Barcodes for Product Packaging
[barcodes_generator_product](barcodes_generator_product/) | 14.0.1.2.1 | <a href='https://github.com/legalsylvain'><img src='https://github.com/legalsylvain.png' width='32' height='32' style='border-radius:50%;' alt='legalsylvain'/></a> | Generate Barcodes for Products (Templates and Variants)
[barcodes_generator_product_multi_barcode](barcodes_generator_product_multi_barcode/) | 14.0.1.0.2 | <a href='https://github.com/dessanhemrayev'><img src='https://github.com/dessanhemrayev.png' width='32' height='32' style='border-radius:50%;' alt='dessanhemrayev'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> <a href='https://github.com/AshishHirapara'><img src='https://github.com/AshishHirapara.png' width='32' height='32' style='border-radius:50%;' alt='AshishHirapara'/></a> | Barcode Generator product - multi barcode
[base_gs1_barcode](base_gs1_barcode/) | 14.0.1.1.0 |  | Decoding API for GS1-128 (aka UCC/EAN-128) and GS1-Datamatrix
[product_barcode_constraint_per_company](product_barcode_constraint_per_company/) | 14.0.1.1.0 |  | Change the product barcode constraint, allowing the same barcode for differents companies
[product_gs1_barcode](product_gs1_barcode/) | 14.0.1.0.0 |  | Encoding for GS1-128 (aka UCC/EAN-128) and GS1-Datamatrix
[product_multi_barcode](product_multi_barcode/) | 14.0.1.2.1 |  | Multiple barcodes on products
[product_multi_barcode_constraint_per_company](product_multi_barcode_constraint_per_company/) | 14.0.1.0.0 |  | This is a bridge module between "product_multi_barcode" and "product_barcode_constraint_per_company"
[product_multi_barcode_stock_menu](product_multi_barcode_stock_menu/) | 14.0.1.1.0 |  | Multiple barcodes menu
[product_multi_barcode_supplierinfo](product_multi_barcode_supplierinfo/) | 14.0.1.0.1 |  | Adds supplier pricelist barcode in product barcode
[product_supplierinfo_barcode](product_supplierinfo_barcode/) | 14.0.1.1.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Add a barcode to supplier pricelist items
[sale_input_barcode](sale_input_barcode/) | 14.0.2.1.0 | <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Add Sale line with barcode
[sale_input_barcode_gs1](sale_input_barcode_gs1/) | 14.0.2.0.0 | <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Add Sale line with barcode using GS1 barcodes
[stock_barcodes](stock_barcodes/) | 14.0.4.0.1 |  | It provides read barcode on stock operations.
[stock_barcodes_automatic_entry](stock_barcodes_automatic_entry/) | 14.0.1.0.0 | <a href='https://github.com/AdriaGForgeFlow'><img src='https://github.com/AdriaGForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='AdriaGForgeFlow'/></a> | This module will automatically trigger the click event on a button with the class 'barcode-automatic-entry' after a barcode scanned has been processed.
[stock_barcodes_gs1](stock_barcodes_gs1/) | 14.0.2.0.1 |  | It provides read GS1 barcode on stock operations.
[stock_barcodes_gs1_expiry](stock_barcodes_gs1_expiry/) | 14.0.1.0.1 |  | It provides read expiry dates from GS1 barcode on stock operations.
[stock_barcodes_picking_batch](stock_barcodes_picking_batch/) | 14.0.1.0.0 |  | It provides read barcodes on stock operations from batch pickings.
[stock_inventory_barcode](stock_inventory_barcode/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Add simple barcode interface on inventories

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/stock-logistics-reporting


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/stock-logistics-reporting&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/stock-logistics-reporting/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-reporting/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/stock-logistics-reporting/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-reporting/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/stock-logistics-reporting/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/stock-logistics-reporting)
[![Translation Status](https://translation.odoo-community.org/widgets/stock-logistics-reporting-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/stock-logistics-reporting-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# stock-logistics-reporting

Reporting modules for stock and logistics in Odoo

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[delivery_line_sale_line_position](delivery_line_sale_line_position/) | 14.0.1.0.0 |  | Adds the sale line position to the delivery report lines
[printing_auto_stock_picking](printing_auto_stock_picking/) | 14.0.1.1.1 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Printing Auto Stock Picking
[stock_account_quantity_history_location](stock_account_quantity_history_location/) | 14.0.1.0.1 |  | Glue module between Stock Account and Stock Quantity History Location modules
[stock_account_valuation_report](stock_account_valuation_report/) | 14.0.1.0.1 |  | Improves logic of the Inventory Valuation Report
[stock_average_daily_sale](stock_average_daily_sale/) | 14.0.1.0.3 |  | Allows to gather delivered products average on daily basis
[stock_card_report](stock_card_report/) | 14.0.1.0.3 |  | Add stock card report on Inventory Reporting.
[stock_inventory_valuation_pivot](stock_inventory_valuation_pivot/) | 14.0.1.1.0 |  | Add pivot view to the stock inventory valuation report
[stock_inventory_valuation_report](stock_inventory_valuation_report/) | 14.0.1.0.1 |  | Add report button on Inventory Valuation.
[stock_picking_comment_template](stock_picking_comment_template/) | 14.0.1.1.0 |  | Comments texts templates on Picking documents
[stock_picking_group_by_partner_by_carrier_sale_line_position](stock_picking_group_by_partner_by_carrier_sale_line_position/) | 14.0.1.0.2 |  | Glue module for sale position and delivery report grouped
[stock_picking_report_custom_description](stock_picking_report_custom_description/) | 14.0.2.0.0 | <a href='https://github.com/carlosdauden'><img src='https://github.com/carlosdauden.png' width='32' height='32' style='border-radius:50%;' alt='carlosdauden'/></a> | Show moves description in picking reports
[stock_picking_report_valued](stock_picking_report_valued/) | 14.0.1.2.3 |  | Adding Valued Picking on Delivery Slip report
[stock_quant_history](stock_quant_history/) | 14.0.1.3.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> <a href='https://github.com/StephaneMangin'><img src='https://github.com/StephaneMangin.png' width='32' height='32' style='border-radius:50%;' alt='StephaneMangin'/></a> | Re-generate stock quants for given date
[stock_quant_history_queued](stock_quant_history_queued/) | 14.0.1.0.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Use Queue jop to generate stock quants snapshots
[stock_quantity_history_location](stock_quantity_history_location/) | 14.0.1.0.1 |  | Provides stock quantity by location on past date
[stock_report_quantity_by_location](stock_report_quantity_by_location/) | 14.0.1.0.0 |  | Stock Report Quantity By Location

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/stock-logistics-tracking


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/stock-logistics-tracking&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/stock-logistics-tracking/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-tracking/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/stock-logistics-tracking/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-tracking/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/stock-logistics-tracking/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/stock-logistics-tracking)
[![Translation Status](https://translation.odoo-community.org/widgets/stock-logistics-tracking-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/stock-logistics-tracking-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# stock-logistics-tracking

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[stock_packaging_usability](stock_packaging_usability/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Faster packaging process in Odoo
[stock_packaging_usability_pp](stock_packaging_usability_pp/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Faster packaging process with product packaging

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/stock-logistics-transport


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# stock-logistics-transport
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/stock-logistics-transport&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/stock-logistics-transport/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-transport/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/stock-logistics-transport/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-transport/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/stock-logistics-transport/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/stock-logistics-transport)
[![Translation Status](https://translation.odoo-community.org/widgets/stock-logistics-transport-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/stock-logistics-transport-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[shipment_advice](shipment_advice/) | 14.0.2.6.0 |  | Manage your (un)loading process through shipment advices.
[shipment_advice_bill_auto_complete](shipment_advice_bill_auto_complete/) | 14.0.1.3.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Generate vendor bill lines for incoming shipment advice
[shipment_advice_bill_auto_complete_mrp](shipment_advice_bill_auto_complete_mrp/) | 14.0.1.1.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Glue module between Shipment Advice Bill Auto Complete and MRP
[shipment_advice_reception_planner](shipment_advice_reception_planner/) | 14.0.0.2.1 |  | Plan your reception into shipment advices.
[stock_dock](stock_dock/) | 14.0.1.2.0 |  | Manage the loading docks of your warehouse.
[stock_location_address](stock_location_address/) | 14.0.1.0.0 |  | Adds an address on locations
[stock_location_address_purchase](stock_location_address_purchase/) | 14.0.1.0.0 |  | Uses the location address on purchases

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/stock-logistics-warehouse


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Stock Logistics Warehouse modules
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/stock-logistics-warehouse&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/stock-logistics-warehouse/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-warehouse/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/stock-logistics-warehouse/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-warehouse/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/stock-logistics-warehouse/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/stock-logistics-warehouse)
[![Translation Status](https://translation.odoo-community.org/widgets/stock-logistics-warehouse-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/stock-logistics-warehouse-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Odoo Warehouse Management Addons

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[account_move_line_product](account_move_line_product/) | 14.0.1.0.0 |  | Displays the product in the journal entries and items
[account_move_line_stock_info](account_move_line_stock_info/) | 14.0.2.3.1 |  | Account Move Line Stock Info
[procurement_auto_create_group](procurement_auto_create_group/) | 14.0.1.3.0 |  | Allows to configure the system to propose automatically new procurement groups during the procurement run.
[procurement_auto_create_group_by_product](procurement_auto_create_group_by_product/) | 14.0.1.1.0 |  | Generate one picking per product on the procurement run.
[product_quantity_update_force_inventory](product_quantity_update_force_inventory/) | 14.0.1.0.1 |  | Product Quantity Update Force Inventory
[product_route_profile](product_route_profile/) | 14.0.1.0.4 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | Add Route profile concept on product
[sale_stock_on_hand_popup](sale_stock_on_hand_popup/) | 14.0.2.0.1 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | Sale Stock On Hand Popup
[scrap_location_filter](scrap_location_filter/) | 14.0.1.0.0 | <a href='https://github.com/opensourceintegrators'><img src='https://github.com/opensourceintegrators.png' width='32' height='32' style='border-radius:50%;' alt='opensourceintegrators'/></a> | Filters scrap location
[scrap_reason_code](scrap_reason_code/) | 14.0.1.1.1 | <a href='https://github.com/bodedra'><img src='https://github.com/bodedra.png' width='32' height='32' style='border-radius:50%;' alt='bodedra'/></a> | Reason code for scrapping
[stock_archive_constraint](stock_archive_constraint/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Stock archive constraint
[stock_available](stock_available/) | 14.0.1.1.0 |  | Stock available to promise
[stock_available_base_exclude_location](stock_available_base_exclude_location/) | 14.0.1.0.2 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> | Base module to exclude locations for product available quantities
[stock_available_immediately](stock_available_immediately/) | 14.0.1.0.0 |  | Ignore planned receptions in quantity available to promise
[stock_available_immediately_exclude_location](stock_available_immediately_exclude_location/) | 14.0.1.0.1 |  | Exclude locations from immediately usable quantity
[stock_available_mrp](stock_available_mrp/) | 14.0.1.0.6 |  | Consider the production potential is available to promise
[stock_available_portal](stock_available_portal/) | 14.0.1.0.0 | <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Show product quantity available to promise in portal
[stock_available_stock_mts_mto_rule](stock_available_stock_mts_mto_rule/) | 14.0.1.0.0 |  | Stock Avaiable Stock Mts Mto Rule
[stock_available_unreserved](stock_available_unreserved/) | 14.0.1.2.0 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Quantity of stock available for immediate use
[stock_change_qty_reason](stock_change_qty_reason/) | 14.0.1.0.2 |  | Stock Quantity Change Reason
[stock_cycle_count](stock_cycle_count/) | 14.0.1.4.3 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Adds the capability to schedule cycle counts in a warehouse through different rules defined by the user.
[stock_demand_estimate](stock_demand_estimate/) | 14.0.1.3.0 |  | Allows to create demand estimates.
[stock_demand_estimate_matrix](stock_demand_estimate_matrix/) | 14.0.1.2.0 |  | Allows to create demand estimates.
[stock_exception](stock_exception/) | 14.0.1.0.2 |  | Custom exceptions on stock picking
[stock_free_quantity](stock_free_quantity/) | 14.0.1.2.0 |  | Stock Free Quantity
[stock_generate_putaway_from_inventory](stock_generate_putaway_from_inventory/) | 14.0.1.0.0 | <a href='https://github.com/pierrickbrun'><img src='https://github.com/pierrickbrun.png' width='32' height='32' style='border-radius:50%;' alt='pierrickbrun'/></a> <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> <a href='https://github.com/kevinkhao'><img src='https://github.com/kevinkhao.png' width='32' height='32' style='border-radius:50%;' alt='kevinkhao'/></a> | Generate Putaway locations per Product deduced from Inventory
[stock_helper](stock_helper/) | 14.0.1.3.0 |  | Add methods shared between various stock modules
[stock_inventory_cost_info](stock_inventory_cost_info/) | 14.0.1.0.0 |  | Shows the cost of the inventory adjustments
[stock_inventory_discrepancy](stock_inventory_discrepancy/) | 14.0.1.1.0 |  | Adds the capability to show the discrepancy of every line in an inventory and to block the inventory validation when the discrepancy is over a user defined threshold.
[stock_inventory_exclude_sublocation](stock_inventory_exclude_sublocation/) | 14.0.1.0.1 |  | Allow to perform inventories of a location without including its child locations.
[stock_inventory_line_open](stock_inventory_line_open/) | 14.0.1.0.0 |  | Open inventory lines on validated inventory adjustments
[stock_inventory_line_product_cost](stock_inventory_line_product_cost/) | 14.0.1.0.0 |  | Stock Adjustment Cost
[stock_inventory_lockdown](stock_inventory_lockdown/) | 14.0.1.0.0 |  | Lock down stock locations during inventories.
[stock_inventory_preparation_filter](stock_inventory_preparation_filter/) | 14.0.1.0.1 |  | More filters for inventory adjustments
[stock_inventory_preparation_filter_pos](stock_inventory_preparation_filter_pos/) | 14.0.1.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Add POS category filter on inventory adjustments
[stock_inventory_tier_validation](stock_inventory_tier_validation/) | 14.0.1.0.0 | <a href='https://github.com/patrickrwilson'><img src='https://github.com/patrickrwilson.png' width='32' height='32' style='border-radius:50%;' alt='patrickrwilson'/></a> | Extends the functionality of Adjustments to support a tier validation process.
[stock_location_bin_name](stock_location_bin_name/) | 14.0.1.0.1 |  | Compute bin stock location name automatically
[stock_location_children](stock_location_children/) | 14.0.1.0.0 |  | Add relation between stock location and all its children
[stock_location_empty](stock_location_empty/) | 14.0.1.0.1 |  | Adds a filter for empty stock location
[stock_location_last_inventory_date](stock_location_last_inventory_date/) | 14.0.2.1.0 |  | Show the last inventory date for a leaf location
[stock_location_lockdown](stock_location_lockdown/) | 14.0.1.0.0 |  | Prevent to add stock on locked locations
[stock_location_orderpoint](stock_location_orderpoint/) | 14.0.1.1.2 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Declare orderpoint on a location allowing to replenish any product with the same criteria.
[stock_location_orderpoint_source_relocate](stock_location_orderpoint_source_relocate/) | 14.0.1.0.3 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Run an auto location orderpoint replenishment after the move relocation done by Stock Move Source Relocate
[stock_location_package_restriction](stock_location_package_restriction/) | 14.0.1.2.1 |  | Control if the location can contain products not in a package
[stock_location_position](stock_location_position/) | 14.0.1.0.0 |  | Add coordinate attributes on stock location.
[stock_location_route_description](stock_location_route_description/) | 14.0.1.0.0 |  | Add description field on stock routes.
[stock_location_tray](stock_location_tray/) | 14.0.1.1.3 |  | Organize a location as a matrix of cells
[stock_location_warehouse](stock_location_warehouse/) | 14.0.1.1.0 |  | Warehouse associated with a location
[stock_location_zone](stock_location_zone/) | 14.0.1.0.0 |  | Classify locations with zones.
[stock_measuring_device](stock_measuring_device/) | 14.0.1.0.1 | <a href='https://github.com/gurneyalex'><img src='https://github.com/gurneyalex.png' width='32' height='32' style='border-radius:50%;' alt='gurneyalex'/></a> | Implement a common interface for measuring and weighing devices
[stock_measuring_device_zippcube](stock_measuring_device_zippcube/) | 14.0.1.0.1 | <a href='https://github.com/gurneyalex'><img src='https://github.com/gurneyalex.png' width='32' height='32' style='border-radius:50%;' alt='gurneyalex'/></a> | Implement interface with Bosche Zippcube devicesfor packaging measurement
[stock_move_auto_assign](stock_move_auto_assign/) | 14.0.1.2.0 |  | Try to reserve moves when goods enter in a location
[stock_move_auto_assign_auto_release](stock_move_auto_assign_auto_release/) | 14.0.1.1.3 |  | Auto release moves after auto assign
[stock_move_common_dest](stock_move_common_dest/) | 14.0.1.0.1 |  | Adds field for common destination moves
[stock_move_location](stock_move_location/) | 14.0.1.4.3 |  | This module allows to move all stock in a stock location to an other one.
[stock_mts_mto_mrp_rule](stock_mts_mto_mrp_rule/) | 14.0.1.0.1 | <a href='https://github.com/geomer198'><img src='https://github.com/geomer198.png' width='32' height='32' style='border-radius:50%;' alt='geomer198'/></a> <a href='https://github.com/CetmixGitDrone'><img src='https://github.com/CetmixGitDrone.png' width='32' height='32' style='border-radius:50%;' alt='CetmixGitDrone'/></a> | Stock MTS+MTO MRP Rule
[stock_mts_mto_rule](stock_mts_mto_rule/) | 14.0.2.0.0 |  | Add a MTS+MTO route
[stock_orderpoint_generator](stock_orderpoint_generator/) | 14.0.1.0.1 |  | Mass configuration of stock order points
[stock_orderpoint_manual_procurement](stock_orderpoint_manual_procurement/) | 14.0.1.0.5 |  | Allows to create procurement orders from orderpoints instead of relying only on the scheduler.
[stock_orderpoint_manual_procurement_uom](stock_orderpoint_manual_procurement_uom/) | 14.0.1.0.2 |  | Glue module for stock_orderpoint_uom and stock_orderpoint_manual_procurement
[stock_orderpoint_move_link](stock_orderpoint_move_link/) | 14.0.1.0.2 |  | Link Reordering rules to stock moves
[stock_orderpoint_origin](stock_orderpoint_origin/) | 14.0.1.0.2 |  | Link Purchase Orders to the replenishment demand Sales Orders
[stock_orderpoint_origin_mrp_link](stock_orderpoint_origin_mrp_link/) | 14.0.1.0.0 |  | Link Purchase Orders to the replenishment demand MOs
[stock_orderpoint_purchase_link](stock_orderpoint_purchase_link/) | 14.0.1.1.0 |  | Link Reordering rules to purchase orders
[stock_orderpoint_route](stock_orderpoint_route/) | 14.0.1.1.1 |  | Allows to force a route to be used when procuring from orderpoints
[stock_orderpoint_uom](stock_orderpoint_uom/) | 14.0.1.0.0 |  | Allows to create procurement orders in the UoM indicated in the orderpoint
[stock_packaging_calculator](stock_packaging_calculator/) | 14.0.1.3.1 |  | Compute product quantity to pick by packaging
[stock_packaging_calculator_packaging_type](stock_packaging_calculator_packaging_type/) | 14.0.1.0.0 |  | Glue module for packaging type
[stock_picking_cancel_confirm](stock_picking_cancel_confirm/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Stock Picking Cancel Confirm
[stock_picking_procure_method](stock_picking_procure_method/) | 14.0.1.0.0 |  | Allows to force the procurement method from the picking
[stock_picking_show_linked](stock_picking_show_linked/) | 14.0.1.0.2 |  | This addon allows to easily access related pickings (in the case of chained routes) through a button in the parent picking view.
[stock_picking_type_user_restriction](stock_picking_type_user_restriction/) | 14.0.1.0.2 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Restrict some users to see and use only certain picking types
[stock_picking_volume](stock_picking_volume/) | 14.0.1.1.1 | <a href='https://github.com/lmignon'><img src='https://github.com/lmignon.png' width='32' height='32' style='border-radius:50%;' alt='lmignon'/></a> | Compute volume information on stock moves and pickings
[stock_picking_volume_packaging](stock_picking_volume_packaging/) | 14.0.1.1.0 |  | Use volume information on potential product packaging to compute the volume of a stock.move
[stock_procurement_group_hook](stock_procurement_group_hook/) | 14.0.1.0.0 |  | Adds Hook to Procurement Group run method.
[stock_product_qty_by_packaging](stock_product_qty_by_packaging/) | 14.0.1.0.0 |  | Compute product quantity to pick by packaging
[stock_pull_list](stock_pull_list/) | 14.0.1.2.1 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | The pull list checks the stock situation and calculates needed quantities.
[stock_putaway_method](stock_putaway_method/) | 14.0.1.0.0 | <a href='https://github.com/asaunier'><img src='https://github.com/asaunier.png' width='32' height='32' style='border-radius:50%;' alt='asaunier'/></a> | Add the putaway strategy method back, removed from the stock module in Odoo 12
[stock_putaway_product_template](stock_putaway_product_template/) | 14.0.1.1.0 | <a href='https://github.com/kevinkhao'><img src='https://github.com/kevinkhao.png' width='32' height='32' style='border-radius:50%;' alt='kevinkhao'/></a> <a href='https://github.com/sebastienbeau'><img src='https://github.com/sebastienbeau.png' width='32' height='32' style='border-radius:50%;' alt='sebastienbeau'/></a> | Add product template in putaway strategies from the product view
[stock_quant_manual_assign](stock_quant_manual_assign/) | 14.0.1.4.0 |  | Stock - Manual Quant Assignment
[stock_quant_reservation_info](stock_quant_reservation_info/) | 14.0.1.0.7 |  | Allows to see the reserved info of Products
[stock_quant_reservation_info_mrp](stock_quant_reservation_info_mrp/) | 14.0.1.1.1 |  | Allows to see the manufacturing order related to the reserved info of Products
[stock_quant_view_reservation](stock_quant_view_reservation/) | 14.0.1.0.1 |  | Allows to see details of reservations on a quant
[stock_removal_location_by_priority](stock_removal_location_by_priority/) | 14.0.1.0.0 |  | Establish a removal priority on stock locations.
[stock_request](stock_request/) | 14.0.1.9.0 |  | Internal request for stock
[stock_request_analytic](stock_request_analytic/) | 14.0.1.1.0 |  | Internal request for stock
[stock_request_cancel_confirm](stock_request_cancel_confirm/) | 14.0.1.0.1 | <a href='https://github.com/kittiu'><img src='https://github.com/kittiu.png' width='32' height='32' style='border-radius:50%;' alt='kittiu'/></a> | Stock Request Cancel Confirm
[stock_request_direction](stock_request_direction/) | 14.0.1.0.1 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | From or to your warehouse?
[stock_request_kanban](stock_request_kanban/) | 14.0.1.3.0 |  | Adds a stock request order, and takes stock requests as lines
[stock_request_mrp](stock_request_mrp/) | 14.0.1.2.0 |  | Manufacturing request for stock
[stock_request_partner](stock_request_partner/) | 14.0.1.0.1 |  | Allow to define partner in Stock Request
[stock_request_picking_type](stock_request_picking_type/) | 14.0.1.1.0 | <a href='https://github.com/max3903'><img src='https://github.com/max3903.png' width='32' height='32' style='border-radius:50%;' alt='max3903'/></a> | Add Stock Requests to the Inventory App
[stock_request_purchase](stock_request_purchase/) | 14.0.1.2.2 |  | Internal request for stock
[stock_request_sequence_option](stock_request_sequence_option/) | 14.0.1.0.0 | <a href='https://github.com/ps-tubtim'><img src='https://github.com/ps-tubtim.png' width='32' height='32' style='border-radius:50%;' alt='ps-tubtim'/></a> | Manage sequence options for stock request
[stock_request_submit](stock_request_submit/) | 14.0.1.3.0 |  | Add submit state on Stock Requests
[stock_request_tier_validation](stock_request_tier_validation/) | 14.0.1.0.1 |  | Extends the functionality of Stock Requests to support a tier validation process.
[stock_reserve](stock_reserve/) | 14.0.2.1.2 |  | Stock reservations on products
[stock_reserve_rule](stock_reserve_rule/) | 14.0.1.3.1 |  | Configure reservation rules by location
[stock_route_mto](stock_route_mto/) | 14.0.1.0.0 |  | Allows to identify MTO routes through a checkbox and availability to filter them.
[stock_search_supplierinfo_code](stock_search_supplierinfo_code/) | 14.0.1.0.0 |  | Allows to search for picking from supplierinfo code
[stock_secondary_unit](stock_secondary_unit/) | 14.0.1.0.1 |  | Get product quantities in a secondary unit
[stock_vertical_lift](stock_vertical_lift/) | 14.0.1.3.1 |  | Provides the core for integration with Vertical Lifts
[stock_vertical_lift_empty_tray_check](stock_vertical_lift_empty_tray_check/) | 14.0.1.0.2 |  | Checks if the tray is actually empty.
[stock_vertical_lift_kardex](stock_vertical_lift_kardex/) | 14.0.1.1.0 |  | Integrate with Kardex Remstar Vertical Lifts
[stock_vertical_lift_packaging_type](stock_vertical_lift_packaging_type/) | 14.0.1.0.0 |  | Provides integration with Vertical Lifts and packaging types
[stock_vertical_lift_qty_by_packaging](stock_vertical_lift_qty_by_packaging/) | 14.0.1.0.1 |  | Glue module for `stock_product_qty_by_packaging` and `stock_vertical_lift`.
[stock_vertical_lift_server_env](stock_vertical_lift_server_env/) | 14.0.1.0.0 |  | Server Environment layer for Vertical Lift
[stock_vertical_lift_storage_type](stock_vertical_lift_storage_type/) | 14.0.1.1.0 |  | Compatibility layer for storage types on vertical lifts
[stock_warehouse_calendar](stock_warehouse_calendar/) | 14.0.1.0.1 | <a href='https://github.com/JordiBForgeFlow'><img src='https://github.com/JordiBForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='JordiBForgeFlow'/></a> | Adds a calendar to the Warehouse
[stock_warehouse_calendar_orderpoint](stock_warehouse_calendar_orderpoint/) | 14.0.1.1.0 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Adds a calendar to the Warehouse for reordering rules

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/stock-logistics-workflow


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# stock-logistics-workflow
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/stock-logistics-workflow&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/stock-logistics-workflow/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-workflow/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/stock-logistics-workflow/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/stock-logistics-workflow/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/stock-logistics-workflow/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/stock-logistics-workflow)
[![Translation Status](https://translation.odoo-community.org/widgets/stock-logistics-workflow-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/stock-logistics-workflow-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

Odoo Stock, Workflow and Organization

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[delivery_package_default_shipping_weight](delivery_package_default_shipping_weight/) | 14.0.1.0.1 |  | Set default package shipping weight according to packaging
[delivery_procurement_group_carrier](delivery_procurement_group_carrier/) | 14.0.1.3.2 |  | Delivery Procurement Group Carrier
[delivery_total_weight_from_packaging](delivery_total_weight_from_packaging/) | 14.0.1.0.1 |  | Include packaging weight on move, transfer and package.
[procurement_auto_create_group_carrier](procurement_auto_create_group_carrier/) | 14.0.1.1.1 |  | Procurement Auto Create Group Carrier
[product_cost_price_avco_sync](product_cost_price_avco_sync/) | 14.0.1.0.1 | <a href='https://github.com/carlosdauden'><img src='https://github.com/carlosdauden.png' width='32' height='32' style='border-radius:50%;' alt='carlosdauden'/></a> <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Set product cost price from updated moves
[product_expiry_simple](product_expiry_simple/) | 14.0.1.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Simpler and better alternative to the official product_expiry module
[product_supplierinfo_for_customer_picking](product_supplierinfo_for_customer_picking/) | 14.0.1.4.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> <a href='https://github.com/PicchiSeba'><img src='https://github.com/PicchiSeba.png' width='32' height='32' style='border-radius:50%;' alt='PicchiSeba'/></a> | This module makes the product customer code visible in the stock moves of a picking.
[product_supplierinfo_picking](product_supplierinfo_picking/) | 14.0.1.0.0 |  | This module makes the product supplier code visible in the stock moves of a picking.
[purchase_stock_picking_invoice_link](purchase_stock_picking_invoice_link/) | 14.0.1.1.0 |  | Adds link between purchases, pickings and invoices
[sale_line_returned_qty](sale_line_returned_qty/) | 14.0.1.0.0 |  | Track returned quantity of sale order lines.
[sale_line_returned_qty_mrp](sale_line_returned_qty_mrp/) | 14.0.1.0.1 |  | Track returned quantity of sale order lines for BoM products.
[sale_order_global_stock_route](sale_order_global_stock_route/) | 14.0.1.0.1 |  | Add the possibility to choose one warehouse path for an order
[sale_planned_consumed_date](sale_planned_consumed_date/) | 14.0.0.1.0 |  | Sale planned consumed date
[sale_purchase_stock_line_note](sale_purchase_stock_line_note/) | 14.0.1.1.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Propagate sale line note to stock move and purchase
[sale_stock_mto_as_mts_orderpoint](sale_stock_mto_as_mts_orderpoint/) | 14.0.1.1.1 |  | Materialize need from MTO route through orderpoint
[stock_account_product_run_fifo_hook](stock_account_product_run_fifo_hook/) | 14.0.1.0.1 |  | Add more flexibility in the run fifo method.
[stock_auto_move](stock_auto_move/) | 14.0.1.0.0 |  | Automatic Move Processing
[stock_dangerous_goods](stock_dangerous_goods/) | 14.0.1.0.0 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Adds utility fields to manage dangerous goods
[stock_delivery_note](stock_delivery_note/) | 14.0.1.0.1 |  | This module allows to fill in a delivery note that will be displayed on delivery report
[stock_landed_costs_delivery](stock_landed_costs_delivery/) | 14.0.1.0.1 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Stock landed costs delivery
[stock_landed_costs_mrp_subcontracting](stock_landed_costs_mrp_subcontracting/) | 14.0.1.1.0 |  | When using Subcontracting, use the incoming shipment in landed costs
[stock_landed_costs_purchase_auto](stock_landed_costs_purchase_auto/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Stock landed costs purchase auto
[stock_landed_costs_security](stock_landed_costs_security/) | 14.0.1.0.0 | <a href='https://github.com/cesar-tecnativa'><img src='https://github.com/cesar-tecnativa.png' width='32' height='32' style='border-radius:50%;' alt='cesar-tecnativa'/></a> | Stock landed costs security
[stock_lock_lot](stock_lock_lot/) | 14.0.1.0.0 |  | Stock Lock Lot
[stock_lot_on_hand_first](stock_lot_on_hand_first/) | 14.0.1.0.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Allows to display lots on hand first in M2o fields
[stock_lot_product_qty_search](stock_lot_product_qty_search/) | 14.0.1.0.0 | <a href='https://github.com/grindtildeath'><img src='https://github.com/grindtildeath.png' width='32' height='32' style='border-radius:50%;' alt='grindtildeath'/></a> | Allows to search on Quantity field of Lot/Serial Numbers
[stock_lot_production_date](stock_lot_production_date/) | 14.0.1.0.0 |  | Stock Lot Production Date
[stock_lot_scrap](stock_lot_scrap/) | 14.0.1.0.2 |  | This module adds a button in Production Lot/Serial Number view form to Scrap all products contained.
[stock_mass_scrap](stock_mass_scrap/) | 14.0.1.0.1 |  | Add wizard to mass scrap expired products
[stock_move_assign_picking_hook](stock_move_assign_picking_hook/) | 14.0.1.1.2 |  | Stock Move picking assignment hook
[stock_move_backdating](stock_move_backdating/) | 14.0.1.0.2 |  | Stock Move Backdating
[stock_move_change_source_location](stock_move_change_source_location/) | 14.0.1.0.1 |  | This module allows you to change the source location of a stock move from the picking
[stock_move_forced_lot](stock_move_forced_lot/) | 14.0.1.0.0 |  | This module allows you to set a lot_id in a procurement to force the stock move generated to only reserve the selected lot.
[stock_move_free_reservation_reassign](stock_move_free_reservation_reassign/) | 14.0.1.0.0 |  | Try to reassign a move when its reservation is removed due to the related quant becoming unavailable
[stock_move_line_auto_fill](stock_move_line_auto_fill/) | 14.0.1.0.0 |  | Stock Move Line auto fill
[stock_move_planned_consumed_date](stock_move_planned_consumed_date/) | 14.0.0.1.1 |  | Stock Move planned consumed date
[stock_move_quick_lot](stock_move_quick_lot/) | 14.0.1.0.0 |  | Set lot name and end date directly on picking operations
[stock_no_negative](stock_no_negative/) | 14.0.1.0.2 |  | Disallow negative stock levels by default
[stock_owner_restriction](stock_owner_restriction/) | 14.0.1.0.2 |  | Do not reserve quantity with assigned owner
[stock_partner_delivery_window](stock_partner_delivery_window/) | 14.0.1.2.2 |  | Define preferred delivery time windows for partners
[stock_picking_auto_create_lot](stock_picking_auto_create_lot/) | 14.0.1.0.1 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Auto create lots for incoming pickings
[stock_picking_auto_create_lot_qty](stock_picking_auto_create_lot_qty/) | 14.0.1.0.0 |  | Auto batch generation by quantity
[stock_picking_auto_create_package](stock_picking_auto_create_package/) | 14.0.1.1.1 |  | Put all move lines in packs on validation.
[stock_picking_back2draft](stock_picking_back2draft/) | 14.0.1.0.0 |  | Reopen cancelled pickings
[stock_picking_backorder_strategy](stock_picking_backorder_strategy/) | 14.0.1.0.0 | <a href='https://github.com/rousseldenis'><img src='https://github.com/rousseldenis.png' width='32' height='32' style='border-radius:50%;' alt='rousseldenis'/></a> <a href='https://github.com/mgosai'><img src='https://github.com/mgosai.png' width='32' height='32' style='border-radius:50%;' alt='mgosai'/></a> | Picking backordering strategies
[stock_picking_batch_extended](stock_picking_batch_extended/) | 14.0.1.0.2 | <a href='https://github.com/gurneyalex'><img src='https://github.com/gurneyalex.png' width='32' height='32' style='border-radius:50%;' alt='gurneyalex'/></a> <a href='https://github.com/carlosdauden'><img src='https://github.com/carlosdauden.png' width='32' height='32' style='border-radius:50%;' alt='carlosdauden'/></a> <a href='https://github.com/i-vyshnevska'><img src='https://github.com/i-vyshnevska.png' width='32' height='32' style='border-radius:50%;' alt='i-vyshnevska'/></a> | Allows manage a lot of pickings in batch
[stock_picking_cancel_reason](stock_picking_cancel_reason/) | 14.0.1.0.1 |  | Stock Picking Cancel Reason
[stock_picking_customer_ref](stock_picking_customer_ref/) | 14.0.1.0.0 |  | This module displays the sale reference/description in the pickings
[stock_picking_default_planned_transfer](stock_picking_default_planned_transfer/) | 14.0.1.0.1 | <a href='https://github.com/Kev-Roche'><img src='https://github.com/Kev-Roche.png' width='32' height='32' style='border-radius:50%;' alt='Kev-Roche'/></a> | Set Planned Transfer as Default from Inventory Views
[stock_picking_filter_lot](stock_picking_filter_lot/) | 14.0.2.0.2 |  | In picking out lots' selection, filter lots based on their location
[stock_picking_group_by_partner_by_carrier](stock_picking_group_by_partner_by_carrier/) | 14.0.1.4.4 |  | Stock Picking: group by partner and carrier
[stock_picking_group_by_partner_by_carrier_by_date](stock_picking_group_by_partner_by_carrier_by_date/) | 14.0.1.0.1 |  | Stock Picking: group by partner and carrier and scheduled date
[stock_picking_import_serial_number](stock_picking_import_serial_number/) | 14.0.1.0.1 | <a href='https://github.com/sergio-teruel'><img src='https://github.com/sergio-teruel.png' width='32' height='32' style='border-radius:50%;' alt='sergio-teruel'/></a> | Import S/N from excel file for incoming pickings
[stock_picking_inter_warehouse](stock_picking_inter_warehouse/) | 14.0.1.2.2 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Stock Picking Inter Warehouse
[stock_picking_invoice_link](stock_picking_invoice_link/) | 14.0.1.2.2 |  | Adds link between pickings and invoices
[stock_picking_line_sequence](stock_picking_line_sequence/) | 14.0.1.0.0 |  | Manages the order of stock moves by displaying its sequence
[stock_picking_mass_action](stock_picking_mass_action/) | 14.0.1.0.2 |  | Stock Picking Mass Action
[stock_picking_partner_note](stock_picking_partner_note/) | 14.0.1.0.2 |  | Add partner notes on picking
[stock_picking_product_link](stock_picking_product_link/) | 14.0.1.0.0 | <a href='https://github.com/robinkeunen'><img src='https://github.com/robinkeunen.png' width='32' height='32' style='border-radius:50%;' alt='robinkeunen'/></a> | Adds a "Product" smart button on stock pickings.
[stock_picking_progress](stock_picking_progress/) | 14.0.1.2.1 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> <a href='https://github.com/JuMiSanAr'><img src='https://github.com/JuMiSanAr.png' width='32' height='32' style='border-radius:50%;' alt='JuMiSanAr'/></a> | Compute the stock.picking progression
[stock_picking_purchase_order_link](stock_picking_purchase_order_link/) | 14.0.1.0.1 |  | Link between picking and purchase order
[stock_picking_putinpack_restriction](stock_picking_putinpack_restriction/) | 14.0.1.0.1 |  | Adds a restriction on transfer type to force or disallow the use of destination package.
[stock_picking_quick](stock_picking_quick/) | 14.0.1.0.5 | <a href='https://github.com/PierrickBrun'><img src='https://github.com/PierrickBrun.png' width='32' height='32' style='border-radius:50%;' alt='PierrickBrun'/></a> <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Quick Stock Picking
[stock_picking_reallocation](stock_picking_reallocation/) | 14.0.1.0.0 |  | Allow to reallocate moves from a picking to several pickings.
[stock_picking_restrict_cancel_printed](stock_picking_restrict_cancel_printed/) | 14.0.1.1.2 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Prevent canceling a stock transfer if printed.
[stock_picking_restrict_cancel_with_orig_move](stock_picking_restrict_cancel_with_orig_move/) | 14.0.1.0.1 |  | Restrict cancellation of dest moves according to origin.
[stock_picking_return_lot](stock_picking_return_lot/) | 14.0.1.0.2 |  | Propagate SN/lots from origin picking to return picking.
[stock_picking_return_show_lot](stock_picking_return_show_lot/) | 14.0.1.0.1 |  | This module allows to show lots in the picking return wizard before " "return picking creation.
[stock_picking_sale_order_link](stock_picking_sale_order_link/) | 14.0.1.0.1 |  | Link between picking and sale order
[stock_picking_send_by_mail](stock_picking_send_by_mail/) | 14.0.1.0.0 |  | Send stock picking by email
[stock_picking_show_backorder](stock_picking_show_backorder/) | 14.0.1.0.0 |  | Provides a new field on stock pickings, allowing to display the corresponding backorders.
[stock_picking_show_return](stock_picking_show_return/) | 14.0.1.0.1 |  | Show returns on stock pickings
[stock_picking_supplier_ref](stock_picking_supplier_ref/) | 14.0.1.1.1 |  | Adds a supplier reference field inside supplier's pickings and allows search for this reference.
[stock_picking_tier_validation](stock_picking_tier_validation/) | 14.0.1.0.1 |  | Extends the functionality of Transfers to support a tier validation process.
[stock_picking_warn_message](stock_picking_warn_message/) | 14.0.2.0.0 |  | Add a popup warning on picking to ensure warning is populated
[stock_production_lot_active](stock_production_lot_active/) | 14.0.1.0.1 | <a href='https://github.com/ThomasBinsfeld'><img src='https://github.com/ThomasBinsfeld.png' width='32' height='32' style='border-radius:50%;' alt='ThomasBinsfeld'/></a> | Allow to archive/unarchive a lot.
[stock_push_delay](stock_push_delay/) | 14.0.1.0.1 |  | Manual evaluation of Push rules
[stock_putaway_by_route](stock_putaway_by_route/) | 14.0.1.1.1 |  | Add a match by route on putaway, after product and categories
[stock_putaway_hook](stock_putaway_hook/) | 14.0.1.0.0 |  | Add hooks allowing modules to add more putaway strategies
[stock_quant_package_dimension](stock_quant_package_dimension/) | 14.0.2.2.0 |  | Use dimensions on packages
[stock_quant_package_dimension_total_weight_from_packaging](stock_quant_package_dimension_total_weight_from_packaging/) | 14.0.1.1.0 |  | Estimated weight of a package
[stock_quant_package_product_packaging](stock_quant_package_product_packaging/) | 14.0.1.1.0 |  | Use product packagings on packages
[stock_restrict_by_planned_consumed_date](stock_restrict_by_planned_consumed_date/) | 14.0.1.0.0 |  | Stock restrict by planned consumed date
[stock_restrict_expiration_date](stock_restrict_expiration_date/) | 14.0.1.3.1 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Add concept of restrict lot on stock move based on specific expiration date
[stock_restrict_lot](stock_restrict_lot/) | 14.0.1.4.1 | <a href='https://github.com/florian-dacosta'><img src='https://github.com/florian-dacosta.png' width='32' height='32' style='border-radius:50%;' alt='florian-dacosta'/></a> | Base module that add back the concept of restrict lot on stock move
[stock_restrict_lot_update](stock_restrict_lot_update/) | 14.0.1.0.0 | <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | Only apply lot restriction on products in a domain
[stock_return_request](stock_return_request/) | 14.0.1.0.4 |  | Stock Return Request
[stock_scheduler_assignation_horizon](stock_scheduler_assignation_horizon/) | 14.0.1.1.0 |  | Set a timeframe limit to the delivery scheduler
[stock_split_picking](stock_split_picking/) | 14.0.1.1.2 |  | Split a picking in two not transferred pickings
[stock_split_picking_kit](stock_split_picking_kit/) | 14.0.1.0.1 |  | Split a picking by a number of kits.
[stock_valuation_layer_by_category](stock_valuation_layer_by_category/) | 14.0.1.0.0 |  | Display stock valuation layer by category
[stock_valuation_layer_usage](stock_valuation_layer_usage/) | 14.0.1.0.1 |  | Trace where has the stock valuation been used in, including the quantities taken.
[stock_valuation_no_developer_mode](stock_valuation_no_developer_mode/) | 14.0.1.0.1 |  | Stock valuation layer no developer mode

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/storage


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/storage&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/storage.svg?branch=14.0)](https://travis-ci.com/OCA/storage)
[![codecov](https://codecov.io/gh/OCA/storage/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/storage)
[![Translation Status](https://translation.odoo-community.org/widgets/storage-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/storage-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# storage

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[attachment_db_by_checksum](attachment_db_by_checksum/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Allow to identify database attachments through their hash, avoiding duplicates
[storage_backend](storage_backend/) | 14.0.2.0.6 |  | Implement the concept of Storage with amazon S3, sftp...
[storage_backend_ftp](storage_backend_ftp/) | 14.0.1.1.0 |  | Implement FTP Storage
[storage_backend_s3](storage_backend_s3/) | 14.0.2.1.0 |  | Implement amazon S3 Storage
[storage_backend_sftp](storage_backend_sftp/) | 14.0.2.0.3 |  | Implement SFTP Storage
[storage_file](storage_file/) | 14.0.2.4.1 |  | Storage file in storage backend
[storage_image](storage_image/) | 14.0.2.3.1 |  | Store image and resized image in a storage backend
[storage_image_backend_migration](storage_image_backend_migration/) | 14.0.1.0.0 |  | Migrate src backend to destination backend
[storage_image_import](storage_image_import/) | 14.0.1.2.0 |  | Add the possibility to import image for csv base on url
[storage_image_product](storage_image_product/) | 14.0.3.5.2 |  | Link images to products and categories
[storage_image_product_brand](storage_image_product_brand/) | 14.0.2.0.0 |  | Link images to product brands
[storage_image_product_brand_import](storage_image_product_brand_import/) | 14.0.1.0.1 |  | Helper for importing image for csv base on url
[storage_image_product_import](storage_image_product_import/) | 14.0.1.0.0 |  | Helper for importing image for csv base on url
[storage_image_product_pos](storage_image_product_pos/) | 14.0.1.1.0 | <a href='https://github.com/hparfr'><img src='https://github.com/hparfr.png' width='32' height='32' style='border-radius:50%;' alt='hparfr'/></a> <a href='https://github.com/pierrickbrun'><img src='https://github.com/pierrickbrun.png' width='32' height='32' style='border-radius:50%;' alt='pierrickbrun'/></a> | Link images to products and categories inside POS
[storage_import_image_advanced](storage_import_image_advanced/) | 14.0.1.0.4 |  | Import product images using CSV
[storage_media](storage_media/) | 14.0.2.2.0 |  | Give the posibility to store media data in Odoo
[storage_media_product](storage_media_product/) | 14.0.2.3.0 |  | Link media to products and categories
[storage_thumbnail](storage_thumbnail/) | 14.0.2.4.3 |  | Abstract module that add the possibility to have thumbnail


Unported addons
---------------
addon | version | maintainers | summary
--- | --- | --- | ---
[storage_image_category_pos](storage_image_category_pos/) | 10.0.1.0.0 (unported) |  | Add image handling to product category and use it for POS

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [LGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/survey


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/survey&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/survey/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/survey/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/survey/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/survey/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/survey/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/survey)
[![Translation Status](https://translation.odoo-community.org/widgets/survey-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/survey-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# OCA Survey Management Addons for Odoo

This project aims to deal with modules related to survey management.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[survey_conditional_question](survey_conditional_question/) | 14.0.1.0.0 |  | Survey Conditional Questions
[survey_description](survey_description/) | 14.0.1.0.0 | <a href='https://github.com/remi-filament'><img src='https://github.com/remi-filament.png' width='32' height='32' style='border-radius:50%;' alt='remi-filament'/></a> | Displays description and thank you fields for survey, page and question.
[survey_multiple_choice_max_answer](survey_multiple_choice_max_answer/) | 14.0.1.0.0 |  | This module adds the possibility to limit the number of answers for a multiple choice question.
[survey_question_type_binary](survey_question_type_binary/) | 14.0.1.0.0 |  | This module add binary field as question type for survey page
[survey_question_type_five_star](survey_question_type_five_star/) | 14.0.1.0.1 |  | This module add five stars rating as question type for survey page
[survey_question_type_nps](survey_question_type_nps/) | 14.0.1.0.0 |  | This module add nps rating as question type for survey page
[survey_text_question_validation_length](survey_text_question_validation_length/) | 14.0.1.0.0 |  | Define a minimum and a maximum text length for text box questions.
[survey_xlsx](survey_xlsx/) | 14.0.1.0.0 |  | XLSX Report to show the survey results

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/timesheet


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/timesheet&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/timesheet/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/timesheet/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/timesheet/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/timesheet/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/timesheet/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/timesheet)
[![Translation Status](https://translation.odoo-community.org/widgets/timesheet-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/timesheet-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# timesheet

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[crm_timesheet](crm_timesheet/) | 14.0.1.0.0 |  | CRM Timesheet
[hr_employee_product](hr_employee_product/) | 14.0.1.0.0 |  | Product is an employee
[hr_timesheet_activity_begin_end](hr_timesheet_activity_begin_end/) | 14.0.1.0.2 |  | Timesheet Activities - Begin/End Hours
[hr_timesheet_analysis](hr_timesheet_analysis/) | 14.0.1.0.0 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Analyze tracked time in Graph views
[hr_timesheet_employee_analytic_tag](hr_timesheet_employee_analytic_tag/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Hr Timesheet Employee Analytic Tag
[hr_timesheet_portal](hr_timesheet_portal/) | 14.0.1.0.0 |  | Fill in timesheets via the portal
[hr_timesheet_predefined_description](hr_timesheet_predefined_description/) | 14.0.1.0.0 | <a href='https://github.com/juanjosesegui-tecnativa'><img src='https://github.com/juanjosesegui-tecnativa.png' width='32' height='32' style='border-radius:50%;' alt='juanjosesegui-tecnativa'/></a> | Predefined descriptions for timesheet entries
[hr_timesheet_purchase_order](hr_timesheet_purchase_order/) | 14.0.1.1.0 | <a href='https://github.com/dessanhemrayev'><img src='https://github.com/dessanhemrayev.png' width='32' height='32' style='border-radius:50%;' alt='dessanhemrayev'/></a> <a href='https://github.com/aleuffre'><img src='https://github.com/aleuffre.png' width='32' height='32' style='border-radius:50%;' alt='aleuffre'/></a> <a href='https://github.com/renda-dev'><img src='https://github.com/renda-dev.png' width='32' height='32' style='border-radius:50%;' alt='renda-dev'/></a> | HR Timesheet Purchase Order
[hr_timesheet_report](hr_timesheet_report/) | 14.0.1.0.1 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | Generate Timesheet Report from Task Logs
[hr_timesheet_report_milestone](hr_timesheet_report_milestone/) | 14.0.1.0.0 |  | Extend Timesheet by adding Milestone
[hr_timesheet_sheet](hr_timesheet_sheet/) | 14.0.1.4.3 |  | Timesheet Sheets, Activities
[hr_timesheet_sheet_activity](hr_timesheet_sheet_activity/) | 14.0.1.0.0 |  | Automatic activities related to submission and review of timesheet sheets
[hr_timesheet_sheet_attendance](hr_timesheet_sheet_attendance/) | 14.0.1.0.0 |  | HR Timesheet Sheet Attendance
[hr_timesheet_sheet_autodraft](hr_timesheet_sheet_autodraft/) | 14.0.1.0.0 |  | Automatically draft a Timesheet Sheet for every time entry that does not have a relevant Timesheet Sheet existing.
[hr_timesheet_sheet_no_create](hr_timesheet_sheet_no_create/) | 14.0.1.0.0 |  | Avoid creation of projects and tasks in timesheet sheet lines
[hr_timesheet_sheet_period](hr_timesheet_sheet_period/) | 14.0.1.0.0 |  | HR Timesheet Sheet based on Payroll Period
[hr_timesheet_sheet_policy_department_manager](hr_timesheet_sheet_policy_department_manager/) | 14.0.1.0.0 |  | Allows setting Department Manager as Reviewer
[hr_timesheet_sheet_policy_project_manager](hr_timesheet_sheet_policy_project_manager/) | 14.0.1.0.0 |  | Allows setting Project Manager as Reviewer
[hr_timesheet_task_domain](hr_timesheet_task_domain/) | 14.0.1.0.0 |  | Limit task selection to tasks on currently-selected project
[hr_timesheet_task_required](hr_timesheet_task_required/) | 14.0.1.0.0 |  | Set task on timesheet as a mandatory field
[hr_timesheet_task_stage](hr_timesheet_task_stage/) | 14.0.1.1.0 |  | Open/Close task from corresponding Task Log entry
[hr_timesheet_time_restriction](hr_timesheet_time_restriction/) | 14.0.1.0.1 |  | Restrictions on the creation of time sheets for past dates
[hr_timesheet_time_type](hr_timesheet_time_type/) | 14.0.1.0.1 |  | Ability to add time type in timesheet lines.
[hr_utilization_analysis](hr_utilization_analysis/) | 14.0.2.0.1 | <a href='https://github.com/alexey-pelykh'><img src='https://github.com/alexey-pelykh.png' width='32' height='32' style='border-radius:50%;' alt='alexey-pelykh'/></a> | View Utilization Analysis from Task Logs.
[hr_utilization_report](hr_utilization_report/) | 14.0.1.0.3 |  | Generate Utilization Report from Task Logs
[project_task_stage_allow_timesheet](project_task_stage_allow_timesheet/) | 14.0.1.0.0 |  | Allows to tell that a task stage is opened for timesheets.
[sale_timesheet_budget](sale_timesheet_budget/) | 14.0.1.0.0 | <a href='https://github.com/victoralmau'><img src='https://github.com/victoralmau.png' width='32' height='32' style='border-radius:50%;' alt='victoralmau'/></a> | Sale timesheet budget
[sale_timesheet_line_exclude](sale_timesheet_line_exclude/) | 14.0.1.0.1 |  | Exclude Timesheet Line from Sale Order
[sale_timesheet_order_line_no_update](sale_timesheet_order_line_no_update/) | 14.0.1.1.4 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> | Sale Timesheet Order Line no Update
[sale_timesheet_order_line_sync](sale_timesheet_order_line_sync/) | 14.0.1.0.0 |  | Propagate task order line in not invoiced timesheet lines
[sale_timesheet_rounded](sale_timesheet_rounded/) | 14.0.1.0.1 |  | Round timesheet entries amount based on project settings.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/vertical-abbey


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/vertical-abbey&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/vertical-abbey.svg?branch=14.0)](https://travis-ci.com/OCA/vertical-abbey)
[![codecov](https://codecov.io/gh/OCA/vertical-abbey/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/vertical-abbey)
[![Translation Status](https://translation.odoo-community.org/widgets/vertical-abbey-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/vertical-abbey-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# vertical-abbey

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[donation_mass](donation_mass/) | 14.0.1.2.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Ability to create mass from donation lines
[donation_stay](donation_stay/) | 14.0.3.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Create donations from a stay
[mass](mass/) | 14.0.1.4.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Manage Mass
[stay](stay/) | 14.0.5.1.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Simple management of stays and meals
[stay_api](stay_api/) | 14.0.4.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | REST API for stay module
[stay_report_py3o](stay_report_py3o/) | 14.0.2.0.0 | <a href='https://github.com/alexis-via'><img src='https://github.com/alexis-via.png' width='32' height='32' style='border-radius:50%;' alt='alexis-via'/></a> | Replace Qweb report by Py3o report on stay module

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/vertical-agriculture


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/vertical-agriculture&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/vertical-agriculture/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/vertical-agriculture/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/vertical-agriculture/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/vertical-agriculture/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/vertical-agriculture/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/vertical-agriculture)
[![Translation Status](https://translation.odoo-community.org/widgets/vertical-agriculture-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/vertical-agriculture-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# vertical-agriculture

Module to help in agriculture management

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[animal_medicament](animal_medicament/) | 14.0.1.1.0 | <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Drug posologies definition for animals
[animal_prescription](animal_prescription/) | 14.0.1.0.1 | <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Management of prescriptions for veterinarians
[herd](herd/) | 14.0.1.1.0 | <a href='https://github.com/bealdav'><img src='https://github.com/bealdav.png' width='32' height='32' style='border-radius:50%;' alt='bealdav'/></a> | Animal Herd management

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/vertical-association


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/vertical-association&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/vertical-association/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/vertical-association/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/vertical-association/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/vertical-association/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/vertical-association/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/vertical-association)
[![Translation Status](https://translation.odoo-community.org/widgets/vertical-association-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/vertical-association-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# vertical-association

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[contract_membership_delegated_partner](contract_membership_delegated_partner/) | 14.0.1.0.0 |  | Set delegate membership on the contract
[membership_delegated_partner](membership_delegated_partner/) | 14.0.1.1.1 |  | Delegate membership on a specific partner
[membership_delegated_partner_line](membership_delegated_partner_line/) | 14.0.1.0.0 |  | Adds ability to specify member at invoice line level
[membership_extension](membership_extension/) | 14.0.1.2.0 |  | Improves user experience of membership addon
[membership_initial_fee](membership_initial_fee/) | 14.0.1.0.0 |  | Initial fee for memberships
[membership_prorate](membership_prorate/) | 14.0.1.0.0 |  | Prorate membership fee
[membership_prorate_variable_period](membership_prorate_variable_period/) | 14.0.1.0.0 |  | Prorate membership fee for variable periods
[membership_variable_period](membership_variable_period/) | 14.0.1.0.0 |  | Variable period for memberships
[membership_withdrawal](membership_withdrawal/) | 14.0.1.0.0 |  | Log membership withdrawal reason and date of request
[website_membership_random_order](website_membership_random_order/) | 14.0.1.0.0 | <a href='https://github.com/pedrobaeza'><img src='https://github.com/pedrobaeza.png' width='32' height='32' style='border-radius:50%;' alt='pedrobaeza'/></a> | Online Members Directory - Random order

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/vertical-construction


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# vertical-construction
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/vertical-construction&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/vertical-construction/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/vertical-construction/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/vertical-construction/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/vertical-construction/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/vertical-construction/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/vertical-construction)
[![Translation Status](https://translation.odoo-community.org/widgets/vertical-construction-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/vertical-construction-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[bc3_importer](bc3_importer/) | 14.0.1.1.0 |  | BC3 files importer

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/vertical-hotel


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/vertical-hotel&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/vertical-hotel.svg?branch=14.0)](https://travis-ci.com/OCA/vertical-hotel)
[![codecov](https://codecov.io/gh/OCA/vertical-hotel/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/vertical-hotel)
[![Translation Status](https://translation.odoo-community.org/widgets/vertical-hotel-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/vertical-hotel-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# vertical-hotel

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[hotel](hotel/) | 14.0.1.0.0 |  | Hotel Management to Manage Folio and Hotel Configuration
[hotel_housekeeping](hotel_housekeeping/) | 14.0.1.0.0 |  | Manages Housekeeping Activities and its Process
[hotel_reservation](hotel_reservation/) | 14.0.1.0.0 |  | Manages Guest Reservation & displays Reservation Summary
[hotel_restaurant](hotel_restaurant/) | 14.0.1.0.0 |  | Table booking facilities and Managing customers orders
[report_hotel_reservation](report_hotel_reservation/) | 14.0.1.0.0 |  | Hotel Reservation Management - Reporting
[report_hotel_restaurant](report_hotel_restaurant/) | 14.0.1.0.0 |  | Restaurant Management - Reporting

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/vertical-rental


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/vertical-rental&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/vertical-rental/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/vertical-rental/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/vertical-rental/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/vertical-rental/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/vertical-rental/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/vertical-rental)
[![Translation Status](https://translation.odoo-community.org/widgets/vertical-rental-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/vertical-rental-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Vertical Rental

Addons for managing rental operations in Odoo

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[rental_base](rental_base/) | 14.0.1.0.1 |  | Manage Rental of Products
[rental_check_availability](rental_check_availability/) | 14.0.1.0.0 |  | Extends the sale_rental module for checking availabilityof the rented product.
[rental_offday](rental_offday/) | 14.0.1.0.0 |  | Manage off-days in rentals on daily basis
[rental_pricelist](rental_pricelist/) | 14.0.1.0.2 |  | Enables the user to define different rental prices with time uom (Month, Day and Hour).
[rental_pricelist_interval](rental_pricelist_interval/) | 14.0.1.0.0 |  | Enables the user to define different rental prices time uom (Month, Day and Hour).
[rental_product_pack](rental_product_pack/) | 14.0.1.0.1 |  | Manage rentals with product packs

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/vertical-travel


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/vertical-travel&target_branch=14.0)
[![Build Status](https://travis-ci.com/OCA/vertical-travel.svg?branch=14.0)](https://travis-ci.com/OCA/vertical-travel)
[![codecov](https://codecov.io/gh/OCA/vertical-travel/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/vertical-travel)
[![Translation Status](https://translation.odoo-community.org/widgets/vertical-travel-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/vertical-travel-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# vertical-travel

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[passport_expiration](passport_expiration/) | 14.0.0.1.0 |  | Adds an expiration date for passports

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/web


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Web addons for Odoo
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/web&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/web/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/web/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/web/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/web/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/web/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/web)
[![Translation Status](https://translation.odoo-community.org/widgets/web-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/web-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

This project aims to deal with modules related to the webclient of Odoo. You'll find modules that:

 - Add facilities to the UI
 - Add widgets
 - Ease the import/export features
 - Generally add clientside functionality

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[support_branding](support_branding/) | 14.0.1.2.0 |  | Adds your branding to an Odoo instance
[web_access_rule_buttons](web_access_rule_buttons/) | 14.0.1.0.1 |  | Disable Edit button if access rules prevent this action
[web_action_conditionable](web_action_conditionable/) | 14.0.1.0.1 |  | web_action_conditionable
[web_advanced_search](web_advanced_search/) | 14.0.1.0.1 |  | Easier and more powerful searching tools
[web_assets_warmup](web_assets_warmup/) | 14.0.1.0.0 |  | Ensure that assets are generated when Odoo starts.
[web_button_visibility](web_button_visibility/) | 14.0.1.1.0 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> | Web Button Visibility
[web_calendar_color_field](web_calendar_color_field/) | 14.0.1.0.0 |  | Calendar Color Field
[web_calendar_slot_duration](web_calendar_slot_duration/) | 14.0.1.0.0 | <a href='https://github.com/Yajo'><img src='https://github.com/Yajo.png' width='32' height='32' style='border-radius:50%;' alt='Yajo'/></a> | Customizable calendar slot durations
[web_company_color](web_company_color/) | 14.0.2.0.0 |  | Web Company Color
[web_copy_confirm](web_copy_confirm/) | 14.0.1.0.0 |  | Show confirmation dialogue before copying records
[web_create_write_confirm](web_create_write_confirm/) | 14.0.1.2.0 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> | Confirm/Alert pop-up before saving
[web_custom_modifier](web_custom_modifier/) | 14.0.2.0.1 |  | Enable easily customizing view modifiers.
[web_decimal_numpad_dot](web_decimal_numpad_dot/) | 14.0.1.0.0 |  | Allows using numpad dot to enter period decimal separator
[web_dialog_size](web_dialog_size/) | 14.0.1.0.0 |  | A module that lets the user expand a dialog box to the full screen width.
[web_disable_export_group](web_disable_export_group/) | 14.0.2.0.0 |  | Web Disable Export Group
[web_domain_field](web_domain_field/) | 14.0.1.0.2 |  | Use computed field as domain
[web_drop_target](web_drop_target/) | 14.0.1.1.2 |  | Allows to drag files into Odoo
[web_edit_user_filter](web_edit_user_filter/) | 14.0.1.0.3 |  | Edit User Filters
[web_environment_ribbon](web_environment_ribbon/) | 14.0.1.0.0 |  | Web Environment Ribbon
[web_field_required_invisible_manager](web_field_required_invisible_manager/) | 14.0.2.4.0 | <a href='https://github.com/ilyasProgrammer'><img src='https://github.com/ilyasProgrammer.png' width='32' height='32' style='border-radius:50%;' alt='ilyasProgrammer'/></a> | Web Field Required Invisible Readonly Managerr
[web_fix_modules_load](web_fix_modules_load/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Fix translations loading from frontend with many modules
[web_group_expand](web_group_expand/) | 14.0.1.0.0 |  | Group Expand Buttons
[web_ir_actions_act_multi](web_ir_actions_act_multi/) | 14.0.1.0.2 |  | Enables triggering of more than one action on ActionManager
[web_ir_actions_act_view_reload](web_ir_actions_act_view_reload/) | 14.0.1.0.2 |  | Enables reload of the current view via ActionManager
[web_ir_actions_act_window_message](web_ir_actions_act_window_message/) | 14.0.1.0.1 |  | Show a message box to users
[web_listview_range_select](web_listview_range_select/) | 14.0.1.0.0 |  | Enables selecting a range of records using the shift key
[web_m2x_options](web_m2x_options/) | 14.0.1.2.0 |  | web_m2x_options
[web_m2x_options_manager](web_m2x_options_manager/) | 14.0.1.4.0 |  | Adds an interface to manage the "Create" and "Create and Edit" options for specific models and fields.
[web_no_bubble](web_no_bubble/) | 14.0.1.1.0 |  | Remove the bubbles from the web interface
[web_notify](web_notify/) | 14.0.1.1.0 |  | Send notification messages to user
[web_notify_channel_message](web_notify_channel_message/) | 14.0.1.1.0 |  | Send an instant notification to channel users when a new message is posted
[web_notify_upgrade](web_notify_upgrade/) | 14.0.1.0.1 |  | Notify active users when a module is installed or updated
[web_pivot_hide_total](web_pivot_hide_total/) | 14.0.1.0.1 |  | This addon adds a new inherited version of pivot view. It intends to hide the last total column when required.
[web_pwa_oca](web_pwa_oca/) | 14.0.1.1.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Make Odoo a PWA
[web_refresher](web_refresher/) | 14.0.2.0.0 |  | Web Refresher
[web_remember_tree_column_width](web_remember_tree_column_width/) | 14.0.1.0.0 | <a href='https://github.com/frahikLV'><img src='https://github.com/frahikLV.png' width='32' height='32' style='border-radius:50%;' alt='frahikLV'/></a> <a href='https://github.com/luisg123v'><img src='https://github.com/luisg123v.png' width='32' height='32' style='border-radius:50%;' alt='luisg123v'/></a> | Remember the tree columns' widths across sessions.
[web_responsive](web_responsive/) | 14.0.1.2.2 | <a href='https://github.com/Yajo'><img src='https://github.com/Yajo.png' width='32' height='32' style='border-radius:50%;' alt='Yajo'/></a> <a href='https://github.com/Tardo'><img src='https://github.com/Tardo.png' width='32' height='32' style='border-radius:50%;' alt='Tardo'/></a> | Responsive web client, community-supported
[web_search_with_and](web_search_with_and/) | 14.0.1.0.1 |  | Use AND conditions on omnibar search
[web_select_all_companies](web_select_all_companies/) | 14.0.1.0.0 |  | Allows you to select all companies in one click.
[web_send_message_popup](web_send_message_popup/) | 14.0.1.0.0 |  | Web Send Message as Popup
[web_sheet_full_width](web_sheet_full_width/) | 14.0.1.0.1 |  | Use the whole available screen width when displaying sheets
[web_switch_context_warning](web_switch_context_warning/) | 14.0.1.1.0 |  | Show a warning if current user, company or database have been switched in another tab or window.
[web_timeline](web_timeline/) | 14.0.2.0.3 | <a href='https://github.com/tarteo'><img src='https://github.com/tarteo.png' width='32' height='32' style='border-radius:50%;' alt='tarteo'/></a> | Interactive visualization chart to show events in time
[web_tooltip_field](web_tooltip_field/) | 14.0.1.0.0 | <a href='https://github.com/cuongnmtm'><img src='https://github.com/cuongnmtm.png' width='32' height='32' style='border-radius:50%;' alt='cuongnmtm'/></a> | Showing a Field ToolTip in Odoo
[web_tree_dynamic_colored_field](web_tree_dynamic_colored_field/) | 14.0.1.0.0 |  | Allows you to dynamically color fields on tree views
[web_tree_image_tooltip](web_tree_image_tooltip/) | 14.0.1.0.0 |  | Show images in tree views via tooltip
[web_tree_many2one_clickable](web_tree_many2one_clickable/) | 14.0.1.0.3 |  | Open the linked resource when clicking on their name
[web_view_calendar_list](web_view_calendar_list/) | 14.0.1.0.0 |  | Show calendars as a List
[web_widget_bokeh_chart](web_widget_bokeh_chart/) | 14.0.2.3.1 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | This widget allows to display charts using Bokeh library.
[web_widget_char_size](web_widget_char_size/) | 14.0.1.0.1 |  | Add size option to Char widget
[web_widget_child_selector](web_widget_child_selector/) | 14.0.1.0.1 |  | Widget used for navigation on hierarchy fields
[web_widget_ckeditor](web_widget_ckeditor/) | 14.0.1.0.2 | <a href='https://github.com/ivantodorovich'><img src='https://github.com/ivantodorovich.png' width='32' height='32' style='border-radius:50%;' alt='ivantodorovich'/></a> | Provides a widget for editing HTML fields using CKEditor
[web_widget_datepicker_fulloptions](web_widget_datepicker_fulloptions/) | 14.0.1.0.0 |  | Web Widget DatePicker Full Options
[web_widget_domain_editor_dialog](web_widget_domain_editor_dialog/) | 14.0.1.0.2 |  | Recovers the Domain Editor Dialog functionality
[web_widget_dropdown_dynamic](web_widget_dropdown_dynamic/) | 14.0.1.0.0 |  | This module adds support for dynamic dropdown widget
[web_widget_image_download](web_widget_image_download/) | 14.0.1.0.0 |  | Allows to download any image from its widget
[web_widget_image_webcam](web_widget_image_webcam/) | 14.0.1.0.1 |  | Allows to take image with WebCam
[web_widget_many2one_simple](web_widget_many2one_simple/) | 14.0.1.0.0 | <a href='https://github.com/Tardo'><img src='https://github.com/Tardo.png' width='32' height='32' style='border-radius:50%;' alt='Tardo'/></a> | Simple many2one widget
[web_widget_mermaid](web_widget_mermaid/) | 14.0.1.0.0 |  | Render mermaid markdown flowcharts
[web_widget_model_viewer](web_widget_model_viewer/) | 14.0.1.0.0 | <a href='https://github.com/eLBati'><img src='https://github.com/eLBati.png' width='32' height='32' style='border-radius:50%;' alt='eLBati'/></a> | Easily display interactive 3D models on the web & in AR
[web_widget_mpld3_chart](web_widget_mpld3_chart/) | 14.0.1.0.0 |  | This widget allows to display charts using MPLD3 library.
[web_widget_numeric_step](web_widget_numeric_step/) | 14.0.1.0.0 |  | Web Widget Numeric Step
[web_widget_one2many_tree_line_duplicate](web_widget_one2many_tree_line_duplicate/) | 14.0.1.0.0 |  | Web Widget One2many Tree Line Duplicate
[web_widget_open_tab](web_widget_open_tab/) | 14.0.1.0.0 |  | Allow to open record from trees on new tab from tree views
[web_widget_plotly_chart](web_widget_plotly_chart/) | 14.0.1.0.0 | <a href='https://github.com/robyf70'><img src='https://github.com/robyf70.png' width='32' height='32' style='border-radius:50%;' alt='robyf70'/></a> | Allow to draw plotly charts.
[web_widget_text_markdown](web_widget_text_markdown/) | 14.0.1.0.0 |  | Widget to text fields that adds markdown support
[web_widget_uom](web_widget_uom/) | 14.0.1.0.0 |  | Allow user to to decide how many decimal places should be displayed for UoM.
[web_widget_url_advanced](web_widget_url_advanced/) | 14.0.1.0.1 |  | This module extends URL widget for displaying anchors with custom labels.
[web_widget_x2many_2d_matrix](web_widget_x2many_2d_matrix/) | 14.0.1.1.1 |  | Show list fields as a matrix

[//]: # (end addons)

## Translation Status
[![Translation status](https://translation.odoo-community.org/widgets/web-12-0/-/multi-auto.svg)](https://translation.odoo-community.org/engage/web-12-0/?utm_source=widget)

<!-- prettier-ignore-end -->

## Licenses
This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/web-api


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/web-api&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/web-api/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/web-api/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/web-api/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/web-api/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/web-api/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/web-api)
[![Translation Status](https://translation.odoo-community.org/widgets/web-api-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/web-api-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# Web API

Collect Odoo modules that help exposing web APIs and/or deal with external web APIs.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[endpoint](endpoint/) | 14.0.2.4.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Provide custom endpoint machinery.
[endpoint_auth_api_key](endpoint_auth_api_key/) | 14.0.1.2.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Provide API key auth for endpoints.
[endpoint_cache](endpoint_cache/) | 14.0.1.2.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Provide basic caching utils for endpoints
[endpoint_cache_preheat](endpoint_cache_preheat/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Provide basic pre-caching features for endpoints
[endpoint_jsonifier](endpoint_jsonifier/) | 14.0.1.1.0 | <a href='https://github.com/SilvioC2C'><img src='https://github.com/SilvioC2C.png' width='32' height='32' style='border-radius:50%;' alt='SilvioC2C'/></a> <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Allow to configure jsonifier parsers on endpoints
[endpoint_route_handler](endpoint_route_handler/) | 14.0.2.1.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Provide mixin and tool to generate custom endpoints on the fly.
[webservice](webservice/) | 14.0.1.5.0 | <a href='https://github.com/etobella'><img src='https://github.com/etobella.png' width='32' height='32' style='border-radius:50%;' alt='etobella'/></a> <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Provide unified way to handle external webservices configuration and calls.

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/web-api-contrib


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/web-api-contrib&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/web-api-contrib/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/web-api-contrib/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/web-api-contrib/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/web-api-contrib/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/web-api-contrib/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/web-api-contrib)
[![Translation Status](https://translation.odoo-community.org/widgets/web-api-contrib-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/web-api-contrib-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# web-api-contrib

web-api-contrib

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[endpoint_product_catalog](endpoint_product_catalog/) | 14.0.1.1.0 | <a href='https://github.com/SilvioC2C'><img src='https://github.com/SilvioC2C.png' width='32' height='32' style='border-radius:50%;' alt='SilvioC2C'/></a> <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Handle endpoints for product catalogs

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/website


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# website
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/website&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/website/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/website/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/website/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/website/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/website/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/website)
[![Translation Status](https://translation.odoo-community.org/widgets/website-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/website-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

TODO: add repo description.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[website_analytics_matomo](website_analytics_matomo/) | 14.0.1.0.0 |  | Track website users using matomo
[website_cookiefirst](website_cookiefirst/) | 14.0.2.0.0 |  | Cookiefirst integration
[website_crm_privacy_policy](website_crm_privacy_policy/) | 14.0.1.0.0 |  | Website CRM privacy policy
[website_crm_quick_answer](website_crm_quick_answer/) | 14.0.1.1.0 |  | Add an automatic answer for contacts asking for info
[website_forum_subscription](website_forum_subscription/) | 14.0.1.0.0 |  | Adds a button to allow subscription from the website
[website_google_analytics_4](website_google_analytics_4/) | 14.0.1.1.0 |  | Google Analytics 4 integration
[website_google_tag_manager](website_google_tag_manager/) | 14.0.1.0.0 |  | Add support for Google Tag Manager
[website_legal_page](website_legal_page/) | 14.0.1.0.0 |  | Website Legal Page
[website_menu_by_user_status](website_menu_by_user_status/) | 14.0.1.0.0 |  | Allow to manage the display of website.menus
[website_no_crawler](website_no_crawler/) | 14.0.1.2.0 |  | Disables robots.txt for indexing by webcrawlers like Google
[website_odoo_debranding](website_odoo_debranding/) | 14.0.1.1.0 |  | Remove Odoo Branding from Website
[website_plausible](website_plausible/) | 14.0.1.0.1 | <a href='https://github.com/LoisRForgeFlow'><img src='https://github.com/LoisRForgeFlow.png' width='32' height='32' style='border-radius:50%;' alt='LoisRForgeFlow'/></a> | Track website users using plausible
[website_require_login](website_require_login/) | 14.0.1.1.1 |  | Website Login Required
[website_snippet_country_dropdown](website_snippet_country_dropdown/) | 14.0.1.0.0 |  | Allow to select country in a dropdown
[website_user_login_redirect_custom](website_user_login_redirect_custom/) | 14.0.1.0.0 |  | Redirect website/portal user to custom URL after login or signup

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/website-cms


[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/website-cms&target_branch=16.0)
[![Pre-commit Status](https://github.com/OCA/website-cms/actions/workflows/pre-commit.yml/badge.svg?branch=16.0)](https://github.com/OCA/website-cms/actions/workflows/pre-commit.yml?query=branch%3A16.0)
[![Build Status](https://github.com/OCA/website-cms/actions/workflows/test.yml/badge.svg?branch=16.0)](https://github.com/OCA/website-cms/actions/workflows/test.yml?query=branch%3A16.0)
[![codecov](https://codecov.io/gh/OCA/website-cms/branch/16.0/graph/badge.svg)](https://codecov.io/gh/OCA/website-cms)
[![Translation Status](https://translation.odoo-community.org/widgets/website-cms-16-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/website-cms-16-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

# website-cms

CMS features for Odoo portal and websites. Ease creation of forms, status message, actions and more.

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[cms_info](cms_info/) | 14.0.1.1.0 |  | A set of basic information needed to expose any kind of record in your CMS.
[cms_status_message](cms_status_message/) | 14.0.1.0.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Basic status messages for your CMS system


Unported addons
---------------
addon | version | maintainers | summary
--- | --- | --- | ---
[cms_form](cms_form/) | 13.0.1.0.1 (unported) |  | Basic content type form

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

## From OCA/wms


[![Support the OCA](https://odoo-community.org/readme-banner-image)](https://odoo-community.org/get-involved?utm_source=repo-readme)

# Warehouse Management System (WMS)
[![Runboat](https://img.shields.io/badge/runboat-Try%20me-875A7B.png)](https://runboat.odoo-community.org/builds?repo=OCA/wms&target_branch=14.0)
[![Pre-commit Status](https://github.com/OCA/wms/actions/workflows/pre-commit.yml/badge.svg?branch=14.0)](https://github.com/OCA/wms/actions/workflows/pre-commit.yml?query=branch%3A14.0)
[![Build Status](https://github.com/OCA/wms/actions/workflows/test.yml/badge.svg?branch=14.0)](https://github.com/OCA/wms/actions/workflows/test.yml?query=branch%3A14.0)
[![codecov](https://codecov.io/gh/OCA/wms/branch/14.0/graph/badge.svg)](https://codecov.io/gh/OCA/wms)
[![Translation Status](https://translation.odoo-community.org/widgets/wms-14-0/-/svg-badge.svg)](https://translation.odoo-community.org/engage/wms-14-0/?utm_source=widget)

<!-- /!\ do not modify above this line -->

WMS modules for Odoo

<!-- /!\ do not modify below this line -->

<!-- prettier-ignore-start -->

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[delivery_carrier_preference](delivery_carrier_preference/) | 14.0.1.1.4 |  | Advanced selection of preferred shipping methods
[delivery_carrier_warehouse](delivery_carrier_warehouse/) | 14.0.1.2.0 |  | Get delivery method used in sales orders from warehouse
[delivery_preference_glue_stock_picking_group](delivery_preference_glue_stock_picking_group/) | 14.0.1.0.0 |  | Fix Delivery preferences module on grouping picking
[internal_stock_quant_package](internal_stock_quant_package/) | 14.0.1.0.0 |  | This module allows to declare internal stock quant package
[sale_stock_available_to_promise_release](sale_stock_available_to_promise_release/) | 14.0.1.2.0 |  | Integration between Sales and Available to Promise Release
[sale_stock_available_to_promise_release_cutoff](sale_stock_available_to_promise_release_cutoff/) | 14.0.1.1.1 |  | Cutoff management with respect to stock availability
[sale_stock_available_to_promise_release_dropshipping](sale_stock_available_to_promise_release_dropshipping/) | 14.0.1.0.0 |  | Glue module between sale_stock_available_to_promise_release and stock_dropshipping
[shopfloor](shopfloor/) | 14.0.4.19.5 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | manage warehouse operations with barcode scanners
[shopfloor_base](shopfloor_base/) | 14.0.2.14.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Core module for creating mobile apps
[shopfloor_base_multicompany](shopfloor_base_multicompany/) | 14.0.1.0.0 |  | Provide multi-company support and validation to Shopfloor applications.
[shopfloor_batch_automatic_creation](shopfloor_batch_automatic_creation/) | 14.0.1.2.1 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Create batch transfers for Cluster Picking
[shopfloor_checkout_package_measurement](shopfloor_checkout_package_measurement/) | 14.0.1.2.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Add a screen on checkout scenario for required package measurements.
[shopfloor_checkout_package_measurement_mobile](shopfloor_checkout_package_measurement_mobile/) | 14.0.1.0.3 |  | Frontend for package measurement on the checkout shopfloor scenario
[shopfloor_checkout_putinpack_restriction](shopfloor_checkout_putinpack_restriction/) | 14.0.1.2.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Shopfloor Checkout Put In Pack Restriction
[shopfloor_checkout_sync](shopfloor_checkout_sync/) | 14.0.1.3.1 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Glue module
[shopfloor_dangerous_goods](shopfloor_dangerous_goods/) | 14.0.1.1.0 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Glue Module Between Shopfloor and Stock Dangerous Goods
[shopfloor_dangerous_goods_mobile](shopfloor_dangerous_goods_mobile/) | 14.0.1.1.1 |  | Glue module between Shopfloor Mobile and Shopfloor Dangerous Goods
[shopfloor_delivery_shipment](shopfloor_delivery_shipment/) | 14.0.1.6.0 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Manage delivery process with shipment advices
[shopfloor_delivery_shipment_mobile](shopfloor_delivery_shipment_mobile/) | 14.0.1.4.0 |  | Frontend for delivery shipment scenario for shopfloor
[shopfloor_example](shopfloor_example/) | 14.0.1.2.0 |  | Show how to customize the Shopfloor app frontend.
[shopfloor_full_location_reservation](shopfloor_full_location_reservation/) | 14.0.1.0.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Adds a configuration to the shopfloor scenario which allows to trigger the stock full location reservation
[shopfloor_location_content_transfer_force_package](shopfloor_location_content_transfer_force_package/) | 14.0.1.1.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Force to select package if location already contains packages.
[shopfloor_manual_product_transfer](shopfloor_manual_product_transfer/) | 14.0.1.5.1 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> | Manage manual product transfers
[shopfloor_manual_product_transfer_mobile](shopfloor_manual_product_transfer_mobile/) | 14.0.1.3.1 |  | Frontend for manual product transfer scenario for Shopfloor
[shopfloor_mobile](shopfloor_mobile/) | 14.0.1.41.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Mobile frontend for WMS Shopfloor app
[shopfloor_mobile_base](shopfloor_mobile_base/) | 14.0.3.21.0 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Mobile frontend for WMS Shopfloor app
[shopfloor_mobile_base_auth_api_key](shopfloor_mobile_base_auth_api_key/) | 14.0.2.1.0 |  | Provides authentication via API key to Shopfloor base mobile app
[shopfloor_mobile_base_auth_user](shopfloor_mobile_base_auth_user/) | 14.0.2.0.1 |  | Provides authentication via standard user login
[shopfloor_packing_info](shopfloor_packing_info/) | 14.0.1.1.0 |  | Allows to predefine packing information messages per partner.
[shopfloor_purchase_base](shopfloor_purchase_base/) | 14.0.1.1.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Module for Shopfloor Purchase Data connection
[shopfloor_reception](shopfloor_reception/) | 14.0.2.12.1 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> <a href='https://github.com/JuMiSanAr'><img src='https://github.com/JuMiSanAr.png' width='32' height='32' style='border-radius:50%;' alt='JuMiSanAr'/></a> | Reception scenario for shopfloor
[shopfloor_reception_mobile](shopfloor_reception_mobile/) | 14.0.0.9.0 | <a href='https://github.com/JuMiSanAr'><img src='https://github.com/JuMiSanAr.png' width='32' height='32' style='border-radius:50%;' alt='JuMiSanAr'/></a> | Scenario for receiving products
[shopfloor_reception_packaging_dimension](shopfloor_reception_packaging_dimension/) | 14.0.1.2.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Collect Packaging Dimension from the Reception scenario
[shopfloor_reception_packaging_dimension_mobile](shopfloor_reception_packaging_dimension_mobile/) | 14.0.1.1.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Frontend for the packaging dimension on reception scenario
[shopfloor_reception_purchase_partner_ref](shopfloor_reception_purchase_partner_ref/) | 14.0.1.1.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Adds the purchase partner ref field to shopfloor reception scenario
[shopfloor_reception_purchase_partner_ref_mobile](shopfloor_reception_purchase_partner_ref_mobile/) | 14.0.1.1.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Adds the purchase partner ref field to shopfloor reception scenario
[shopfloor_reception_refund_return](shopfloor_reception_refund_return/) | 14.0.1.0.0 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Mark created return as to refund
[shopfloor_reception_vendor_packaging](shopfloor_reception_vendor_packaging/) | 14.0.1.0.0 |  | Manage shopfloor reception behavior for vendor packaging
[shopfloor_rest_log](shopfloor_rest_log/) | 14.0.1.2.1 | <a href='https://github.com/simahawk'><img src='https://github.com/simahawk.png' width='32' height='32' style='border-radius:50%;' alt='simahawk'/></a> | Integrate rest_log into Shopfloor app
[shopfloor_single_product_transfer](shopfloor_single_product_transfer/) | 14.0.2.5.0 | <a href='https://github.com/mmequignon'><img src='https://github.com/mmequignon.png' width='32' height='32' style='border-radius:50%;' alt='mmequignon'/></a> | Move an item from one location to another.
[shopfloor_single_product_transfer_force_package](shopfloor_single_product_transfer_force_package/) | 14.0.1.2.0 | <a href='https://github.com/JuMiSanAr'><img src='https://github.com/JuMiSanAr.png' width='32' height='32' style='border-radius:50%;' alt='JuMiSanAr'/></a> | Force to select package if location already contains packages.
[shopfloor_single_product_transfer_mobile](shopfloor_single_product_transfer_mobile/) | 14.0.1.2.0 | <a href='https://github.com/JuMiSanAr'><img src='https://github.com/JuMiSanAr.png' width='32' height='32' style='border-radius:50%;' alt='JuMiSanAr'/></a> | Mobile frontend for single product transfer scenario
[shopfloor_single_product_transfer_unique_order_at_location](shopfloor_single_product_transfer_unique_order_at_location/) | 14.0.1.2.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Prevent to mix sales order on same consolidation location.
[shopfloor_vendor_packaging](shopfloor_vendor_packaging/) | 14.0.1.0.0 |  | Manage shopfloor behavior for vendor packaging
[shopfloor_workstation](shopfloor_workstation/) | 14.0.1.3.1 |  | Manage warehouse workstation with barcode scanners
[shopfloor_workstation_label_printer](shopfloor_workstation_label_printer/) | 14.0.1.1.0 |  | Adds a label printer configuration to the user and shopfloor workstation.
[shopfloor_workstation_mobile](shopfloor_workstation_mobile/) | 14.0.1.0.1 |  | Shopfloor mobile app integration for workstation
[stock_available_to_promise_release](stock_available_to_promise_release/) | 14.0.3.3.2 |  | Release Operations based on available to promise
[stock_available_to_promise_release_dynamic_routing](stock_available_to_promise_release_dynamic_routing/) | 14.0.1.1.0 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Glue between moves release and dynamic routing
[stock_available_to_promise_release_exclude_location](stock_available_to_promise_release_exclude_location/) | 14.0.1.0.0 |  | Exclude locations from available stock
[stock_available_to_promise_release_shipment_advice](stock_available_to_promise_release_shipment_advice/) | 14.0.1.0.0 |  | Glue module between release of operations and shipment advice
[stock_checkout_sync](stock_checkout_sync/) | 14.0.1.1.0 |  | Sync location for Checkout operations
[stock_dynamic_routing](stock_dynamic_routing/) | 14.0.1.1.2 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Dynamic routing of stock moves
[stock_dynamic_routing_checkout_sync](stock_dynamic_routing_checkout_sync/) | 14.0.1.0.0 |  | Glue module for tests when dynamic routing and checkout sync are used
[stock_dynamic_routing_reserve_rule](stock_dynamic_routing_reserve_rule/) | 14.0.1.0.1 |  | Glue module between dynamic routing and reservation rules
[stock_full_location_reservation](stock_full_location_reservation/) | 14.0.1.0.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Extend reservation to full content of location
[stock_full_location_reservation_on_assign](stock_full_location_reservation_on_assign/) | 14.0.1.0.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Do a automatic full location reservationon picking's action_assign
[stock_move_source_relocate](stock_move_source_relocate/) | 14.0.1.3.1 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Change source location of unavailable moves
[stock_move_source_relocate_dynamic_routing](stock_move_source_relocate_dynamic_routing/) | 14.0.1.1.0 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Glue module
[stock_picking_completion_info](stock_picking_completion_info/) | 14.0.1.1.0 |  | Display on current document completion information according to next operations
[stock_picking_consolidation_priority](stock_picking_consolidation_priority/) | 14.0.1.1.0 |  | Raise priority of all transfers for a chain when started
[stock_picking_type_shipping_policy](stock_picking_type_shipping_policy/) | 14.0.1.1.0 |  | Define different shipping policies according to picking type
[stock_picking_type_shipping_policy_group_by](stock_picking_type_shipping_policy_group_by/) | 14.0.1.0.0 |  | Glue module for Picking Type Shipping Policy and Group Transfers by Partner and Carrier
[stock_reception_screen](stock_reception_screen/) | 14.0.1.1.0 |  | Dedicated screen to receive/scan goods.
[stock_reception_screen_measuring_device](stock_reception_screen_measuring_device/) | 14.0.2.0.0 | <a href='https://github.com/gurneyalex'><img src='https://github.com/gurneyalex.png' width='32' height='32' style='border-radius:50%;' alt='gurneyalex'/></a> | Allow to use a measuring device from a reception screen.for packaging measurement
[stock_reception_screen_qty_by_packaging](stock_reception_screen_qty_by_packaging/) | 14.0.1.1.0 |  | Glue module for `stock_product_qty_by_packaging` and `stock_vertical_lift`.
[stock_release_channel](stock_release_channel/) | 14.0.2.3.1 | <a href='https://github.com/sebalix'><img src='https://github.com/sebalix.png' width='32' height='32' style='border-radius:50%;' alt='sebalix'/></a> <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Manage workload in WMS with release channels
[stock_service_level](stock_service_level/) | 14.0.1.0.1 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Manage stock route by service level
[stock_service_level_route](stock_service_level_route/) | 14.0.1.0.0 | <a href='https://github.com/petrus-v'><img src='https://github.com/petrus-v.png' width='32' height='32' style='border-radius:50%;' alt='petrus-v'/></a> | Manage stock rules/routes by service level
[stock_storage_type](stock_storage_type/) | 14.0.1.12.3 | <a href='https://github.com/jbaudoux'><img src='https://github.com/jbaudoux.png' width='32' height='32' style='border-radius:50%;' alt='jbaudoux'/></a> | Manage packages and locations storage types
[stock_storage_type_buffer](stock_storage_type_buffer/) | 14.0.1.3.0 |  | Exclude storage locations from put-away if their buffer is full
[stock_storage_type_putaway_abc](stock_storage_type_putaway_abc/) | 14.0.1.0.0 |  | Advanced storage strategy ABC for WMS
[stock_unique_order_per_location](stock_unique_order_per_location/) | 14.0.1.0.0 | <a href='https://github.com/TDu'><img src='https://github.com/TDu.png' width='32' height='32' style='border-radius:50%;' alt='TDu'/></a> | Prevent to mix sales order on same consolidation location.
[stock_warehouse_flow](stock_warehouse_flow/) | 14.0.2.1.1 |  | Configure routing flow for stock moves
[stock_warehouse_flow_delivery_refresh](stock_warehouse_flow_delivery_refresh/) | 14.0.1.0.0 |  | Allow to refresh delivery flow when carrier changes
[stock_warehouse_flow_product_packaging](stock_warehouse_flow_product_packaging/) | 14.0.2.0.0 | <a href='https://github.com/mt-software-de'><img src='https://github.com/mt-software-de.png' width='32' height='32' style='border-radius:50%;' alt='mt-software-de'/></a> | Configure packaging types on routing flows for stock moves
[stock_warehouse_flow_release](stock_warehouse_flow_release/) | 14.0.2.1.0 |  | Warehouse flows integrated with Operation Release

[//]: # (end addons)

<!-- prettier-ignore-end -->

## Licenses

This repository is licensed under [AGPL-3.0](LICENSE).

However, each module can have a totally different license, as long as they adhere to Odoo Community Association (OCA)
policy. Consult each module's `__manifest__.py` file, which contains a `license` key
that explains its license.

----
OCA, or the [Odoo Community Association](http://odoo-community.org/), is a nonprofit
organization whose mission is to support the collaborative development of Odoo features
and promote its widespread use.


---

