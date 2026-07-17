# -*- coding: utf-8 -*-
{
    'name': "dmt_bascule",

    'version': '1.0',
    'category': 'customization',
    'description': "Customization for DMT Integration Peseees",
    'author': 'Sébastien Lambert',
    'depends': [
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/transport_reference_data.xml',
        'reports/report_pesees_place.xml',
        'views/pesees.xml',
        'views/res_partner.xml',
        'views/pesee_attributes.xml',
        'views/pesees_report_wizard_views.xml',
        'views/menus.xml',
    ],

    'application': False,
    'license': 'LGPL-3',
}

