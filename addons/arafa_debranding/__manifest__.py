{
    'name': 'Arafa Debranding',
    'version': '19.0.1.0.0',
    'category': 'Website',
    'summary': 'Remove Odoo branding from website and application',
    'description': """
        Removes all Odoo branding including:
        - "Powered by Odoo" footer text and logo
        - "Create a free website" link
        - Odoo meta tags (generator, twitter)
        - Backend window title
        - Backend login page branding
    """,
    'author': 'Arafa Development Team',
    'website': 'https://arafa-construction.com',
    'depends': ['website', 'web'],
    'data': [
        'views/website_debranding.xml',
        'views/backend_debranding.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'arafa_debranding/static/src/js/debranding.js',
        ],
        'web.assets_backend': [
            'arafa_debranding/static/src/js/backend_title.js',
        ],
    },
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
