{
    'name': 'Arafa Construction Theme',
    'version': '19.0.1.0.0',
    'category': 'Website',
    'summary': 'Custom theme for Arafa Construction (عرفة للإنشاءات)',
    'description': """
        Custom theme module for Arafa Construction company website.
        Implements brand identity including:
        - Primary color: #2563EB (Blue)
        - Secondary color: #B45309 (Amber/Gold)
        - Accent color: #34D399 (Emerald/Success)
        - Tajawal font for Arabic text
        - Inter font for English text
    """,
    'author': 'Arafa Development Team',
    'website': 'https://arafa.domain.com',
    'depends': ['website'],
    'data': [
        'views/assets.xml',
        'views/topbar.xml',
    ],
    'assets': {
        'web._assets_primary_variables': [
            ('prepend', 'theme_arafa/static/src/scss/primary_variables.scss'),
        ],
        'web.assets_frontend': [
            'theme_arafa/static/src/scss/theme.scss',
            'theme_arafa/static/src/js/animations.js',
        ],
    },
    'application': False,
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
