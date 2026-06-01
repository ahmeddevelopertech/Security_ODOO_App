from odoo import models, fields

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    is_security_guard = fields.Boolean(string='Is Security Guard', default=False)
    guard_code = fields.Char(string='Guard ID Card No.')
    security_license_no = fields.Char(string='Security License No.')
    license_expiry = fields.Date(string='License Expiry')
    
    blood_group = fields.Selection([
        ('a+', 'A+'), ('a-', 'A-'),
        ('b+', 'B+'), ('b-', 'B-'),
        ('ab+', 'AB+'), ('ab-', 'AB-'),
        ('o+', 'O+'), ('o-', 'O-'),
    ], string='Blood Group')
    
    height = fields.Float(string='Height (cm)')
    weight = fields.Float(string='Weight (kg)')
    
    is_on_blacklist = fields.Boolean(string='Blacklisted', default=False)
    blacklist_reason = fields.Text(string='Blacklist Reason')
    
    skill_ids = fields.Many2many('hr.skill', string='Security Skills')
