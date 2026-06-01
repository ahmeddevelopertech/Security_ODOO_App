from odoo.tests.common import TransactionCase
from odoo.exceptions import UserError

class TestSecurityFlow(TransactionCase):

    def setUp(self):
        super(TestSecurityFlow, self).setUp()
        # Setup Data
        self.Partner = self.env['res.partner'].create({'name': 'Test Client'})
        self.ServiceType = self.env['security.service.type'].create({
            'name': 'Static Guarding',
            'code': 'STATIC'
        })
        self.Site = self.env['security.site'].create({
            'name': 'Test Factory Site',
            'partner_id': self.Partner.id
        })

    def test_01_cost_sheet_calculation(self):
        """ Test that cost sheet calculates totals correctly """
        cost_sheet = self.env['security.cost.sheet'].create({
            'guard_salary': 5000,
            'insurance_cost': 500,
            'uniform_cost': 100,
            'guards_count': 10,
            'replacement_factor': 1.2, # 12 guards total cost
            'admin_overhead_perc': 10.0,
            'margin_perc': 20.0
        })
        
        # Unit cost = 5000 + 500 + 100 = 5600
        # Labor cost = 5600 * 10 * 1.2 = 67200
        self.assertEqual(cost_sheet.total_labor_cost, 67200.0, "Labor cost calculation failed")
        
        # Overhead = 67200 * 10% = 6720
        self.assertEqual(cost_sheet.overhead_amount, 6720.0, "Overhead calculation failed")
        
        # Total Cost = 67200 + 6720 = 73920
        # Margin = 73920 * 20% = 14784
        self.assertEqual(cost_sheet.margin_amount, 14784.0, "Margin calculation failed")
        
        # Final Price = 73920 + 14784 = 88704
        self.assertEqual(cost_sheet.suggested_price, 88704.0, "Final price calculation failed")

    def test_02_contract_to_billing(self):
        """ Test the flow from active contract to invoice generation """
        contract = self.env['security.contract'].create({
            'partner_id': self.Partner.id,
            'start_date': '2026-01-01',
            'end_date': '2026-12-31',
            'state': 'active',
            'contract_line_ids': [(0, 0, {
                'site_id': self.Site.id,
                'service_type_id': self.ServiceType.id,
                'guards_count': 5,
                'monthly_price': 25000.0
            })]
        })
        
        # Ensure value is computed
        self.assertEqual(contract.monthly_value, 25000.0)

        # Generate Billing Batch
        batch = self.env['security.billing.batch'].create({
            'month': '5',
            'year': '2026',
            'date_invoice': '2026-05-30'
        })
        
        batch.action_generate_invoices()
        
        self.assertEqual(batch.invoice_count, 1, "Should have generated 1 invoice")
        invoice = batch.invoice_ids[0]
        self.assertEqual(invoice.partner_id.id, self.Partner.id)
        self.assertEqual(invoice.amount_total, 25000.0)
        self.assertEqual(invoice.security_contract_id.id, contract.id)
