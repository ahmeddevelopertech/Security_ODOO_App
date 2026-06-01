from odoo import models, fields, api

class SecurityCostSheet(models.Model):
    _name = 'security.cost.sheet'
    _description = 'Security Cost Sheet'
    _inherit = ['mail.thread']

    name = fields.Char(string='Cost Sheet Ref', required=True, copy=False, readonly=True, default=lambda self: 'NEW')
    survey_id = fields.Many2one('security.site.survey', string='Related Survey')
    partner_id = fields.Many2one('res.partner', string='Customer', related='survey_id.partner_id', store=True)
    
    # Financial Inputs
    guard_salary = fields.Float(string='Guard Monthly Salary')
    insurance_cost = fields.Float(string='Insurance per Guard')
    uniform_cost = fields.Float(string='Uniform Cost (Amortized)')
    admin_overhead_perc = fields.Float(string='Admin Overhead %', default=10.0)
    
    # Calculation
    guards_count = fields.Integer(string='Number of Guards', default=1)
    replacement_factor = fields.Float(string='Replacement Factor (Relievers)', default=1.2, help="Factor to cover off-days and vacations")
    
    total_labor_cost = fields.Float(string='Total Labor Cost', compute='_compute_totals', store=True)
    overhead_amount = fields.Float(string='Overhead Amount', compute='_compute_totals', store=True)
    margin_perc = fields.Float(string='Target Margin %', default=20.0)
    margin_amount = fields.Float(string='Margin Amount', compute='_compute_totals', store=True)
    
    suggested_price = fields.Float(string='Suggested Monthly Price', compute='_compute_totals', store=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Status', default='draft', tracking=True)

    @api.depends('guard_salary', 'insurance_cost', 'uniform_cost', 'guards_count', 'replacement_factor', 'admin_overhead_perc', 'margin_perc')
    def _compute_totals(self):
        for rec in self:
            unit_cost = rec.guard_salary + rec.insurance_cost + rec.uniform_cost
            rec.total_labor_cost = unit_cost * rec.guards_count * rec.replacement_factor
            rec.overhead_amount = rec.total_labor_cost * (rec.admin_overhead_perc / 100.0)
            
            total_cost = rec.total_labor_cost + rec.overhead_amount
            rec.margin_amount = total_cost * (rec.margin_perc / 100.0)
            rec.suggested_price = total_cost + rec.margin_amount

    @api.model
    def create(self, vals):
        if vals.get('name', 'NEW') == 'NEW':
            vals['name'] = self.env['ir.sequence'].next_by_code('security.cost.sheet') or 'COST/'
        return super(SecurityCostSheet, self).create(vals)

    def action_approve(self):
        self.state = 'approved'
