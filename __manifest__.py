{
    'name': 'Website Cart Recovery',
    'version': '19.0.1.0.0',
    'category': 'Website/eCommerce',
    'summary': 'Automated abandoned cart email recovery sequence',
    'depends': ['website_sale', 'marketing_automation', 'mass_mailing'],
    'data': [
        'security/ir.model.access.csv',
        'data/mail_template_data.xml',
        'data/ir_cron_data.xml',
        'data/automated_action_data.xml',
        'views/sale_order_views.xml',
        'views/res_config_settings_views.xml',
    ],
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}