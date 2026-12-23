# -*- coding: utf-8 -*-
# ============================================================
# __manifest__.py — MODULE DECLARATION FILE
# ============================================================
# Every Odoo module MUST have this file.
# It tells Odoo:
#   1. What this module is called
#   2. Which other modules it depends on
#   3. Which files to load (views, security, data)
#   4. Who made it and what version it is
#
# Odoo reads this file FIRST when installing the module.
# Think of it like a "package.json" in Node.js or
# "setup.py" in Python packages.
# ============================================================

{
    # ── Basic Information ──────────────────────────────────
    'name': 'Mizan Tech - Sales ERP',
    # The name shown in the Odoo Apps list

    'version': '16.0.1.0.0',
    # Format: odoo_version.major.minor.patch.revision
    # 16.0 = works on Odoo 16
    # 1.0.0 = our version 1

    'summary': 'Custom Sales ERP for Mizan Tech Institute',
    # Short one-line description shown under the app name

    'description': """
        Mizan Tech Institute - Sales ERP System
        ========================================
        Custom Sales ERP module built on Odoo 16.
        Extends standard Sales, CRM, and Accounting
        with Mizan Institute specific features.
    """,
    # Long description shown in the Apps detail page

    'author': 'Mizan Tech Institute',
    # Who built this module

    'website': 'https://github.com/mizantech/mizan-sales-erp',
    # Link to the project

    'category': 'Sales/Sales',
    # Which category in Apps list this appears under
    # Format: 'MainCategory/SubCategory'

    'license': 'LGPL-3',
    # Open source license — allows free use and modification

    # ── Dependencies ──────────────────────────────────────
    # These are OTHER Odoo modules that must be installed FIRST
    # Our module "inherits" (extends) all of these
    'depends': [
        'base',
        # base = the core Odoo module
        # provides: res.partner (contacts), res.company,
        # ir.model, ir.ui.view, ir.sequence, etc.

        'sale_management',
        # sale_management = Full Sales module
        # provides: sale.order (quotations/orders),
        # sale.order.line (product lines), pricelist, etc.

        'crm',
        # crm = Customer Relationship Management
        # provides: crm.lead (leads/opportunities),
        # crm.stage (pipeline stages), crm.team

        'account',
        # account = Basic Accounting/Invoicing
        # provides: account.move (invoices),
        # account.journal, account.account (chart of accounts)

        'stock',
        # stock = Inventory Management
        # provides: stock.picking (deliveries),
        # stock.move, stock.quant (quantities)

        'purchase',
        # purchase = Purchase Orders
        # provides: purchase.order, purchase.order.line

        'mail',
        # mail = Messaging/Chatter
        # provides: mail.thread (the chat box on forms),
        # mail.activity (scheduled activities)

        'sales_team',
        # sales_team = Sales Teams management
        # provides: crm.team, sales groups/permissions
    ],

    # ── Data Files ────────────────────────────────────────
    # These files are loaded IN ORDER when module installs.
    # ORDER MATTERS — security must load before views!
    'data': [
        # 1. SECURITY FIRST — always load security before anything else
        'security/ir.model.access.csv',
        # CSV file that defines WHO can do WHAT on each model
        # (read/write/create/delete permissions per user group)

        'security/mizan_security.xml',
        # XML file with row-level security rules
        # e.g. salesperson can only see their own orders

        # 2. DATA — initial records created on install
        'data/mizan_data.xml',
        # Creates the sale order sequence (MTI/SALE/2024/00001)
        # and default sales team

        'data/mizan_demo_data.xml',
        # Sample data: 7 customers, 5 products, 5 CRM leads
        # Loads once on install (noupdate=1)

        # 3. VIEWS — UI definitions (forms, lists, menus)
        'views/mizan_sale_views.xml',
        # Adds "Mizan Tech Info" tab to Sale Order form
        # Adds branch/category columns to order list
        # Adds "Mizan Profile" tab to Customer form

        'views/mizan_crm_views.xml',
        # Adds "AI Scoring" tab to CRM Lead form
        # Adds server action to score all leads

        'views/mizan_dashboard_views.xml',
        # Defines the Dashboard client action
        # (the action that opens the dashboard page)

        'views/mizan_menu.xml',
        # Defines the entire left/top menu structure
        # Hides default Sales and CRM menus
        # Creates "Mizan Sales ERP" as the main app

        # 4. REPORTS — PDF report definitions
        'reports/mizan_sale_report.xml',
        # Registers the PDF report action
        # (makes it appear in Print menu on sale orders)

        'reports/mizan_sale_report_template.xml',
        # The actual HTML/QWeb template for the PDF
        # (the visual layout of the printed document)
    ],

    # ── Frontend Assets ───────────────────────────────────
    # JavaScript and CSS files loaded in the browser
    'assets': {
        'web.assets_backend': [
            # 'web.assets_backend' = loaded in the Odoo backend (admin interface)
            # Files listed here are bundled and sent to the browser

            'mizan_sales/static/src/css/mizan_style.css',
            # Custom CSS: colors, card styles, dashboard layout

            'mizan_sales/static/src/xml/mizan_dashboard.xml',
            # OWL component template (HTML structure of dashboard)
            # Must be loaded BEFORE the JS file

            'mizan_sales/static/src/js/mizan_dashboard.js',
            # OWL JavaScript component (fetches data, renders dashboard)
        ],
    },

    # ── App Settings ──────────────────────────────────────
    'installable': True,
    # True = this module can be installed from the Apps list

    'application': True,
    # True = shows as a main App (with icon) in the home screen
    # False = shows as a technical module only

    'auto_install': False,
    # False = user must manually install it
    # True = installs automatically when dependencies are installed

    'sequence': 1,
    # Lower number = appears first in the Apps list
}
