# -*- coding: utf-8 -*-
# ============================================================
# mizan_sale_order.py — SALE ORDER MODEL EXTENSION
# ============================================================
# This file EXTENDS the standard Odoo sale.order model.
#
# HOW ODOO MODEL INHERITANCE WORKS:
# ─────────────────────────────────
# In Odoo, every database table = one Python class (Model).
# The standard sale.order class already has fields like:
#   - name (order number)
#   - partner_id (customer)
#   - order_line (products)
#   - amount_total (total price)
#   - state (draft/sale/done/cancel)
#
# By using _inherit = 'sale.order', we tell Odoo:
#   "Take the existing sale.order class and ADD our fields to it"
#
# This means:
#   - The same database table (sale_order) gets new columns
#   - All existing features still work
#   - Our new fields appear alongside standard fields
#
# DATABASE RESULT:
#   The 'sale_order' table gets new columns:
#   institute_branch, sales_category, ai_lead_score, etc.
# ============================================================

from odoo import models, fields, api, _
# models  = base class for all Odoo database models
# fields  = field types (Char, Integer, Selection, Text, etc.)
# api     = decorators like @api.model, @api.depends, @api.constrains
# _       = translation function (makes text translatable)

from odoo.exceptions import ValidationError
# ValidationError = exception to show user-friendly error messages
# When raised, Odoo shows a popup with the error message


