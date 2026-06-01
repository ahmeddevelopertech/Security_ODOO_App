{
    'name': 'Security Management System',
    'version': '17.0.1.0.0',
    'category': 'Operations/Security',
    'summary': 'Comprehensive management for security and guarding companies',
    'description': """
Security Management System
==========================
- Sales & CRM for Security Services
- Site Survey & Costing
- Contract Management
- Manpower Planning & Rostering
- Guard Operations & Attendance
- Supervisor Visits & Patrols
- Incident Management
- Equipment & Uniform Management
- Billing & Profitability
    """,
    'author': 'Antigravity',
    'website': 'https://www.google.com',
    'depends': [
        'base',
        'crm',
        'sale_management',
        'hr',
        'account',
        'stock',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/security_data.xml',
        'data/ir_sequence_data.xml',
        'views/security_menus.xml',
        'views/dashboard_views.xml',
        'views/service_type_views.xml',
        'views/site_views.xml',
        'views/guard_post_views.xml',
        'views/hr_employee_views.xml',
        'views/site_survey_views.xml',
        'views/cost_sheet_views.xml',
        'views/crm_lead_views.xml',
        'views/contract_views.xml',
        'views/shift_template_views.xml',
        'views/roster_views.xml',
        'views/attendance_views.xml',
        'views/incident_views.xml',
        'views/supervisor_visit_views.xml',
        'views/custody_views.xml',
        'views/billing_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
