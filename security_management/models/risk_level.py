from odoo import models, fields

class SecurityRiskLevel(models.Model):
    _name = 'security.risk.level'
    _description = 'Security Risk Level'

    name = fields.Char(string='Risk Level', required=True)
    color = fields.Integer(string='Color Index')
    description = fields.Text()