class MizanSaleOrder(models.Model):
    """
    Extended Sale Order with Mizan Tech Institute custom fields.

    This class INHERITS from sale.order — it does NOT create
    a new database table. Instead it MODIFIES the existing
    sale_order table by adding new columns.
    """

    _inherit = 'sale.order'
    # _inherit tells Odoo to extend the existing 'sale.order' model
    # 'sale.order' is the Python name (with dot)
    # 'sale_order' is the database table name (with underscore)
    # Odoo automatically converts dots to underscores for DB tables

    # Note: We do NOT define _name here because we are inheriting,
    # not creating a new model. If we defined _name = 'mizan.sale.order',
    # it would create a SEPARATE new table instead of extending.

    # ── Custom Fields ─────────────────────────────────────────────
    # Each field below adds a NEW COLUMN to the sale_order table

    mizan_reference = fields.Char(
        # fields.Char = text field (VARCHAR in database)
        string='Mizan Reference',
        # 'string' = the label shown in the UI
        copy=False,
        # copy=False means this field is NOT copied when duplicating a record
        # (each order needs its own unique reference number)
        readonly=True,
        # readonly=True means users cannot edit this field directly
        # it is set automatically by our create() method
        default=lambda self: _('New'),
        # default = the value when a new record is created
        # lambda self: _('New') means default text is "New"
        # This gets replaced with the real sequence number on save
    )

    institute_branch = fields.Selection(
        # fields.Selection = dropdown list field
        # Stored as a string in database (the first value in each tuple)
        [
            ('main', 'Main Campus'),
            # ('stored_value', 'Display Label')
            ('branch1', 'Branch 1'),
            ('branch2', 'Branch 2'),
            ('online', 'Online'),
        ],
        string='Branch',
        default='main',
        # default='main' means "Main Campus" is pre-selected
        required=True,
        # required=True means user MUST fill this field before saving
    )

    sales_category = fields.Selection(
        [
            ('training', 'Training Program'),
            ('consulting', 'Consulting'),
            ('software', 'Software License'),
            ('support', 'Support Contract'),
            ('other', 'Other'),
        ],
        string='Sales Category',
        default='training',
        required=True,
    )

    ai_lead_score = fields.Integer(
        # fields.Integer = whole number field (INTEGER in database)
        string='AI Lead Score',
        default=0,
        help='AI-calculated lead score from 0 to 100'
        # help = tooltip text shown when user hovers over the field
    )

    ai_recommendation = fields.Text(
        # fields.Text = multi-line text field (TEXT in database)
        string='AI Recommendation',
        readonly=True,
        # readonly because this is set by the AI, not by the user
    )

    priority_level = fields.Selection(
        [
            ('0', 'Normal'),
            ('1', 'High'),
            ('2', 'Very High'),
            ('3', 'Critical'),
        ],
        string='Priority',
        default='0',
    )

    notes_internal = fields.Text(
        string='Internal Notes'
        # No default, no required — completely optional
    )

    # ── Overriding the create() method ────────────────────────────
    @api.model
    # @api.model decorator means:
    #   - This method operates on the MODEL (class level)
    #   - It does NOT receive a specific record as 'self'
    #   - Used when creating NEW records (before they exist)
    def create(self, vals):
        """
        Override the standard create() method to auto-generate
        the Mizan reference number.

        HOW ODOO create() WORKS:
        ─────────────────────────
        Every time a new sale order is saved, Odoo calls create(vals)
        where vals = dictionary of field values, e.g.:
        {
            'partner_id': 5,
            'institute_branch': 'main',
            'order_line': [...],
        }

        We intercept this call, add our sequence number to vals,
        then call the PARENT create() to do the actual DB insert.
        """
        if vals.get('mizan_reference', _('New')) == _('New'):
            # Check if mizan_reference is still "New" (not set yet)
            # vals.get('mizan_reference', _('New')) means:
            #   get the value of 'mizan_reference' from vals,
            #   or return 'New' if it doesn't exist

            vals['mizan_reference'] = self.env['ir.sequence'].next_by_code(
                'mizan.sale.order'
            ) or _('New')
            # self.env['ir.sequence'] = access the sequence model
            # .next_by_code('mizan.sale.order') = get next number
            # for the sequence we defined in data/mizan_data.xml
            # Result: 'MTI/SALE/2024/00001', 'MTI/SALE/2024/00002', etc.
            # The 'or _('New')' is a fallback if sequence not found

        return super().create(vals)
        # super().create(vals) calls the ORIGINAL sale.order create()
        # This actually writes the record to the database
        # We MUST call super() or the record won't be saved!

    # ── Business Logic Methods ────────────────────────────────────
    def action_compute_ai_score(self):
        """
        Compute AI lead score for selected sale orders.

        HOW ODOO BUTTON METHODS WORK:
        ──────────────────────────────
        When user clicks a button in the UI with type="object",
        Odoo calls this method on the current record(s).

        'self' here = the sale.order record(s) the user has open
        We loop through all records with 'for order in self'
        because buttons can be used on multiple records at once
        (e.g. from list view with checkboxes)

        SCORING LOGIC:
        ──────────────
        We use simple rule-based scoring (no AI API needed):
        - High order value = more points
        - Loyal customer (past orders) = more points
        - Training category = more points
        Maximum possible score = 100
        """
        for order in self:
            # Loop through each selected sale order
            # In form view: only 1 order
            # In list view with checkboxes: could be many orders

            score = 0
            # Start with 0 points

            # ── Score based on order amount ──
            if order.amount_total >= 10000:
                score += 40
                # Big order = high value customer = +40 points
            elif order.amount_total >= 5000:
                score += 25
            elif order.amount_total >= 1000:
                score += 15

            # ── Score based on customer history ──
            past_orders = self.env['sale.order'].search_count([
                # search_count() returns the NUMBER of matching records
                # search() would return the records themselves
                ('partner_id', '=', order.partner_id.id),
                # partner_id = the customer field on sale.order
                # .id = the database ID number of that customer
                ('state', 'in', ['sale', 'done']),
                # state 'sale' = confirmed order
                # state 'done' = completed/locked order
                ('id', '!=', order.id),
                # Exclude the current order from the count
            ])
            # The list of tuples is an Odoo DOMAIN (search filter)
            # Each tuple: ('field_name', 'operator', 'value')
            # Operators: '=', '!=', '>', '<', 'in', 'not in', 'like', etc.

            if past_orders >= 5:
                score += 30  # Very loyal customer
            elif past_orders >= 2:
                score += 20  # Returning customer
            elif past_orders >= 1:
                score += 10  # Has bought before

            # ── Score based on sales category ──
            if order.sales_category == 'training':
                score += 20  # Training = core business = most valuable
            elif order.sales_category == 'consulting':
                score += 15
            else:
                score += 10

            # ── Cap score at 100 ──
            order.ai_lead_score = min(score, 100)
            # min(score, 100) ensures score never exceeds 100
            # Assigning to order.ai_lead_score updates the field
            # Odoo automatically saves this change to the database

            # ── Generate text recommendation ──
            if order.ai_lead_score >= 70:
                order.ai_recommendation = (
                    '✅ HIGH PRIORITY: Strong lead. '
                    'Recommend immediate follow-up. '
                    'Consider offering a loyalty discount.'
                )
            elif order.ai_lead_score >= 40:
                order.ai_recommendation = (
                    '⚠️ MEDIUM PRIORITY: Moderate lead. '
                    'Follow up within 48 hours. '
                    'Consider sending a product demo.'
                )
            else:
                order.ai_recommendation = (
                    '📋 LOW PRIORITY: New or low-value lead. '
                    'Add to nurture campaign. '
                    'Send introductory materials.'
                )

        # ── Return a notification to show in the UI ──
        return {
            'type': 'ir.actions.client',
            # ir.actions.client = a client-side action (runs in browser)
            'tag': 'display_notification',
            # 'display_notification' = show a toast/snackbar message
            'params': {
                'title': _('AI Score Computed'),
                'message': _('Lead score has been calculated successfully.'),
                'sticky': False,
                # sticky=False means the notification auto-disappears
                # sticky=True means user must close it manually
                'type': 'success',
                # type controls the color: success=green, warning=orange, danger=red
            },
        }
        # Note: If you don't return anything from a button method,
        # Odoo just reloads the current form. Returning an action
        # lets you redirect, show popups, or display notifications.

    # ── Validation Constraint ─────────────────────────────────────
    @api.constrains('ai_lead_score')
    # @api.constrains runs this method whenever 'ai_lead_score' changes
    # It validates the value BEFORE saving to database
    def _check_ai_score(self):
        """
        Validate that AI score is always between 0 and 100.
        If not, raise an error and prevent saving.
        """
        for record in self:
            if not (0 <= record.ai_lead_score <= 100):
                raise ValidationError(
                    _('AI Lead Score must be between 0 and 100.')
                )
                # ValidationError stops the save and shows a popup to user
