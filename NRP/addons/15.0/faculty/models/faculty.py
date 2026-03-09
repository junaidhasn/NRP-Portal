from odoo import api,fields, models
from odoo.exceptions import UserError, ValidationError
from datetime import datetime


class FacultyModel(models.Model):
    _name = "faculty_information"
    edit_rights = fields.Boolean(default=0)


    faculty_image = fields.Image("Photograph")
    active = fields.Boolean('Active',default='True')
    name = fields.Char('Name',required=True)
    nims = fields.Integer('NIMS #',required=True)
    department = fields.Selection(string='Department',
        selection=[('electrical', 'Electrical'), ('mechanical', 'Mechanical'), ('civil', 'Civil'),
                    ('computer_science', 'Computer Science'),('computer_engineering', 'Computer Engineering'),('nusash', 'NUSASH')],
                    help="Type is used to separate Leads and Opportunities")
    appointment = fields.Selection(string='Appointment',
        selection=[('professor', 'Professor'), ('hod', 'HoD'), ('dor', 'DoR'),
                  ('dou', 'DoU'), ('admin', 'Admin'), ('director', 'Director')],
        default='professor', copy=False,
        help="Type is used to separate Leads and Opportunities")

    designation = fields.Selection(string='Designation',
                                   selection=[('hod', 'HOD'), ('professor', 'Professor'),
                                              ('assistant professor', 'Assistant Professor'),
                                              ('associate professor', 'Associate Professor'),
                                              ('lecture', 'Lecturer'),('director', 'Director'),('dor', 'DOR'),('dgnoric', 'DGNORIC'),],
                                   default='assistant professor', copy=False,
                                   help="Type is used to separate Leads")













