from odoo import models, fields, api
from odoo.exceptions import ValidationError
import random
import string

class Student(models.Model):
    _name = 'students'
    _description = 'Students Records'

    name = fields.Char(required=True)
    photo = fields.Binary(attachment=True)
    mother_name = fields.Char(required=True)
    father_name = fields.Char(required=True)
    mother_phone = fields.Char(required=True)
    father_phone = fields.Char(required=True)
    birth_date = fields.Date()
    phone = fields.Char()
    email = fields.Char()
    address = fields.Char()
    identifier = fields.Char(readonly=True, copy=False)
    password = fields.Char(readonly=True, copy=False)
    hcode = fields.Char(default=False, readonly=True, copy=False)
    nationality = fields.Char()
    city = fields.Char()
    gender = fields.Selection([
        ('male','Male'),
        ('female','Female')
    ])
    year_id = fields.Many2one('years')
    grade_id = fields.Many2one('grades')
    class_id = fields.Many2one('classes')
    status = fields.Selection([
        ('draft', 'Draft'),
        ('pending','Pending'),
        ('active', 'Active'),
        ('suspended', 'Suspended'),
        ('graduated', 'Graduated'),
        ('transferred', 'Transferred'),
        ('withdrawn', 'Withdrawn'),
        ('expelled', 'Expelled'),
    ], default='draft')
    invoices_ids = fields.One2many('student.invoice', 'student_id', string="Invoices")

    _sql_constraints = [
        ('unique_name', 'unique("name")', 'Name is Already Exists!')
    ]

    @api.constrains('name')
    def _check_name(self):
        for rec in self:
            if not rec.name:
                raise ValidationError('Name is Required!')

    @api.model
    def create(self, vals):
        if not vals.get('hcode'):
            seq = self.env['ir.sequence'].next_by_code('hcode_seq') or False
            vals['hcode'] = seq
        return super(Student, self).create(vals)

    def account_credentials(self):
        Student = self.env['students']
        for rec in self:
            identifier = ''.join(random.choices(string.digits, k=6))
            while Student.search([('identifier', '=', identifier)], limit=1):
                identifier = ''.join(random.choices(string.digits, k=6))
            password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))

            rec.write({
                'identifier': identifier,
                'password': password,
            })

    def generate_password(self):
        for rec in self:
            password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
            rec.write({'password': password})