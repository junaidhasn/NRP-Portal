from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError
from datetime import datetime


class ResearchPublicationsModel(models.Model):
    _name = "research_publication"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    edit_rights = fields.Boolean(default=0)
    flag_hod = fields.Boolean(default=0)
    flag_dor = fields.Boolean(default=0)
    flag_dou = fields.Boolean(default=0)

    active = fields.Boolean('Active', default='True')
    abstract = fields.Text('Abstract', required=True)
    name = fields.Text('Publication Title', required=True)
    title = fields.Text('Conference/Journal', required=True)
    category = fields.Selection(string='Publication Type', default='conference',
                                selection=[('conference', 'Conference'), ('journal', 'Journal')], required=True)
    category_graph = fields.Char()
    year = fields.Selection(string='Year',
                            selection=[('2015', '2015'), ('2016', '2016'), ('2017', '2017'), ('2018', '2018'),
                                       ('2019', '2019'),
                                       ('2020', '2020'), ('2021', '2021'), ('2022', '2022'), ('2023', '2023'),
                                       ('2024', '2024'), ('2025', '2025')],
                            readonly=True, default='2015')


    year_graph = fields.Char()
    issn = fields.Char('ISSN')
    doi = fields.Char('DOI')
    publisher = fields.Char('Publisher')
    volume = fields.Char('Volume')
    issue = fields.Char('Issue')
    pages = fields.Char('Pages')
    date = fields.Date('Conference Date')
    location = fields.Char('Conference Location')
    impact_factor = fields.Float(string='Impact Factor')
    user_id = fields.Many2one("res.users", default=lambda self: self.env.user)
    tag_ids = fields.Many2many("research_tag", string="Tags")
    faculty_ids = fields.Many2many("faculty_information", string="Authors")
    other_ids = fields.Many2many("other_author", string="Other Authors")

    attachment0 = fields.Binary(string="Attachment", attachment=True)
    attachment_name0 = fields.Char(string='Attachment Name')

    attachment1 = fields.Binary(string="Second Attachment", attachment=True)
    attachment_name1 = fields.Char(string='Attachment Name')

    jcrcategory = fields.Selection(string='JCR Category', default='biotechnology & applied microbiology',
                                   selection=[
                                       ('biotechnology & applied microbiology',
                                        'Biotechnology & Applied Microbiology'),
                                       (' cardiac & cardiovascular systems',
                                        ' Cardiac & Cardiovascular Systems')
                                       , ('computer science, Computer Science',
                                          'Computer Science, Information Systems'),
                                       (
                                           'engineering, multidisciplinary',
                                           '  Engineering, Multidisciplinary')
                                       , ('immunology', 'Immunology'),
                                       (' instruments & instrumentation', ' Instruments & Instrumentation'),
                                       (
                                           'metallurgy & metallurgical engineering',
                                           'Metallurgy & Metallurgical Engineering')
                                       , ('ophthalmology', 'Ophthalmology'),
                                       (' physics, multidisciplinary', ' Physics, Multidisciplinary')
                                       , ('radiology, nuclear medicine & medical imaging',
                                          '    Radiology, Nuclear Medicine & Medical Imaging')])


    department = fields.Selection(related='user_id.department', store=True)
    appointment = fields.Selection(related='user_id.appointment', store=True)
    attachment_ids = fields.Many2many('ir.attachment', 'car_rent_checklist_ir_attachments_rel',
                                      'rental_id', 'attachment_id', string="Attachments",
                                      help="Images of the vehicle before contract/any attachments")

    affiliated_organization = fields.Char('Afflitiated Organization')

    hjrs_category = fields.Selection(string='HJRS Category', default='w',
                                     selection=[('w', 'W'), ('x', 'X'), ('y', 'Y')], required=True)

    state = fields.Selection(string='Status',

                             selection=[('draft', 'Draft'), ('hod', 'HoD'), ('dor', 'DoR'), ('approved', 'Approved'),
                                        ('cancelled', 'Cancelled')],
                             readonly=True, track_visibility='onchange', default='draft')



    @api.onchange("faculty_ids")
    def _onchange_faculty_ids(self):
        faculty_ids_list = []
        for f in self.faculty_ids:
            faculty_ids_list.append(f)

    @api.model
    def create(self, vals):
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if user_record.appointment == 'hod':
            vals['state'] = 'hod'
            vals['flag_hod'] = 1
        elif user_record.appointment == 'dor':
            vals['state'] = 'dor'
            vals['flag_dor'] = 1
        # elif user_record.appointment == 'dou':
        #     vals['state'] = 'dou'
        #     vals['flag_dou'] = 1

        vals['year_graph'] = vals.get('year')
        vals['category_graph'] = vals.get('category')
        res = super(ResearchPublicationsModel, self).create(vals)
        return res

    def write(self, vals):

        if 'category' in vals:
            vals['category_graph'] = vals.get('category')
        if 'year' in vals:
            vals['year_graph'] = vals.get('year')
        res = super(ResearchPublicationsModel, self).write(vals)
        return res

    def action_forward(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if record.state == 'draft':
            record.state = 'hod'
            record.flag_hod = 1
            record.edit_rights = 1



        elif record.state == 'hod' and user_record.appointment == 'hod':
            record.state = 'dor'
            # record.flag_hod = 0
            record.flag_dor = 1
            record.edit_rights = 1




        # elif record.state == 'dor' and user_record.appointment == 'dor':
        #     record.state = 'dou'
        #     record.flag_dou = 1
        #     record.edit_rights = 1

        else:
            raise UserError("You are not allowed to process document")

        return True

    """
    def action_backward(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if record.state == 'dou' and user_record.appointment == 'dou':
            record.state = 'dor'
            record.flag_dor = True


        elif record.state == 'dor' and user_record.appointment == 'dor':

            record.state = 'hod'
            record.flag_hod = True


        elif record.state == 'hod' and user_record.appointment == 'hod':
            record.state = 'hod'
            record.active = False



        else:
            raise UserError("You are not allowed to process document")

        return True
    """

    def action_approve(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)
        if record.state == 'dor' and user_record.appointment == 'dor':
            record.state = 'approved'
            # record.flag_hod = False
            # record.flag_dor = False
            record.edit_rights = 1

        else:
            raise UserError("You are not allowed to approve document")

    def action_not_approve(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)
        if record.state == 'dor' and user_record.appointment == 'dor':
            record.state = 'cancelled'
            # record.flag_hod = False
            # record.flag_dor = False
            record.edit_rights = 1

        else:
            raise UserError("You are not allowed to approve document")

    def my_count(self):
        count = 0
        records = self.env['research_publication'].search([])
        for record in records:
            if record.state == "approved":
                count = count + 1

        return count

    # @api.depends('tag_ids')
    # def _compute_display_image(self):
    #     for record in self:
    #         for tag in record.tag_ids:
    #             if record.tag_ids:
    #                 record.display_image = record.tag_ids[0].image
    #             else:
    #                 record.display_image = False
