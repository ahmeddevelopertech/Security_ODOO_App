from odoo import models, fields

class AccountMove(models.Model):
    _inherit = 'account.move'

    security_contract_id = fields.Many2one('security.contract', string='Security Contract', readonly=True)
