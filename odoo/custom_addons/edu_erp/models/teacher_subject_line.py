from odoo import models, fields, api
from odoo.exceptions import ValidationError

class TeacherSubjectLine(models.Model):
    _name = 'teacher.subject.line'
    _description = 'Teacher Grade-Subject Assignment'

    teacher_id = fields.Many2one('teachers', required=True, ondelete='cascade')
    grade_id = fields.Many2one('grades', required=True)
    subject_id = fields.Many2many('subjects', required=True)

    _sql_constraints = [
        ('unique_assignment', 'unique(teacher_id, grade_id, subject_id)', 
         'This teacher is already assigned to that subject in this grade!')
    ]
