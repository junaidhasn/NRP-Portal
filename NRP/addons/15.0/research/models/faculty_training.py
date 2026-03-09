from odoo import models, fields, api
from odoo.exceptions import UserError


class TrainingModel(models.Model):
    _name = "faculty_training"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    flag_training_hod = fields.Boolean(default=0)
    flag_training_dor = fields.Boolean(default=0)
    flag_training_dou = fields.Boolean(default=0)
    edit_rights = fields.Integer(default=0)

    active = fields.Boolean('Active', default=True)
    organization = fields.Text("Organization Attended")
    date_from = fields.Date("From")
    date_to = fields.Date("To")
    title = fields.Text("Training Title")
    remarks = fields.Text("Remarks")

    user_id = fields.Many2one("res.users", default=lambda self: self.env.user)
    training_id = fields.Many2one("res.users", default=lambda self: self.env.user)
    faculty_id = fields.Many2one("faculty_information", default=lambda self: self.env.user.faculty_id)
    department = fields.Selection(related='user_id.department', store=True)
    appointment = fields.Selection(related='user_id.appointment', store=True)

    state = fields.Selection(
        string='State',
        selection=[('draft', 'Draft'), ('hod', 'HoD'), ('dor', 'DoR'), ('approved', 'Approved'),
                   ('cancelled', 'Cancelled')],
        default='draft', copy=False,
    )

    @api.model
    def create(self, vals):
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if user_record.appointment == 'hod':
            vals['state'] = 'hod'
            vals['flag_training_hod'] = 1
        elif user_record.appointment == 'dor':
            vals['state'] = 'dor'
            vals['flag_training_dor'] = 1
        # elif user_record.appointment == 'dou':
        #     vals['state'] = 'dou'
        #     vals['flag_training_dou'] = 1

        res = super(TrainingModel, self).create(vals)
        return res

    # def write(self, vals):
    #     res = super(TrainingModel, self).write(vals)
    #     return res

    def action_forward(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)

        if record.state == 'draft':
            record.state = 'hod'
            record.flag_training_hod = 1
            record.edit_rights = 1

        elif record.state == 'hod' and user_record.appointment == 'hod':
            record.state = 'dor'
            # record.flag_hod = 0
            record.flag_training_dor = 1
            record.edit_rights = 1

        # elif record.state == 'dor' and user_record.appointment == 'dor':
        #     record.state = 'dou'
        #     record.flag_training_dou = 1
        #     record.edit_rights = 1

        else:
            raise UserError("You are not allowed to process document")

        return True

    def action_approve(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)
        if record.state == 'dor' and user_record.appointment == 'dor':
            record.state = 'approved'
            # record.flag_training_hod = False
            # record.flag_training_dor = False
            record.edit_rights = 1

        else:
            raise UserError("You are not allowed to approve document")

    def action_not_approve(self):
        record = self.browse(self.id)
        user = self.env.uid
        user_record = self.env['res.users'].browse(user)
        if record.state == 'dor' and user_record.appointment == 'dor':
            record.state = 'cancelled'
            # record.flag_training_hod = False
            # record.flag_training_dor = False
            record.edit_rights = 1

        else:
            raise UserError("You are not allowed to approve document")

    def my_count(self):
        count = 0
        records = self.env['faculty_training'].search([])
        for record in records:
            if record.state == "approved":
                count = count + 1

        return count