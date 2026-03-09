from odoo import models, fields, api
from odoo.exceptions import UserError


class PatentModel(models.Model):
    _name = "patent"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    flag_director = fields.Boolean(default=0)
    edit_rights = fields.Integer(default=0)

    active = fields.Boolean('Active', default=True)
    patent_title = fields.Text('Patent Title')
    patent_pi = fields.Text('Patent PI')
    patent_license = fields.Text('Patent License')
    user_id = fields.Many2one("res.users", default=lambda self: self.env.user)
    filed_date = fields.Date('Filed Date')
    granted_date = fields.Date('Granted Date')
    licensee_name = fields.Text('Licensee Name')
    patent_id = fields.Many2one("res.users", default=lambda self: self.env.user)
    faculty_id = fields.Many2one("faculty_information", default=lambda self: self.env.user.faculty_id)


    state = fields.Selection(
        string='State',
        selection=[('draft', 'Draft'), ('noric', 'NORIC'), ('approved', 'Approved'), ('cancelled', 'Cancelled')],
        default='draft', copy=False,
    )
    patent_status = fields.Selection(
        string='Patent Status',
        selection=[('filed', 'Filed'), ('granted', 'Granted'), ('licenced', 'Licenced')],
        default='filed',
    )
    # project_type = fields.Selection(
    #     string='Project Type',
    #     selection=[('research', 'Research'), ('industrial', 'Industrial')],
    #     default='research', copy=False,
    # )

    @api.model
    def create(self, vals):
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if user_record.appointment == 'director':
            vals['state'] = 'noric'
            vals['flag_director_patent'] = 1
        res = super(PatentModel, self).create(vals)
        return res

    def write(self, vals):
        res = super(PatentModel, self).write(vals)
        return res

    def action_approve(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)
        if record.state == 'noric' and user_record.appointment == 'director':
            record.state = 'approved'
            record.edit_rights = 1


        else:
            raise UserError("You are not allowed to approve document")

    def action_not_approve(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)
        if record.state == 'noric' and user_record.appointment == 'director':
            record.state = 'cancelled'
            record.edit_rights = 1

        else:
            raise UserError("You are not allowed to disapprove document")

    def action_process(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if record.state == 'draft':
            record.state = 'noric'
            record.flag_director = 1
            record.edit_rights = 1

        else:
            raise UserError("You are not allowed to disapprove document")


