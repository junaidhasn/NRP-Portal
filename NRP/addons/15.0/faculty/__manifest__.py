{
    'name': 'Faculty',
    'description': 'Research faculty management application',
    'depends':['base'],
    'data': [
        'security/ir.model.access.csv',
        'security/security.xml',
        'views/faculty_tree.xml',
        'views/faculty_form.xml',
        'views/faculty_action.xml',
        'views/faculty_menu.xml',
        'views/faculty_kanban.xml',


    ],
    'category' : 'Faculty My/Papers',
    'installable':True,
    'application':True,

}