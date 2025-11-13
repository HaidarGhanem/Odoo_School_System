from odoo import models, fields, api
from odoo.exceptions import ValidationError


class StudentInvoicePayment(models.Model):
    _name = 'student.invoice.payment'
    _description = 'Student Invoice Payments'
    _order = 'payment_date desc'

    invoice_id = fields.Many2one('student.invoice', string="Invoice", required=True, ondelete='cascade')
    student_id = fields.Many2one(related='invoice_id.student_id', string="Student", store=True, readonly=True)
    amount = fields.Float(string="Payment Amount", required=True)
    payment_date = fields.Date(string="Payment Date", default=fields.Date.today)
    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('bank', 'Bank Transfer'),
        ('card', 'Card Payment'),
        ('other', 'Other'),
    ], string="Payment Method", default='cash', required=True)
    note = fields.Text(string="Notes")

    @api.constrains('amount')
    def _check_positive_amount(self):
        for rec in self:
            if rec.amount <= 0:
                raise ValidationError("Payment amount must be positive.")

    def _recompute_invoice_status(self):
        """Recompute invoice totals and payment status after each payment"""
        for rec in self:
            invoice = rec.invoice_id
            invoice._compute_payment_info()
