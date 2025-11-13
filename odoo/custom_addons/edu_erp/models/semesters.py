from odoo import models, fields, api 
from odoo.exceptions import ValidationError

class Semester(models.Model):
    _name = 'semesters'
    _description = 'Academic Semester'

    name = fields.Char(required=True)
    start_date = fields.Date(required=True)
    end_date = fields.Date(required=True)
    status = fields.Boolean(default=False)
    year_id = fields.Many2one('years')

    _sql_constraints = [
        ('unique_name', 'unique("name")', 'Name is Already Exists!')
    ]

    @api.constrains('name')
    def _check_name(self):
        for rec in self:
            if not rec.name:
                raise ValidationError('Name is Required!')
            
    @api.constrains('start_date','end_date')
    def _check_date(self):
        for rec in self:
            if rec.end_date < rec.start_date:
                raise ValidationError('End-Date Should not be after Start-Date')
            
    def activate_year(self):
        for rec in self:
            rec.status = not rec.status