# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class MizanCrmLead(models.Model):
    """Extended CRM Lead with Mizan Tech Institute AI features."""
    _inherit = 'crm.lead'

    ai_score = fields.Integer(
        string='AI Score',
        default=0,
        help='AI-calculated score: 0=Cold, 1-40=Warm, 41-100=Hot'
    )
    ai_grade = fields.Selection([
        ('cold', '❄️ Cold'),
        ('warm', '🔥 Warm'),
        ('hot', '⚡ Hot'),
    ], string='AI Grade', compute='_compute_ai_grade', store=True)

    ai_next_action = fields.Text(
        string='AI Next Action',
        help='AI-suggested next step for this lead'
    )
    institute_program = fields.Selection([
        ('diploma', 'Diploma Program'),
        ('short_course', 'Short Course'),
        ('certification', 'Certification'),
        ('consulting', 'Consulting Service'),
        ('corporate', 'Corporate Training'),
    ], string='Interested Program')

    lead_source_detail = fields.Char(string='Source Detail')
    follow_up_date = fields.Date(string='Follow-up Date')
    is_converted = fields.Boolean(string='Converted to Sale', default=False)

    @api.depends('ai_score')
    def _compute_ai_grade(self):
        for lead in self:
            if lead.ai_score >= 60:
                lead.ai_grade = 'hot'
            elif lead.ai_score >= 25:
                lead.ai_grade = 'warm'
            else:
                lead.ai_grade = 'cold'

    def action_score_lead(self):
        """Score CRM leads using simple AI logic."""
        for lead in self:
            score = 0

            # Score by expected revenue
            if lead.expected_revenue >= 10000:
                score += 30
            elif lead.expected_revenue >= 3000:
                score += 20
            elif lead.expected_revenue >= 500:
                score += 10

            # Score by probability
            score += int((lead.probability or 0) * 0.4)

            # Score by activity count
            activity_count = self.env['mail.activity'].search_count([
                ('res_id', '=', lead.id),
                ('res_model', '=', 'crm.lead'),
            ])
            score += min(activity_count * 5, 20)

            lead.ai_score = min(score, 100)

            # Set next action recommendation
            if lead.ai_grade == 'hot':
                lead.ai_next_action = (
                    '📞 Call within 24 hours. Prepare a customized proposal. '
                    'Highlight Mizan Tech success stories in this program area.'
                )
            elif lead.ai_grade == 'warm':
                lead.ai_next_action = (
                    '📧 Send program brochure and schedule a demo call this week. '
                    'Share student testimonials.'
                )
            else:
                lead.ai_next_action = (
                    '📬 Add to email newsletter. Invite to free webinar. '
                    'Check in again in 2 weeks.'
                )

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('AI Scoring Done'),
                'message': _('All leads have been scored by AI.'),
                'sticky': False,
                'type': 'success',
            },
        }
