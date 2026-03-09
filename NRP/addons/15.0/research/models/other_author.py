from odoo import api,fields, models


class OtherAuthorsModel(models.Model):
    _name = "other_author"

    name = fields.Char("Author Name")
    affiliated_organization= fields.Char("Affiliated Organization")
    remarks = fields.Text("Remarks")
    # user_id = fields.Many2one("res.users", default=lambda self: self.env.user)

