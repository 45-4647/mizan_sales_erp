# -*- coding: utf-8 -*-
from odoo import models, fields, api


class MizanCustomer(models.Model):
    """Extended res.partner with Mizan Tech Institute customer fields."""
    _inherit = 'res.partner'

    customer_type = fields.Selection([
        ('individual', 'Individual Student'),
        ('corporate', 'Corporate Client'),
        ('government', 'Government Institution'),
        ('ngo', 'NGO / Non-Profit'),
    ], string='Customer Type', default='individual')

    enrollment_date = fields.Date(string='First Enrollment Date')
    student_id = fields.Char(string='Student / Client ID')
    program_interest = fields.Many2many(
        'product.category',
        string='Programs of Interest'
    )
    total_purchases = fields.Float(
        string='Total Purchases (ETB)',
        compute='_compute_total_purchases',
        store=True
    )
    customer_rating = fields.Selection([
        ('1', '⭐ 1 Star'),
        ('2', '⭐⭐ 2 Stars'),
        ('3', '⭐⭐⭐ 3 Stars'),
        ('4', '⭐⭐⭐⭐ 4 Stars'),
        ('5', '⭐⭐⭐⭐⭐ 5 Stars'),
    ], string='Customer Rating', default='3')

    notes_mizan = fields.Text(string='Mizan Notes')

    @api.depends('sale_order_ids.amount_total', 'sale_order_ids.state')
    def _compute_total_purchases(self):
        for partner in self:
            confirmed_orders = self.env['sale.order'].search([
                ('partner_id', '=', partner.id),
                ('state', 'in', ['sale', 'done']),
            ])
            partner.total_purchases = sum(confirmed_orders.mapped('amount_total'))
