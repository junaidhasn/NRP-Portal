from odoo import api,fields, models


class ResearchUsersModel(models.Model):
    _inherit = "res.users"

    faculty_id = fields.Many2one("faculty_information", store=True)
    publication_ids = fields.One2many("research_publication", "user_id")
    project_ids = fields.One2many("research_project","user_id")
    training_ids = fields.One2many("faculty_training", "training_id")
    achievement_ids = fields.One2many("award_achievement", "achievement_id")
    patent_ids = fields.One2many("patent", "patent_id")

    department = fields.Selection(related='faculty_id.department', readonly=False, store=True)
    appointment = fields.Selection(related='faculty_id.appointment', readonly=False, store=True)