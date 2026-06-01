from odoo import models, fields, api

class SecuritySiteSurvey(models.Model):
    _name = 'security.site.survey'
    _description = 'Security Site Survey'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Survey Reference', required=True, copy=False, readonly=True, default=lambda self: 'NEW')
    lead_id = fields.Many2one('crm.lead', string='Lead/Opportunity')
    partner_id = fields.Many2one('res.partner', string='Customer', required=True)
    site_id = fields.Many2one('security.site', string='Site')
    surveyor_id = fields.Many2one('hr.employee', string='Surveyor')
    survey_date = fields.Date(string='Survey Date', default=fields.Date.today)
    
    # Site Details from Survey
    total_area = fields.Float(string='Total Area (sqm)')
    gates_count = fields.Integer(string='No. of Gates')
    risk_level_id = fields.Many2one('security.risk.level', string='Assessed Risk Level')
    is_24_7 = fields.Boolean(string='Requires 24/7 coverage')
    
    # Requirements
    suggested_guards_count = fields.Integer(string='Suggested Guards Count')
    suggested_supervisors_count = fields.Integer(string='Suggested Supervisors Count')
    required_equipment_ids = fields.Many2many('product.product', string='Required Equipment')
    
    notes = fields.Html(string='Survey Observations')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('done', 'Completed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)

    @api.model
    def create(self, vals):
        if vals.get('name', 'NEW') == 'NEW':
            vals['name'] = self.env['ir.sequence'].next_by_code('security.site.survey') or 'SURV/'
        return super(SecuritySiteSurvey, self).create(vals)

    def action_complete(self):
        self.state = 'done'
