from odoo import models, fields

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    is_security_quote = fields.Boolean(string='Security Quotation', default=False)
    cost_sheet_id = fields.Many2one('security.cost.sheet', string='Linked Cost Sheet')
    security_site_id = fields.Many2one('security.site', string='Project Site')
    
    contract_id = fields.Many2one('security.contract', string='Generated Contract', readonly=True)

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    guards_count = fields.Integer(string='No. of Guards')
    shift_hours = fields.Float(string='Hours per Shift', default=12.0)
    service_type_id = fields.Many2one('security.service.type', string='Security Service Type')
