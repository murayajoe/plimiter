# -*- coding: utf-8 -*-
{
    'name': "POS Receipt & Bill Print Limiter Advance",
    'version': '19.0.1.0.1',
    'category': 'Sales',
    'sequence':15,
    'summary': "POS Receipt & Bill Print Limiter Advance restricts the number of times a receipt and bills can be printed in POS and POS Restaurant.",
    'license': 'OPL-1',
    'description': """
POS Receipt & Bill Print Limiter Advance lets you control how many times a receipt and bills can be printed in Odoo POS as well as in POS Restaurant.  
When the set limit is reached, a popup alert notifies the user and prevents further printing.
    """,
    'author': "RG",
    'maintainer': "RG",
    'support': "rahulgautam7r@gmail.com",
    'currency': 'USD',
    'price': '11.99',
    "images": ["static/description/banner.png"],
    'depends': ['base','point_of_sale','pos_restaurant'],
    'data': [
        'views/res_config_settings.xml',
    ],
    'assets' : {
        'point_of_sale._assets_pos' : [
            'rg_pos_receipt_print_limiter_advance/static/src/js/receipt_limiter.js',
        ]
    },
    'installable':True,
    'application':True
}

