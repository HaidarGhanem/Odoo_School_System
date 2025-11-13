{
    'name': "School Management",
    'author': "Haidar Ghanem",
    'category': "Education",
    'version': '17.0.0.1.0',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',

        'data/hcode.xml',
        'data/invoices.xml',

        'views/menus/base_menu.xml',

        'views/years/years_view.xml',
        'views/years/years_action.xml',
        'views/years/years_menu.xml',

        'views/semesters/semesters_view.xml',
        'views/semesters/semesters_action.xml',
        'views/semesters/semesters_menu.xml',

        'views/grades/grades_view.xml',
        'views/grades/grades_action.xml',
        'views/grades/grades_menu.xml',

        'views/classes/classes_view.xml',
        'views/classes/classes_action.xml',
        'views/classes/classes_menu.xml',

        'views/subjects/subjects_view.xml',
        'views/subjects/subjects_action.xml',
        'views/subjects/subjects_menu.xml',

        'views/teachers/teachers_view.xml',
        'views/teachers/teachers_action.xml',
        'views/teachers/teachers_menu.xml',

        'views/tuition_fee/tuition_fee_view.xml',
        'views/tuition_fee/tuition_fee_action.xml',
        'views/tuition_fee/tuition_fee_menu.xml',

        'views/additional_fee/additional_fee_view.xml',
        'views/additional_fee/additional_fee_action.xml',
        'views/additional_fee/additional_fee_menu.xml',

        'views/students/students_view.xml',
        'views/students/students_action.xml',
        'views/students/students_menu.xml',

        'views/student_invoices/student_invoices_view.xml',
        'views/student_invoices/student_invoices_action.xml',
        'views/student_invoices/student_invoices_menu.xml',

        'views/daily_calendar/daily_calendar_view.xml',
        'views/daily_calendar/daily_calendar_action.xml',
        'views/daily_calendar/daily_calendar_menu.xml',

        'wizards/student_invoices_wizard.xml',

        'reports/students/student_credentials.xml',
        'reports/students/student_profile.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'edu_erp/static/src/css/students.css'
        ],
    },
    'application': True,
    'installable': True
}
