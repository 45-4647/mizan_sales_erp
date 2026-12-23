# -*- coding: utf-8 -*-
# ============================================================
# mizan_crm_lead.py — CRM LEAD MODEL EXTENSION
# ============================================================
# This file EXTENDS the standard Odoo crm.lead model.
#
# crm.lead stores BOTH leads AND opportunities in Odoo.
# The difference is the 'type' field:
#   type = 'lead'        → a lead (potential interest)
#   type = 'opportunity' → an opportunity (qualified lead)
#
# We add:
#   - AI score field (0-100 integer)
#   - AI grade (Cold/Warm/Hot computed from score)
#   - AI next action (text suggestion)
#   - Institute program (what they're interested in)
#   - Follow-up date
# ============================================================

from odoo import models, fields, api, _


class MizanCrmLead(models.Model):
    """Extended CRM Lead with AI scoring features."""

    _inherit = 'crm.lead'
    # Extends the existing crm.lead model
    # Database table: crm_lead (gets new columns)

    # ── New Fields ────────────────────────────────────────────────

    ai_score = fields.Integer(
        string='AI Score',
        default=0,
    )

    ai_grade = fields.Selection(
        [
            ('cold', '❄️ Cold'),
            ('warm', '🔥 Warm'),
            ('hot', '⚡ Hot'),
        ],
        string='AI Grade',
        compute='_compute_ai_grade',
        # compute= means this field is CALCULATED, not stored by user
        # It calls _compute_ai_grade() whenever ai_score changes
        store=True,
        # store=True means save the computed value to database
        # store=False (default) = recalculate every time it's read
        # We use store=True so we can search/filter by grade
    )

    ai_next_action = fields.Text(
        string='AI Next Action',
    )

    institute_program = fields.Selection(
        [
            ('diploma', 'Diploma Program'),
            ('short_course', 'Short Course'),
            ('certification', 'Certification'),
            ('consulting', 'Consulting Service'),
            ('corporate', 'Corporate Training'),
        ],
        string='Interested Program',
    )

    follow_up_date = fields.Date(
        # fields.Date = date only (no time), stored as DATE in database
        string='Follow-up Date',
    )

    # ── Computed Field Method ─────────────────────────────────────
    @api.depends('ai_score')
    # @api.depends('ai_score') means:
    #   "Re-run _compute_ai_grade() whenever ai_score changes"
    # This creates a dependency: ai_grade depends on ai_score
    # Odoo tracks these dependencies automatically
    def _compute_ai_grade(self):
        """
        Calculate the AI grade based on the score.

        HOW COMPUTED FIELDS WORK IN ODOO:
        ───────────────────────────────────
        A computed field does NOT let the user type a value.
        Instead, Odoo calls this method to calculate the value.

        The method MUST set the field value for EVERY record in self.
        If you skip a record, Odoo may raise an error.
        """
        for lead in self:
            # For each lead record, calculate its grade
            if lead.ai_score >= 60:
                lead.ai_grade = 'hot'
                # Score 60-100 = Hot lead (high priority)
            elif lead.ai_score >= 25:
                lead.ai_grade = 'warm'
                # Score 25-59 = Warm lead (medium priority)
            else:
                lead.ai_grade = 'cold'
                # Score 0-24 = Cold lead (low priority)

    # ── Button Method ─────────────────────────────────────────────
    def action_score_lead(self):
        """
        Score CRM leads using rule-based logic.

        Called when user clicks "Score This Lead" button
        OR when server action "Score All Leads" is run.
        """
        for lead in self:
            score = 0

            # ── Score by expected revenue ──
            # expected_revenue = field on standard crm.lead
            # It's how much money the salesperson thinks this deal is worth
            if lead.expected_revenue >= 10000:
                score += 30
            elif lead.expected_revenue >= 3000:
                score += 20
            elif lead.expected_revenue >= 500:
                score += 10

            # ── Score by probability ──
            # probability = field on standard crm.lead (0-100%)
            # Set manually by salesperson or by Odoo AI predictor
            score += int((lead.probability or 0) * 0.4)
            # Multiply probability by 0.4 to get max 40 points
            # 'or 0' handles the case where probability is None/False

            # ── Score by number of activities ──
            activity_count = self.env['mail.activity'].search_count([
                ('res_id', '=', lead.id),
                # res_id = the ID of the linked record
                ('res_model', '=', 'crm.lead'),
                # res_model = the model name of the linked record
                # Together these mean: "activities linked to THIS lead"
            ])
            score += min(activity_count * 5, 20)
            # Each activity = 5 points, max 20 points total
            # min() prevents going over 20 from activities alone

            # ── Save the score ──
            lead.ai_score = min(score, 100)
            # Setting lead.ai_score automatically triggers
            # _compute_ai_grade() because of @api.depends

            # ── Set next action recommendation ──
            # lead.ai_grade is now set by _compute_ai_grade()
            if lead.ai_grade == 'hot':
                lead.ai_next_action = (
                    '📞 Call within 24 hours. '
                    'Prepare a customized proposal. '
                    'Highlight Mizan Institute success stories.'
                )
            elif lead.ai_grade == 'warm':
                lead.ai_next_action = (
                    '📧 Send program brochure and schedule a demo call. '
                    'Share student testimonials.'
                )
            else:
                lead.ai_next_action = (
                    '📬 Add to email newsletter. '
                    'Invite to free webinar. '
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
