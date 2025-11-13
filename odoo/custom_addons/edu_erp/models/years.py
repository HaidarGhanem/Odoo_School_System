from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Year(models.Model):
    _name = 'years'
    _description = 'Academic Year'

    name = fields.Char(required=True)
    start_date = fields.Date(required=True)
    end_date = fields.Date(required=True)
    status = fields.Boolean(default=False)

    _sql_constraints = [
        ('unique_name','unique("name")','Name is Already Exists!')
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
            Years = self.env['years']
            new_status = not rec.status
            rec.status = new_status
            if new_status:
                Years.search([('id','!=',rec.id),('status','=',True)]).write({'status': False})