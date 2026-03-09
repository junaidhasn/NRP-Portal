from odoo import api, fields, models


class FacultyPublicationDataModel(models.Model):
    _inherit = "faculty_information"

    user_ids = fields.One2many('res.users', 'faculty_id')
    primary_author = fields.Boolean("Primary Author")
    publication_ids = fields.Many2many("research_publication")
    project_ids = fields.Many2many("research_project")
    # department = fields.Selection(related='faculty_id.department', readonly=False, store=True)
    # edit_rights = fields.Boolean(related=project_ids.edit_rights,readonly=True, store=True)
    training_ids = fields.One2many("faculty_training", "faculty_id")
    achievement_ids = fields.One2many("award_achievement", "faculty_id")
    faculty_ids = fields.One2many("patent", "faculty_id")
