from odoo import http
from odoo.http import request
from odoo.exceptions import AccessError
from werkzeug.utils import redirect


class Publications(http.Controller):
    @http.route('/research/publication/tree/', type='http', auth="public")
    def research_publication(self, **kw):

        # action = self.env["ir.actions.actions"]._for_xml_id('research.research_publication_action')
        # return action
            #request.redirect('/http://localhost:8069/web#cids=1&amp;menu_id=72&amp;action=929&amp;model=research_publication&amp;view_type=kanban' % (action_id)))
        # view = self.env.ref('research.research_publication_tree')
        return {
            "type": "ir.actions.act_window",
            'view_mode': 'tree,form',
            "res_model": "research_publication",
            


        }

    # view = self.env.ref('sale.form_view_xml_id')
    # return {
    #     'type': 'ir.actions.act_window',
    #     'view_type': 'form',
    #     'view_mode': 'form',
    #     'res_model': 'sale.order.line',
    #     'views': [(view.id, 'form')],
    #     'view_id': view.id,
    #     'res_id': self.id,
    #     'context': self.env.context,
    # }

    # @http.route('/publication/save', website=True, auth='public')
    # def create_data(self, **kw):
    #     kw['flag_hod'] = True
    #     request.env['research_publication'].sudo().create(kw)
    #     return redirect('/faculty/tree_view')


    # @http.route('/faculty/tree_view', type='http', auth='user', website=True)
    # def faculty_tree_view(self, **kwargs):
    #     research_publication_data = request.env['research_publication'].search([])
    #     return request.render('research.faculty_research_publication_tree_template', {
    #         'research_publication_data': research_publication_data,
    #     })
    #
    # @http.route('/faculty/research_publication/<int:record_id>', type='http', auth='user', website=True)
    # def faculty_research_publication_detail(self, record_id, **kwargs):
    #     research_publication = request.env['research_publication'].browse(record_id)
    #     return request.render('research.faculty_research_publication_detail_template', {
    #         'research_publication': research_publication,
    #     })
    #
    # @http.route('/faculty/research_publication/<int:record_id>/delete', type='http', auth='user', website=True)
    # def faculty_research_publication_delete(self, record_id, **kwargs):
    #     user = request.env.user
    #     if user.has_group('research.research_group_faculty'):
    #         research_publication_model = request.env['research_publication'].sudo()
    #         record = research_publication_model.browse(record_id)
    #         if record:
    #             record.unlink()
    #         return redirect('/faculty/tree_view')
    #     else:
    #         raise AccessError("You do not have permission to delete the record.")
    #
    # @http.route('/landing_page', auth='public', website=True)
    # def show_landing_page(self, **kwargs):
    #     landing_page = request.env['custom.landing.page'].sudo().search([], limit=1)
    #     return http.request.render('research.landing_page_template', {
    #         'landing_page': landing_page,
    #     })
