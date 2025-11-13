from odoo import models, fields, api 
from odoo.exceptions import ValidationError

class Classes(models.Model):
    _name = 'classes'
    _description = 'Academic Class'

    name = fields.Char(required=True)
    capacity = fields.Char()
    grade_id = fields.Many2one('grades')
    teacher_ids = fields.Many2many('teachers')


    _sql_constraints = [
        ('unique_name', 'unique("name")', 'Name is Already Exists!')
    ]

    @api.constrains('name')
    def _check_name(self):
        for rec in self:
            if not rec.name:
                raise ValidationError('Name is Required!')
    