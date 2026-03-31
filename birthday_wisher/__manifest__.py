# -*- coding: utf-8 -*-
{
    'name': 'Customer Birthday Wisher',
    'version': '1.0.0',
    'category': 'Sales/CRM',
    'summary': 'Track customer birthdays and send automated email greetings',
    'description': """
Customer Birthday Wisher
========================
- Add birthday field to contacts
- See today's birthdays on a simple dashboard
- Automated daily email greetings
- Birthday list in menu
    """,
    'author': 'Odoo Circle',
    'website': 'https://odoocircle.com',
    'license': 'OPL-1',
    'depends': ['base', 'mail', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'data/birthday_cron.xml',
        'data/birthday_email_template.xml',
        'views/res_partner_views.xml',
        'views/birthday_menu.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    "images":["static/description/banner.png"],
}
