from odoo import models, fields, api

class SecurityAttendance(models.Model):
    _name = 'security.attendance'
    _description = 'Security Guard Attendance'
    _inherit = ['mail.thread']

    employee_id = fields.Many2one('hr.employee', string='Guard', required=True, domain=[('is_security_guard', '=', True)])
    site_id = fields.Many2one('security.site', string='Site', required=True)
    post_id = fields.Many2one('security.guard.post', string='Post')
    
    check_in = fields.Datetime(string='Check In', default=fields.Datetime.now)
    check_out = fields.Datetime(string='Check Out')
    
    worked_hours = fields.Float(string='Worked Hours', compute='_compute_worked_hours', store=True)
    
    late_minutes = fields.Integer(string='Late Minutes')
    notes = fields.Text(string='Notes')
    
    state = fields.Selection([
        ('draft', 'Checked In'),
        ('done', 'Completed'),
        ('approved', 'Approved by Supervisor'),
    ], string='Status', default='draft', tracking=True)

    @api.depends('check_in', 'check_out')
    def _compute_worked_hours(self):
        for rec in self:
            if rec.check_in and rec.check_out:
                diff = rec.check_out - rec.check_in
                rec.worked_hours = diff.total_seconds() / 3600.0

    def action_done(self):
        self.state = 'done'

    def action_approve(self):
        self.state = 'approved'

class SecurityShiftHandover(models.Model):
    _name = 'security.shift.handover'
    _description = 'Shift Handover'

    attendance_id = fields.Many2one('security.attendance', string='Attendance')
    outgoing_guard_id = fields.Many2one('hr.employee', string='Outgoing Guard')
    incoming_guard_id = fields.Many2one('hr.employee', string='Incoming Guard')
    
    handover_time = fields.Datetime(string='Handover Time', default=fields.Datetime.now)
    equipment_status = fields.Selection([
        ('ok', 'All OK'),
        ('issue', 'Issue Found'),
    ], string='Equipment Status', default='ok')
    remarks = fields.Text(string='Handover Remarks')
