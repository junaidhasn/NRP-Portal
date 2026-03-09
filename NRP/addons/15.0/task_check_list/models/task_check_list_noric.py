# -*- coding: utf-8 -*-

from odoo import models, fields, api


class NORICTask(models.Model):
    _inherit = 'research_project'

    @api.depends('task_checklist_noric')
    def checklist_progress_noric(self):
        total_len = self.env['task.checklist.noric'].search_count([])
        for rec in self:
            if total_len != 0:
                check_list_len = len(rec.task_checklist_noric)
                rec.checklist_progress_noric = (check_list_len * 100) / total_len
            else:
                rec.checklist_progress_noric = 0

    task_checklist_noric = fields.Many2many('task.checklist.noric', string='Check List')
    checklist_progress_noric = fields.Float(compute=checklist_progress_noric, string='Progress', store=True,
                                      default=0.0)
    max_rate_noric = fields.Integer(string='Maximum rate', default=100)


class TaskChecklistNORIC(models.Model):
    _name = 'task.checklist.noric'
    _description = 'Checklist for the Director NORIC'

    name = fields.Char(string='Name', required=True)
    description = fields.Char(string='Description')
