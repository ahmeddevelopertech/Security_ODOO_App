from odoo import models, fields, api, _

class SecurityContract(models.Model):
    _name = 'security.contract'
    _description = 'Security Service Contract'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Contract Number', required=True, copy=False, readonly=True, default=lambda self: _('New'))
    partner_id = fields.Many2one('res.partner', string='Customer', required=True)
    sale_order_id = fields.Many2one('sale.order', string='Source Quotation')
    
    start_date = fields.Date(string='Start Date', required=True, default=fields.Date.today)
    end_date = fields.Date(string='End Date', required=True)
    renewal_date = fields.Date(string='Next Renewal Date')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('mobilization', 'Mobilization'),
        ('active', 'Active'),
        ('suspended', 'Suspended'),
        ('expired', 'Expired'),
        ('closed', 'Closed'),
    ], string='Status', default='draft', tracking=True)
    
    monthly_value = fields.Monetary(string='Monthly Value', currency_field='currency_id', compute='_compute_contract_value', store=True)
    currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id)
    
    contract_line_ids = fields.One2many('security.contract.line', 'contract_id', string='Contract Lines')
    
    # Operational Assignment
    operation_manager_id = fields.Many2one('hr.employee', string='Operations Manager')
    
    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('security.contract') or _('New')
        return super(SecurityContract, self).create(vals)

    @api.depends('contract_line_ids.monthly_price')
    def _compute_contract_value(self):
        for contract in self:
            contract.monthly_value = sum(contract.contract_line_ids.mapped('monthly_price'))

    def action_mobilize(self):
        self.state = 'mobilization'

    def action_activate(self):
        self.state = 'active'

class SecurityContractLine(models.Model):
    _name = 'security.contract.line'
    _description = 'Security Contract Line'

    contract_id = fields.Many2one('security.contract', string='Contract', ondelete='cascade')
    site_id = fields.Many2one('security.site', string='Site', required=True)
    service_type_id = fields.Many2one('security.service.type', string='Service Type')
    
    guards_count = fields.Integer(string='No. of Guards', default=1)
    shift_hours = fields.Float(string='Hours per Shift', default=12.0)
    
    monthly_price = fields.Float(string='Monthly Price')
