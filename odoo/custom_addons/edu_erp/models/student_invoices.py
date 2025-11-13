from odoo import models, fields, api
from odoo.exceptions import ValidationError


class StudentInvoice(models.Model):
    _name = 'student.invoice'
    _description = 'Student Invoices'
    _order = 'date desc'

    inv_code = fields.Char(string="Invoice Code", readonly=True, copy=False)
    student_id = fields.Many2one('students', string="Student", required=True)
    year_id = fields.Many2one('years', string="Academic Year", required=True)
    grade_id = fields.Many2one('grades', string="Grade", required=True)
    tuition_fee_id = fields.Many2one('tuition.fee', string="Tuition Fee")
    additional_fee_ids = fields.Many2many('additional.fee', string="Additional Fees")

    date = fields.Date(default=fields.Date.today)
    due_date = fields.Date(string="Due Date")
    description = fields.Text(string="Notes")

    total_tuition = fields.Float(string="Tuition Fee", compute="_compute_totals", store=True)
    total_additional = fields.Float(string="Additional Fees", compute="_compute_totals", store=True)
    total_amount = fields.Float(string="Total Amount", compute="_compute_totals", store=True)

    status = fields.Selection([
        ('draft', 'Draft'),
        ('unpaid', 'Unpaid'),
        ('partial', 'Partially Paid'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled'),
    ], string="Status", default='draft')

    payment_ids = fields.One2many('student.invoice.payment', 'invoice_id', string="Payment History")
    total_paid = fields.Float(string="Total Paid", compute="_compute_payment_info", store=True)
    balance_due = fields.Float(string="Balance Due", compute="_compute_payment_info", store=True)

    @api.model
    def create(self, vals):
        if not vals.get('inv_code'):
            seq = self.env['ir.sequence'].next_by_code('student_invoices_seq') or 'INV-0000'
            vals['inv_code'] = seq
        return super(StudentInvoice, self).create(vals)

    @api.depends('tuition_fee_id', 'additional_fee_ids')
    def _compute_totals(self):
        for rec in self:
            tuition_total = rec.tuition_fee_id.total_amount if rec.tuition_fee_id else 0.0
            add_total = sum(f.default_amount for f in rec.additional_fee_ids)
            rec.total_tuition = tuition_total
            rec.total_additional = add_total
            rec.total_amount = tuition_total + add_total

    @api.depends('payment_ids.amount')
    def _compute_payment_info(self):
        for rec in self:
            total_paid = sum(p.amount for p in rec.payment_ids)
            rec.total_paid = total_paid
            rec.balance_due = rec.total_amount - total_paid

            # Auto-update status
            if total_paid >= rec.total_amount and rec.total_amount > 0:
                rec.status = 'paid'
            elif total_paid > 0:
                rec.status = 'partial'
            elif rec.total_amount > 0:
                rec.status = 'unpaid'
            else:
                rec.status = 'draft'

    def bill_payment(self):
        """Open the payment wizard"""
        return {
            'name': 'Register Payment',
            'type': 'ir.actions.act_window',
            'res_model': 'student.invoice.payment.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_invoice_id': self.id},
        }
