from odoo import models, fields

class SecuritySite(models.Model):
    _name = 'security.site'
    _description = 'Customer Security Site'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Site Name', required=True, tracking=True)
    partner_id = fields.Many2one('res.partner', string='Customer', required=True, tracking=True)
    address = fields.Text(string='Address')
    site_manager_id = fields.Many2one('res.partner', string='Site Contact Person')
    phone = fields.Char(related='site_manager_id.phone', readonly=False)
    risk_level_id = fields.Many2one('security.risk.level', string='Risk Level')
    is_24_7 = fields.Boolean(string='24/7 Operation', default=True)
    
    # Operations
    operation_manager_id = fields.Many2one('hr.employee', string='Operations Manager')
    supervisor_id = fields.Many2one('hr.employee', string='Site Supervisor')
    
    # Details
    instructions = fields.Html(string='General Site Instructions')
    gps_coordinates = fields.Char(string='GPS Coordinates')
    
    post_ids = fields.One2many('security.guard.post', 'site_id', string='Guard Posts')
    
    active = fields.Boolean(default=True)
