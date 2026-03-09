# -*- coding: utf-8 -*-
{
    'name': "OXP",

    'summary': """
        Demo App for GED Talk
    """,

    'description': """
        Demo App for GED Talk
    """,

    'author': "Faisal",
    'website': "https://www.odoo.com",


    'category': 'Tutorial',
    'version': '0.1',


    'depends': ['base'],
    'application': True,
    'installable': True,
    'data': [
        'security/ir.model.access.csv',
        'views/todo_list.xml',
    ],
    'assets': {
        'web.assets_qweb': [
                'oxp/static/src/components/*/*.xml',
            ],
        'web.assets_backend':[
            'oxp/static/src/components/*/*.js',
            'oxp/static/src/components/*/*.xml',
            'oxp/static/src/components/*/*.scss',


        ],

    },

}
