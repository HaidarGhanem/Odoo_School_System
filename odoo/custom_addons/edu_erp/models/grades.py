from odoo import models, fields, api 
from odoo.exceptions import ValidationError

class Grade(models.Model):
    _name = 'grades'
    _description = 'Academic Grade'

    name = fields.Char(required=True)
    class_ids = fields.One2many('classes', 'grade_id')
    subject_ids = fields.One2many('subjects', 'grade_id')
    teacher_ids = fields.Many2many('teachers')

    _sql_constraints = [
        ('unique_name', 'unique("name")', 'Name is Already Exists!')
    ]

    @api.constrains('name')
    def _check_name(self):
        for rec in self:
            if not rec.name:
                raise ValidationError('Name is Required!')
    