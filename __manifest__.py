# custom_addons/add_country_create/__manifest__.py

{
    'name': "Enable Create on Countries",
    'version': '18.0.1.0.0',
    'summary': "Shows the Create button on res.country list view",
    'description': """
        Small module to demonstrate view inheritance.
        Adds create="true" to countries tree view.
    """,
    'author': "Gbolahan",
    'website': "https://TheFifthlab.com",
    'category': 'Tools',
    'depends': ['base'],               # we inherit from base module (res.country)
    'data': [
        'views/res_country_views.xml',
    ],
    'demo': [],
    'installable': True,
    'auto_install': False,
    'application': False,              # not a full app with menu icon
    'license': 'LGPL-3',
}