from odoo import models, fields, api
from odoo.exceptions import ValidationError


class DailyCalendar(models.Model):
    _name = 'daily.calendar'
    _description = 'Daily Class Calendar'
    _order = 'day_of_week asc'

    name = fields.Char(string="Calendar Name", compute="_compute_name", store=True)
    grade_id = fields.Many2one('grades', string="Grade", required=True)
    classroom_id = fields.Many2one('classes', string="Classroom", required=True)
    day_of_week = fields.Selection([
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
        ('saturday', 'Saturday'),
        ('sunday', 'Sunday'),
    ], string="Day of Week", required=True)

    line_ids = fields.One2many('daily.calendar.line', 'calendar_id', string="Subjects")

    _sql_constraints = [
        ('unique_day_per_classroom',
         'unique(grade_id, classroom_id, day_of_week)',
         'Each grade/classroom can only have one calendar per day!')
    ]

    @api.depends('grade_id', 'classroom_id', 'day_of_week')
    def _compute_name(self):
        for rec in self:
            if rec.grade_id and rec.classroom_id and rec.day_of_week:
                rec.name = f"{rec.grade_id.name} - {rec.classroom_id.name} - {rec.day_of_week.title()}"
            else:
                rec.name = "Unnamed Calendar"


class DailyCalendarLine(models.Model):
    _name = 'daily.calendar.line'
    _description = 'Daily Subject Schedule'
    _order = 'start_time asc'

    calendar_id = fields.Many2one('daily.calendar', string="Calendar", ondelete='cascade')
    subject_id = fields.Many2one('subjects', string="Subject", required=True)
    teacher_id = fields.Many2one('teachers', string="Teacher", required=True)
    start_time = fields.Float(string="Start Time", required=True, help="Use 24-hour format, e.g., 8.5 = 8:30 AM")
    end_time = fields.Float(string="End Time", required=True)
    duration = fields.Float(string="Duration (Hours)", compute="_compute_duration", store=True)
    notes = fields.Text(string="Notes")

    @api.constrains('start_time', 'end_time')
    def _check_time(self):
        for rec in self:
            if rec.end_time <= rec.start_time:
                raise ValidationError("End time must be after start time.")

    @api.depends('start_time', 'end_time')
    def _compute_duration(self):
        for rec in self:
            rec.duration = rec.end_time - rec.start_time
