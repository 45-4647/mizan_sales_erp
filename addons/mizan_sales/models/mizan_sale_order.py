# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class MizanSaleOrder(models.Model):
    """Extended Sale Order with Mizan Tech Institute branding and extra fields."""
    _inherit = 'sale.order'

    # Mizan custom fields
    mizan_reference = fields.Char(
        string='Mizan Reference',
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )
    institute_branch = fields.Selection([
        ('main', 'Main Campus'),
        ('branch1', 'Branch 1'),
        ('branch2', 'Branch 2'),
        ('online', 'Online'),
    ], string='Branch', default='main', required=True)

    sales_category = fields.Selection([
        ('training', 'Training Program'),
        ('consulting', 'Consulting'),
        ('software', 'Software License'),
        ('support', 'Support Contract'),
        ('other', 'Other'),
    ], string='Sales Category', default='training', required=True)

    ai_lead_score = fields.Integer(
        string='AI Lead Score',
        default=0,
        help='AI-calculated lead score from 0 to 100'
    )
    ai_recommendation = fields.Text(
        string='AI Recommendation',
        readonly=True,
        help='AI-generated sales recommendation'
    )
    priority_level = fields.Selection([
        ('0', 'Normal'),
        ('1', 'High'),
        ('2', 'Very High'),
        ('3', 'Critical'),
    ], string='Priority', default='0')

    notes_internal = fields.Text(string='Internal Notes')

    @api.model
    def create(self, vals):
        if vals.get('mizan_reference', _('New')) == _('New'):
            vals['mizan_reference'] = self.env['ir.sequence'].next_by_code(
                'mizan.sale.order'
            ) or _('New')
        return super().create(vals)

    def action_compute_ai_score(self):
        """Simple AI lead scoring based on order value and customer history."""
        for order in self:
            score = 0
            # Score based on order amount
            if order.amount_total >= 10000:
                score += 40
            elif order.amount_total >= 5000:
                score += 25
            elif order.amount_total >= 1000:
                score += 15

            # Score based on customer order history
            past_orders = self.env['sale.order'].search_count([
                ('partner_id', '=', order.partner_id.id),
                ('state', 'in', ['sale', 'done']),
                ('id', '!=', order.id),
            ])
            if past_orders >= 5:
                score += 30
            elif past_orders >= 2:
                score += 20
            elif past_orders >= 1:
                score += 10

            # Score based on category
            if order.sales_category == 'training':
                score += 20
            elif order.sales_category == 'consulting':
                score += 15
            else:
                score += 10

            order.ai_lead_score = min(score, 100)

            # Generate recommendation
            if order.ai_lead_score >= 70:
                order.ai_recommendation = (
                    '✅ HIGH PRIORITY: Strong lead. Recommend immediate follow-up. '
                    'Customer has good history and high order value. '
                    'Consider offering a loyalty discount to close the deal.'
                )
            elif order.ai_lead_score >= 40:
                order.ai_recommendation = (
                    '⚠️ MEDIUM PRIORITY: Moderate lead. '
                    'Follow up within 48 hours. '
                    'Consider sending a product demo or case study.'
                )
            else:
                order.ai_recommendation = (
                    '📋 LOW PRIORITY: New or low-value lead. '
                    'Add to nurture campaign. '
                    'Send introductory materials about Mizan Tech Institute programs.'
                )

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('AI Score Computed'),
                'message': _('Lead score has been calculated successfully.'),
                'sticky': False,
                'type': 'success',
            },
        }

    @api.constrains('ai_lead_score')
    def _check_ai_score(self):
        for record in self:
            if not (0 <= record.ai_lead_score <= 100):
                raise ValidationError(_('AI Lead Score must be between 0 and 100.'))
