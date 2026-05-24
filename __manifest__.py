{
    'name': 'IT Equipment Management',
    'version': '19.0.1.0.0',
    'category': 'Assets',
    'author': 'IT Team',
    'license': 'AGPL-3',
    'depends': [
        'base',
        'hr',
        'account',
        'mail',
        'web',
    ],
    'data': [
        'security/security_groups.xml',
        'security/ir_model_access.xml',
        
        'data/equipment_category_data.xml',
        'data/equipment_status_data.xml',
        'data/cron_jobs.xml',
        
        'views/equipment_category_view.xml',
        'views/equipment_view.xml',
        'views/equipment_assignment_view.xml',
        'views/assignment_wizard_view.xml',
        'views/dashboard_view.xml',
        
        'views/actions.xml',
        
        'views/menu_items.xml',
        
        'reports/handover_report.xml',
        
        'data/warranty_expiry_template.xml',
        'data/handover_email_template.xml',
    ],
    'assets': {
        'web.assets_web': [
            'it_equipment_management/static/src/js/hello_hover_widget.js',
            'it_equipment_management/static/src/xml/hello_hover_widget.xml',
            'it_equipment_management/static/src/css/hello_hover_widget.css',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'images': ['static/description/icon.png'],
}
