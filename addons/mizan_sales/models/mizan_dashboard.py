# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import date, timedelta


class MizanDashboard(models.Model):
    """Sales Dashboard model for Mizan Tech Institute."""
    _name = 'mizan.dashboard'
    _description = 'Mizan Tech Sales Dashboard'

    name = fields.Char(string='Dashboard Name', default='Mizan Sales Dashboard')

    @api.model
    def get_dashboard_data(self):
        """Return key metrics for the dashboard."""
        today = date.today()
        month_start = today.replace(day=1)
        last_month_start = (month_start - timedelta(days=1)).replace(day=1)

        SaleOrder = self.env['sale.order']
        CrmLead = self.env['crm.lead']

        # This month sales
        this_month_orders = SaleOrder.search([
            ('state', 'in', ['sale', 'done']),
            ('date_order', '>=', str(month_start)),
        ])
        this_month_revenue = sum(this_month_orders.mapped('amount_total'))

        # Last month sales
        last_month_orders = SaleOrder.search([
            ('state', 'in', ['sale', 'done']),
            ('date_order', '>=', str(last_month_start)),
            ('date_order', '<', str(month_start)),
        ])
        last_month_revenue = sum(last_month_orders.mapped('amount_total'))

        # Growth
        if last_month_revenue > 0:
            growth = ((this_month_revenue - last_month_revenue) / last_month_revenue) * 100
        else:
            growth = 100.0

        # Pipeline
        hot_leads = CrmLead.search_count([
            ('active', '=', True),
            ('probability', '>=', 60),
            ('stage_id.is_won', '=', False),
        ])
        total_leads = CrmLead.search_count([('active', '=', True)])

        # Pending quotations
        pending_quotes = SaleOrder.search_count([('state', '=', 'draft')])

        # Top 5 customers this month
        top_customers = []
        for order in this_month_orders:
            existing = next(
                (c for c in top_customers if c['id'] == order.partner_id.id), None
            )
            if existing:
                existing['total'] += order.amount_total
            else:
                top_customers.append({
                    'id': order.partner_id.id,
                    'name': order.partner_id.name,
                    'total': order.amount_total,
                })
        top_customers = sorted(top_customers, key=lambda x: x['total'], reverse=True)[:5]

        return {
            'this_month_revenue': this_month_revenue,
            'last_month_revenue': last_month_revenue,
            'growth_percent': round(growth, 1),
            'total_orders_this_month': len(this_month_orders),
            'hot_leads': hot_leads,
            'total_leads': total_leads,
            'pending_quotes': pending_quotes,
            'top_customers': top_customers,
        }
