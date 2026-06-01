from odoo import models, fields

class SecurityGuardPost(models.Model):
    _name = 'security.guard.post'
    _description = 'Security Guard Post'

    name = fields.Char(string='Post Name', required=True)
    site_id = fields.Many2one('security.site', string='Site', ondelete='cascade')
    post_type = fields.Selection([
        ('gate', 'Gate'),
        ('patrol', 'Patrol Route'),
        ('static', 'Static Post'),
        ('cctv', 'CCTV Room'),
        ('reception', 'Reception'),
    ], string='Post Type', default='static')
    
    required_guards = fields.Integer(string='Required Guards per Shift', default=1)
    is_critical = fields.Boolean(string='Critical Post')
    special_instructions = fields.Text(string='Post Instructions')
    equipment_ids = fields.Many2many('product.product', string='Required Equipment')
