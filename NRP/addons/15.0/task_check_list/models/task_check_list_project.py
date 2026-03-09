# -*- coding: utf-8 -*-

from odoo import models, fields, api


class projectHoDTask(models.Model):
    _inherit = 'research_project'

    @api.depends('task_checklist_hod_project')
    def checklist_progress_hod_project(self):
        total_len = self.env['task.checklist.hod.project'].search_count([])
        for rec in self:
            if total_len != 0:
                check_list_len = len(rec.task_checklist_hod_project)
                rec.checklist_progress_hod_project = (check_list_len * 100) / total_len
            else:
                rec.checklist_progress_hod_project = 0

    task_checklist_hod_project = fields.Many2many('task.checklist.hod.project', string='Check List')
    checklist_progress_hod_project = fields.Float(compute=checklist_progress_hod_project, string='Progress', store=True,
                                                  default=0.0)
    max_rate_hod_project = fields.Integer(string='Maximum rate', default=100)


class TaskChecklisthodProject(models.Model):
    _name = 'task.checklist.hod.project'
    _description = 'Checklist for the task'

    name = fields.Char(string='Name', required=True)
    description = fields.Char(string='Description')
