from odoo import models, fields, api

class SecurityEquipmentCustody(models.Model):
    _name = 'security.equipment.custody'
    _description = 'Equipment Custody'
    _inherit = ['mail.thread']

    name = fields.Char(string='Custody Ref', required=True, readonly=True, default='NEW')
    employee_id = fields.Many2one('hr.employee', string='Guard', required=True)
    
    date_issued = fields.Date(string='Date Issued', default=fields.Date.today)
    date_returned = fields.Date(string='Date Returned')
    
    line_ids = fields.One2many('security.equipment.custody.line', 'custody_id', string='Equipment Lines')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('issued', 'Issued'),
        ('returned', 'Returned'),
        ('lost', 'Lost/Damaged'),
    ], string='Status', default='draft', tracking=True)

    @api.model
    def create(self, vals):
        if vals.get('name', 'NEW') == 'NEW':
            vals['name'] = self.env['ir.sequence'].next_by_code('security.equipment.custody') or 'CUST/'
        return super(SecurityEquipmentCustody, self).create(vals)

    def action_issue(self):
        self.state = 'issued'

    def action_return(self):
        self.state = 'returned'

class SecurityEquipmentCustodyLine(models.Model):
    _name = 'security.equipment.custody.line'
    _description = 'Equipment Custody Line'

    custody_id = fields.Many2one('security.equipment.custody', string='Custody Reference', ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Equipment/Uniform', required=True, 
                                domain=[('categ_id.name', 'ilike', 'Security')])
    serial_no = fields.Char(string='Serial Number')
    quantity = fields.Float(string='Quantity', default=1.0)
    notes = fields.Char(string='Notes')
