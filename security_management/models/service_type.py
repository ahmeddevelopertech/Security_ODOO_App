from odoo import models, fields

class SecurityServiceType(models.Model):
    _name = 'security.service.type'
    _description = 'Security Service Type'

    name = fields.Char(string='Service Type', required=True)
    code = fields.Char(string='Code')
    active = fields.Boolean(default=True)
    description = fields.Text()
