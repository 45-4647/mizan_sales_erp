# -*- coding: utf-8 -*-
{
    'name': 'Mizan Tech - Sales ERP',
    'version': '16.0.1.0.0',
    'summary': 'Custom Sales ERP for Mizan Tech Institute',
    'description': """
        Mizan Tech Institute - Sales ERP System 
        =====================================================
        Custom Sales ERP module built on Odoo 16 for Mizan Tech Institute.

        Features:
        - Custom branded Sales Orders and Quotations
        - CRM Pipeline with AI lead scoring
        - Customer management with institute branding
        - Sales analytics dashboard
        - Custom reports with Mizan Tech header
        - Product catalog management
        - Invoice and payment tracking
    """,
    'author': 'Mizan Tech Institute',
    'website': 'https://github.com/mizantech/mizan-sales-erp',
    'category': 'Sales/Sales',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'sale_management',
        'crm',
        'account',
        'stock',
        'purchase',
        'mail',
        'sales_team',
    ],
    'data': [
        'security/ir.model.access.csv',
        'security/mizan_security.xml',
        'data/mizan_data.xml',
        'views/mizan_sale_views.xml',
        'views/mizan_crm_views.xml',  # CRM form + AI scoring
        'views/mizan_dashboard_views.xml',
        'views/mizan_menu.xml',
        'reports/mizan_sale_report.xml',
        'reports/mizan_sale_report_template.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'mizan_sales/static/src/css/mizan_style.css',
            'mizan_sales/static/src/xml/mizan_dashboard.xml',
            'mizan_sales/static/src/js/mizan_dashboard.js',
        ],
    },
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
    'sequence': 1,
}
