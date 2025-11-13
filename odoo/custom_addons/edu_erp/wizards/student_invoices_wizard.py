from odoo import models, fields, api
from odoo.exceptions import ValidationError


class StudentInvoicePaymentWizard(models.TransientModel):
    _name = 'student.invoice.payment.wizard'
    _description = 'Wizard: Register Student Invoice Payment'

    invoice_id = fields.Many2one('student.invoice', string="Invoice", required=True)
    student_id = fields.Many2one(related='invoice_id.student_id', string="Student", readonly=True)
    total_amount = fields.Float(related='invoice_id.total_amount', string="Invoice Total", readonly=True)
    total_paid = fields.Float(related='invoice_id.total_paid', string="Already Paid", readonly=True)
    balance_due = fields.Float(related='invoice_id.balance_due', string="Balance Due", readonly=True)
    amount = fields.Float(string="Payment Amount", required=True)
    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('bank', 'Bank Transfer'),
        ('card', 'Card Payment'),
        ('other', 'Other'),
    ], string="Payment Method", default='cash', required=True)
    note = fields.Text(string="Notes")

    def action_confirm_payment(self):
        self.ensure_one()
        invoice = self.invoice_id

        if self.amount <= 0:
            raise ValidationError("Payment amount must be greater than zero.")
        if self.amount > invoice.balance_due:
            raise ValidationError("Payment cannot exceed the remaining balance.")

        payment = self.env['student.invoice.payment'].create({
            'invoice_id': invoice.id,
            'amount': self.amount,
            'payment_method': self.payment_method,
            'note': self.note,
        })

        payment._recompute_invoice_status()

        return {
            'type': 'ir.actions.act_window',
            'res_model': 'student.invoice',
            'view_mode': 'form',
            'res_id': invoice.id,
        }
