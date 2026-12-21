# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class MizanDashboardController(http.Controller):

    @http.route('/mizan/dashboard/data', type='json', auth='user')
    def get_dashboard_data(self):
        """Return dashboard metrics as JSON for the frontend."""
        data = request.env['mizan.dashboard'].get_dashboard_data()
        return data

    @http.route('/mizan/sales/summary', type='json', auth='user')
    def get_sales_summary(self):
        """Return a quick sales summary."""
        SaleOrder = request.env['sale.order']
        return {
            'draft': SaleOrder.search_count([('state', '=', 'draft')]),
            'confirmed': SaleOrder.search_count([('state', '=', 'sale')]),
            'done': SaleOrder.search_count([('state', '=', 'done')]),
            'cancelled': SaleOrder.search_count([('state', '=', 'cancel')]),
        }
