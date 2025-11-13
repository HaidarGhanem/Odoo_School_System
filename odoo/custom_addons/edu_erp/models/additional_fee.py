from odoo import models, fields, api
from odoo.exceptions import ValidationError

class AdditionalFee(models.Model):
    _name = 'additional.fee'
    _description = 'Additional Fee'

    name = fields.Char(required=True)
    default_amount = fields.Float(string="Default Price")
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    category = fields.Selection([
        ('transport', 'Transportation'),
        ('books', 'Books'),
        ('uniform', 'Uniform'),
        ('meal', 'Meals'),
        ('other', 'Other'),
    ], string="Category", default='other')
    is_optional = fields.Boolean(string="Optional Fee", default=True)
    grade_ids = fields.Many2many('grades', string="Applicable Grades")
    description = fields.Text(string="Notes")

    _sql_constraints = [
        ('unique_name', 'unique("name")', 'This Additional Fee already exists!')
    ]

    def reset_price(self):
        for rec in self:
            rec.default_amount = 0.0
