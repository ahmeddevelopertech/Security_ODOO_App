from odoo import models, fields, api

class SecuritySupervisorVisit(models.Model):
    _name = 'security.supervisor.visit'
    _description = 'Supervisor Site Visit'
    _inherit = ['mail.thread']

    name = fields.Char(string='Visit Ref', required=True, copy=False, readonly=True, default=lambda self: 'NEW')
    supervisor_id = fields.Many2one('hr.employee', string='Supervisor', required=True)
    site_id = fields.Many2one('security.site', string='Site', required=True)
    visit_time = fields.Datetime(string='Visit Time', default=fields.Datetime.now)
    
    # Checklist
    guards_present = fields.Boolean(string='Guards Present')
    uniform_ok = fields.Boolean(string='Uniform Standard OK')
    equipment_ok = fields.Boolean(string='Equipment Condition OK')
    site_log_updated = fields.Boolean(string='Site Log Updated')
    
    client_feedback = fields.Text(string='Client Feedback')
    observations = fields.Text(string='Supervisor Observations')
    
    score = fields.Selection([
        ('1', 'Poor'),
        ('2', 'Fair'),
        ('3', 'Good'),
        ('4', 'Very Good'),
        ('5', 'Excellent'),
    ], string='Site Score', default='3')

    @api.model
    def create(self, vals):
        if vals.get('name', 'NEW') == 'NEW':
            vals['name'] = self.env['ir.sequence'].next_by_code('security.supervisor.visit') or 'VISIT/'
        return super(SecuritySupervisorVisit, self).create(vals)

class SecurityIncident(models.Model):
    _name = 'security.incident'
    _description = 'Security Incident'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Incident No', required=True, copy=False, readonly=True, default=lambda self: 'NEW')
    site_id = fields.Many2one('security.site', string='Site', required=True)
    incident_date = fields.Datetime(string='Incident Date', default=fields.Datetime.now)
    
    incident_type = fields.Selection([
        ('theft', 'Theft'),
        ('trespass', 'Unauthorized Entry'),
        ('fight', 'Physical Altercation'),
        ('damage', 'Property Damage'),
        ('fire', 'Fire Incident'),
        ('other', 'Other'),
    ], string='Incident Type', required=True)
    
    severity = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ], string='Severity', default='medium')
    
    description = fields.Text(string='Description', required=True)
    action_taken = fields.Text(string='Action Taken')
    
    is_client_notified = fields.Boolean(string='Client Notified')
    
    state = fields.Selection([
        ('reported', 'Reported'),
        ('investigating', 'Under Investigation'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ], string='Status', default='reported', tracking=True)

    @api.model
    def create(self, vals):
        if vals.get('name', 'NEW') == 'NEW':
            vals['name'] = self.env['ir.sequence'].next_by_code('security.incident') or 'INC/'
        return super(SecurityIncident, self).create(vals)
