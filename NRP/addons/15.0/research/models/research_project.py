from odoo import models, fields, api
from odoo.exceptions import UserError


class ProjectsModel(models.Model):
    _name = "research_project"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    flag_director = fields.Boolean(default=0)
    flag_hod_project = fields.Boolean(default=0)
    edit_rights = fields.Integer(default=0)

    active = fields.Boolean('Active', default=True)
    title = fields.Text('Project Title')
    # co_pi = fields.Text('Co-PI')
    funding_agency = fields.Text('Funding Agency')
    grant = fields.Text('Grant')

    date_of_submission = fields.Date('Date of Submission')
    date_of_award = fields.Date('Date of Award')
    total_budget = fields.Float(string='Total Budget (PKR in mil)')
    budget_received = fields.Float(string='Budget Received(PKR in mil)')
    tag_ids = fields.Many2many("research_tag", string="Tags")

    hr_induction = fields.Text('HR Induction')
    procurement = fields.Text('Procurement')
    user_id = fields.Many2one("res.users", default=lambda self: self.env.user)
    # name = fields.Char(related='user_id.partner_id.name', store=True)
    faculty_ids = fields.Many2many("faculty_information")
    department = fields.Selection(related='user_id.department', store=True)
    appointment = fields.Selection(related='user_id.appointment', store=True)

    remarks = fields.Text('Remarks')

    attachment0 = fields.Binary(string="Attachment", attachment=True)
    attachment_name0 = fields.Char(string='Attachment Name')

    attachment1 = fields.Binary(string="Second Attachment", attachment=True)
    attachment_name1 = fields.Char(string='Attachment Name')





    



    state = fields.Selection(
        string='State',
        selection=[('draft', 'Draft'),('hod','HoD'), ('noric', 'NORIC'), ('approved', 'Approved'), ('cancelled', 'Cancelled')],
        default='draft', copy=False,
    )
    project_status = fields.Selection(
        string='Project Status',
        selection=[('inprogress', 'Under Review at NORIC'),('submitted', 'Submitted to Funding Agency'), ('granted', 'Granted'),('rejected', 'Rejected')],
        default='inprogress',
    )
    project_type = fields.Selection(
        string='Project Type',
        selection=[('research', 'Research'), ('industrial', 'Industrial')],
        default='research', copy=False,
    )
    project_scope = fields.Selection(
        string='Project Scope',
        selection=[('national', 'National'), ('international', 'International')],
        default='national', copy=False,
    )
    project_cat = fields.Selection(
        string='Project Category',
        selection=[('defense', 'Defense'),('hec', 'HEC'),('psf', 'PSF'),('other', 'Other')],
        default='psf',readonly=True,
    )


    @api.model
    def create(self, vals):
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if user_record.appointment == 'hod':
            vals['state'] = 'hod'
            vals['flag_hod_project'] = 1
        res = super(ProjectsModel, self).create(vals)
        return res

    def write(self, vals):
        res = super(ProjectsModel, self).write(vals)
        return res



    def action_approve(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)
        if record.state == 'noric' and user_record.appointment == 'director':
            record.state = 'approved'


        else:
            raise UserError("You are not allowed to approve document")

    def action_not_approve(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)
        if record.state == 'noric' and user_record.appointment == 'director':
            record.state = 'cancelled'

        else:
            raise UserError("You are not allowed to disapprove document")

    def action_process(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if record.state == 'draft':
            record.state = 'hod'
            record.flag_hod_project = 1
            record.edit_rights = 1

        elif record.state == 'hod' and user_record.appointment == 'hod':
            record.state = 'noric'
            record.flag_director = 1
            record.edit_rights = 1

        else:
            raise UserError("You are not allowed to disapprove document")

    def my_count(self):
        count = 0
        records = self.env['research_project'].search([])
        for record in records:
            if record.state == "approved":
                count = count + 1


        return count
