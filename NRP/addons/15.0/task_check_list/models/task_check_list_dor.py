# -*- coding: utf-8 -*-

from odoo import models, fields, api


class DorTask(models.Model):
    _inherit = 'research_publication'

    @api.depends('task_checklist_dor')
    def checklist_progress_dor(self):
        total_len = self.env['task.checklist.dor'].search_count([])
        for rec in self:
            if total_len != 0:
                check_list_len = len(rec.task_checklist_dor)
                rec.checklist_progress_dor = (check_list_len * 100) / total_len
            else:
                rec.checklist_progress_dor = 0

    task_checklist_dor = fields.Many2many('task.checklist.dor', string='Check List')
    checklist_progress_dor = fields.Float(compute=checklist_progress_dor, string='Progress', store=True,
                                      default=0.0)
    max_rate_dor = fields.Integer(string='Maximum rate', default=100)


class TaskChecklistDor(models.Model):
    _name = 'task.checklist.dor'
    _description = 'Checklist for the task'

    name = fields.Char(string='Name', required=True)
    description = fields.Char(string='Description')
