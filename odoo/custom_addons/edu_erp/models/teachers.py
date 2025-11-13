from odoo import models, fields, api 
from odoo.exceptions import ValidationError

class Teacher(models.Model):
    _name = 'teachers'
    _description = 'Teachers Crew'

    name = fields.Char(required=True)
    birth_date = fields.Date()
    phone = fields.Char()
    email = fields.Char()
    address = fields.Char()
    nationality = fields.Char()
    certificate = fields.Char()
    university = fields.Char()
    major = fields.Char()
    grade_ids = fields.Many2many('grades')
    class_ids = fields.Many2many('classes')
    subject_line_ids = fields.One2many('teacher.subject.line', 'teacher_id')
    status = fields.Boolean(default=True)


    _sql_constraints = [
        ('unique_name', 'unique("name")', 'Name is Already Exists!')
    ]

    @api.constrains('name')
    def _check_name(self):
        for rec in self:
            if not rec.name:
                raise ValidationError('Name is Required!')
    
    def toggle_status(self):
        for rec in self:
            rec.status = not rec.status

    