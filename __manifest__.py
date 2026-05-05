{

    'name': 'Spotter Sale Order Approval',
    'version': '1.0',
    'application': True,
    'depends': ['base','mail','hr','product','sale','contacts','purchase'],
    'data':[
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'views/sale_order_views.xml',
    ]
}
