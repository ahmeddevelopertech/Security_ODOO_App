from odoo import models, fields, api, _
from odoo.exceptions import UserError

class SecurityBillingBatch(models.Model):
    _name = 'security.billing.batch'
    _description = 'Monthly Billing Batch'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Batch Reference', required=True, readonly=True, default=lambda self: _('New'))
    month = fields.Selection([
        ('1', 'January'), ('2', 'February'), ('3', 'March'), ('4', 'April'),
        ('5', 'May'), ('6', 'June'), ('7', 'July'), ('8', 'August'),
        ('9', 'September'), ('10', 'October'), ('11', 'November'), ('12', 'December')
    ], string='Billing Month', required=True, default=lambda self: str(fields.Date.today().month))
    
    year = fields.Char(string='Billing Year', required=True, default=lambda self: str(fields.Date.today().year))
    
    date_invoice = fields.Date(string='Invoice Date', default=fields.Date.today)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Invoices Generated'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    
    invoice_ids = fields.Many2many('account.move', string='Generated Invoices', readonly=True)
    invoice_count = fields.Integer(compute='_compute_invoice_count')

    @api.depends('invoice_ids')
    def _compute_invoice_count(self):
        for rec in self:
            rec.invoice_count = len(rec.invoice_ids)

    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = f"BILL/{vals.get('year', fields.Date.today().year)}/{vals.get('month', fields.Date.today().month)}"
        return super(SecurityBillingBatch, self).create(vals)

    def action_generate_invoices(self):
        self.ensure_one()
        active_contracts = self.env['security.contract'].search([('state', '=', 'active')])
        if not active_contracts:
            raise UserError(_("No active contracts found for billing."))
        
        invoices = self.env['account.move']
        for contract in active_contracts:
            # Check if invoice already exists for this contract and period (Simplified)
            invoice_vals = {
                'move_type': 'out_invoice',
                'partner_id': contract.partner_id.id,
                'invoice_date': self.date_invoice,
                'security_contract_id': contract.id, # We need to add this field to account.move
                'invoice_line_ids': [],
            }
            
            for line in contract.contract_line_ids:
                invoice_vals['invoice_line_ids'].append((0, 0, {
                    'name': f"Security Service: {line.site_id.name} - {line.service_type_id.name}",
                    'quantity': 1,
                    'price_unit': line.monthly_price,
                }))
            
            if invoice_vals['invoice_line_ids']:
                new_inv = self.env['account.move'].create(invoice_vals)
                invoices |= new_inv
        
        self.invoice_ids = [(6, 0, invoices.ids)]
        self.state = 'confirmed'

    def action_view_invoices(self):
        return {
            'name': _('Invoices'),
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'tree,form',
            'domain': [('id', 'in', self.invoice_ids.ids)],
        }
