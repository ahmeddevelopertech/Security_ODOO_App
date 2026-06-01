from odoo import models, fields, api

class SecurityShiftTemplate(models.Model):
    _name = 'security.shift.template'
    _description = 'Security Shift Template'

    name = fields.Char(string='Shift Name', required=True)
    start_time = fields.Float(string='Start Time (24h)')
    end_time = fields.Float(string='End Time (24h)')
    duration = fields.Float(string='Duration (Hours)', compute='_compute_duration', store=True)
    
    @api.depends('start_time', 'end_time')
    def _compute_duration(self):
        for rec in self:
            if rec.end_time >= rec.start_time:
                rec.duration = rec.end_time - rec.start_time
            else:
                rec.duration = (24 - rec.start_time) + rec.end_time

class SecurityRoster(models.Model):
    _name = 'security.roster'
    _description = 'Security Operational Roster'
    _inherit = ['mail.thread']

    name = fields.Char(string='Roster Reference', compute='_compute_name', store=True)
    site_id = fields.Many2one('security.site', string='Site', required=True)
    date_from = fields.Date(string='From Date', required=True, default=fields.Date.today)
    date_to = fields.Date(string='To Date', required=True)
    
    roster_line_ids = fields.One2many('security.roster.line', 'roster_id', string='Allocations')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('closed', 'Closed'),
    ], string='Status', default='draft', tracking=True)

    def action_publish(self):
        self.state = 'published'

    @api.depends('site_id', 'date_from', 'date_to')
    def _compute_name(self):
        for rec in self:
            if rec.site_id and rec.date_from and rec.date_to:
                rec.name = f"Roster: {rec.site_id.name} ({rec.date_from} to {rec.date_to})"
            else:
                rec.name = "New Roster"

class SecurityRosterLine(models.Model):
    _name = 'security.roster.line'
    _description = 'Roster Line'

    roster_id = fields.Many2one('security.roster', string='Roster', ondelete='cascade')
    date = fields.Date(string='Date', required=True)
    employee_id = fields.Many2one('hr.employee', string='Guard', domain=[('is_security_guard', '=', True)])
    post_id = fields.Many2one('security.guard.post', string='Post')
    shift_template_id = fields.Many2one('security.shift.template', string='Shift')
    
    is_replacement = fields.Boolean(string='Is Replacement', default=False)
    replaced_employee_id = fields.Many2one('hr.employee', string='Replaced Guard')
