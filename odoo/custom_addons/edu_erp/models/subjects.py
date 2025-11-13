from odoo import models, fields, api 
from odoo.exceptions import ValidationError

class Subject(models.Model):
    _name = 'subjects'
    _description = 'Academic Subjects'

    name = fields.Char(required=True)
    year_id = fields.Many2one('years')
    semester_id = fields.Many2one('semesters')
    grade_id = fields.Many2one('grades')
    teacher_ids = fields.Many2many('teachers')
    description = fields.Text()


    _sql_constraints = [
        ('unique_name', 'unique("name")', 'Name is Already Exists!')
    ]

    @api.constrains('name')
    def _check_name(self):
        for rec in self:
            if not rec.name:
                raise ValidationError('Name is Required!')
    
    