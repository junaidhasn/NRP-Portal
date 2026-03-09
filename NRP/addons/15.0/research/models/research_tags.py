from odoo import models, fields


class TagsModel(models.Model):
    _name = "research_tag"

    name = fields.Char('Tags')
    title = fields.Char('Title')
    color = fields.Integer('Colour')
    image = fields.Binary(string="Image")
