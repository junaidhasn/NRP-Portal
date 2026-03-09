{
    'name': 'Research Application',
    'description': 'Research papers management application',
    'depends': ['mail', 'board','account','faculty'],

    'data': [
        'security/ir.model.access.csv',
        'security/security.xml',
        'views/research_action.xml',
        'views/research_menu.xml',
        'views/research_tree.xml',
        'views/research_form.xml',
        'views/research_dashboard.xml',
        'views/kanban.xml',
        'views/search.xml',
        'views/project_tree.xml',
        'views/project_form.xml',
        'views/project_kanban.xml',
        'views/project_search.xml',
        'views/profile_tree.xml',
        # 'views/profile_form.xml',
        'views/profile_form_second.xml',
        'views/training_tree.xml',
        'views/training_form.xml',
        'views/training_kanban.xml',
        'views/training_search.xml',
        'views/awards_form.xml',
        'views/awards_tree.xml',
        'views/award_search.xml',
        'views/tag_tree.xml',
        'views/faculty_tree_inherited.xml',
        'views/faculty_form_inherited.xml',
        'views/other_tree.xml',
        'views/patent_form.xml',
        'views/patent_tree.xml',
        'views/tag_kanban.xml',

    ],
    'category': 'Research Publication/Papers',
    'installable': True,
    'application': True,

    'assets': {
        'web.assets_qweb': [
            'research/static/src/components/todo_list/*.xml',
            'research/static/src/js/*.xml',

        ],
        'web.assets_backend': [
            'research/static/src/components/todo_list/*.js',
            'research/static/src/components/todo_list/*.xml',
            'research/static/src/js/*.js',
            'research/static/src/js/*.xml',
            'https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.0/chart.umd.min.js',

        ],


    },

}
