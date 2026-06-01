from odoo import models, fields

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    survey_ids = fields.One2many('security.site.survey', 'lead_id', string='Site Surveys')
    survey_count = fields.Integer(string='Survey Count', compute='_compute_survey_count')

    def _compute_survey_count(self):
        for lead in self:
            lead.survey_count = len(lead.survey_ids)

    def action_view_surveys(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Site Surveys',
            'res_model': 'security.site.survey',
            'view_mode': 'tree,form',
            'domain': [('lead_id', '=', self.id)],
            'context': {'default_lead_id': self.id, 'default_partner_id': self.partner_id.id},
        }
