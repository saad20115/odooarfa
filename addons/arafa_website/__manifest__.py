{
    'name': 'Arafa Website Customization',
    'version': '19.0.1.0.0',
    'category': 'Website',
    'summary': 'Visual identity and layout customizations for Arafa Construction website',
    'author': 'Arafa Development Team',
    'depends': ['website'],
    'data': [
        'views/topbar.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'arafa_website/static/src/scss/theme.scss',
        ],
    },
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
