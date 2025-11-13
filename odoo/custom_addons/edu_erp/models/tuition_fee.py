from odoo import models, fields, api
from odoo.exceptions import ValidationError

class TuitionFee(models.Model):
    _name = 'tuition.fee'
    _description = 'Tuition Fees per Grade'

    name = fields.Char()
    grade_id = fields.Many2one('grades', required=True)
    year_id = fields.Many2one('years', required=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    description = fields.Text()
    amount = fields.Float(required=True)
    tax_rate = fields.Float(string="Tax (%)", default=0)
    total_amount = fields.Float(string="Total", compute="_compute_total", store=True)

    @api.depends('amount', 'tax_rate')
    def _compute_total(self):
        for rec in self:
            rec.total_amount = rec.amount + (rec.amount * (rec.tax_rate or 0) / 100)

    _sql_constraints = [
        ('unique_grade', 'unique(grade_id)', 'Each grade can only have one tuition fee record!')
    ]
