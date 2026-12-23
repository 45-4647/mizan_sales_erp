# -*- coding: utf-8 -*-
# ============================================================
# mizan_customer.py — CUSTOMER (CONTACT) MODEL EXTENSION
# ============================================================
# This file EXTENDS the standard Odoo res.partner model.
#
# In Odoo, res.partner is used for EVERYTHING contact-related:
#   - Customers (who buy from you)
#   - Vendors/Suppliers (who sell to you)
#   - Employees (internal users)
#   - Companies and individuals
#
# The same res.partner table stores all of these.
# Fields like 'customer_rank' and 'supplier_rank' determine
# whether a partner is a customer, supplier, or both.
#
# We add Mizan Institute specific fields to track:
#   - What type of customer they are
#   - Student/client ID
#   - Enrollment date
#   - Total purchase history
#   - Rating
# ============================================================

from odoo import models, fields, api


class MizanCustomer(models.Model):
    """Extended Contact/Customer with Mizan Institute profile fields."""

    _inherit = 'res.partner'
    # Extends the existing res.partner model
    # Database table: res_partner (gets new columns)

    # ── New Fields ────────────────────────────────────────────────

    customer_type = fields.Selection(
        [
            ('individual', 'Individual Student'),
            ('corporate', 'Corporate Client'),
            ('government', 'Government Institution'),
            ('ngo', 'NGO / Non-Profit'),
        ],
        string='Customer Type',
        default='individual',
    )

    enrollment_date = fields.Date(
        string='First Enrollment Date',
        # When this customer first enrolled at Mizan Institute
    )

    student_id = fields.Char(
        string='Student / Client ID',
        # Unique ID assigned to each student or client
        # e.g. MTI-2024-001
    )

    program_interest = fields.Many2many(
        # fields.Many2many = link to MULTIPLE records of another model
        # A customer can be interested in MANY programs
        # A program can have MANY interested customers
        # This creates a separate "link table" in the database
        'product.category',
        # 'product.category' = the model we're linking to
        # We reuse product categories as program categories
        string='Programs of Interest',
    )

    total_purchases = fields.Float(
        # fields.Float = decimal number (FLOAT in database)
        string='Total Purchases (ETB)',
        compute='_compute_total_purchases',
        # This field is COMPUTED — calculated from sale orders
        store=True,
        # store=True saves the value so we can sort/filter by it
    )

    customer_rating = fields.Selection(
        [
            ('1', '⭐ 1 Star'),
            ('2', '⭐⭐ 2 Stars'),
            ('3', '⭐⭐⭐ 3 Stars'),
            ('4', '⭐⭐⭐⭐ 4 Stars'),
            ('5', '⭐⭐⭐⭐⭐ 5 Stars'),
        ],
        string='Customer Rating',
        default='3',
    )

    notes_mizan = fields.Text(
        string='Mizan Notes',
        # Private notes about this customer for internal use
    )

    # ── Computed Field Method ─────────────────────────────────────
    @api.depends('sale_order_ids.amount_total', 'sale_order_ids.state')
    # @api.depends with MULTIPLE fields means:
    #   "Recalculate when EITHER amount_total OR state changes
    #    on ANY related sale order"
    #
    # 'sale_order_ids' = the reverse relation from res.partner to sale.order
    # This relation is defined IN sale.order as:
    #   partner_id = fields.Many2one('res.partner', ...)
    # Odoo AUTOMATICALLY creates the reverse as 'sale_order_ids'
    # (model name + _ids suffix for one-to-many)
    def _compute_total_purchases(self):
        """
        Calculate total money this customer has spent at Mizan Institute.

        HOW RELATIONAL FIELDS WORK:
        ────────────────────────────
        sale_order_ids contains ALL sale orders where this partner
        is the customer. We filter for only confirmed/done orders
        and sum their totals.
        """
        for partner in self:
            # For each customer/partner record
            confirmed_orders = self.env['sale.order'].search([
                ('partner_id', '=', partner.id),
                # Only orders belonging to THIS customer
                ('state', 'in', ['sale', 'done']),
                # Only confirmed ('sale') or completed ('done') orders
                # Exclude drafts ('draft') and cancelled ('cancel')
            ])
            partner.total_purchases = sum(
                confirmed_orders.mapped('amount_total')
            )
            # .mapped('amount_total') = get a list of amount_total
            # values from all confirmed orders
            # e.g. [5000.0, 3000.0, 2000.0]
            # sum() adds them all up = 10000.0
