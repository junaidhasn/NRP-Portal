import base64

from odoo.addons.portal.controllers.portal import CustomerPortal, pager
from odoo.http import request
from odoo import http
import base64


class FacultyPublicationPortal(CustomerPortal):
    def _prepare_home_portal_values(self, counters):
        rtn = super(FacultyPublicationPortal, self)._prepare_home_portal_values(counters)
        rtn['publication_count'] = request.env['research_publication'].search_count([])
        rtn['project_count'] = request.env['research_project'].search_count([])
        rtn['training_count'] = request.env['faculty_training'].search_count([])
        rtn['achievement_count'] = request.env['award_achievement'].search_count([])
        rtn['patent_count'] = request.env['patent'].search_count([])
        return rtn

    # <----------------------TREE VIEW publications/ projects-------------------------->


    @http.route(['/faculty/publications'], type='http', website=True)
    def publication_list_view(self, **kw):

        publications = request.env['research_publication'].search([])
        vals = {'publications': publications, 'page_name': 'publication_list_view'}
        return request.render("research-portal.publication_list_view_portal", vals)

    @http.route(['/faculty/projects'], type='http', website=True)
    def project_list_view(self, **kw):

        projects = request.env['research_project'].search([])
        vals = {'projects': projects, 'page_name': 'project_list_view'}
        return request.render("research-portal.project_list_view_portal", vals)

    @http.route(['/faculty/trainings'], type='http', website=True)
    def training_list_view(self, **kw):

        trainings = request.env['faculty_training'].search([])
        vals = {'trainings': trainings, 'page_name': 'training_list_view'}
        return request.render("research-portal.training_list_view_portal", vals)

    @http.route(['/faculty/achievements'], type='http', website=True)
    def achievement_list_view(self, **kw):

        achievements = request.env['award_achievement'].search([])
        vals = {'achievements': achievements, 'page_name': 'achievement_list_view'}
        return request.render("research-portal.achievement_list_view_portal", vals)

    @http.route(['/faculty/patents'], type='http', website=True)
    def patent_list_view(self, **kw):

        patents = request.env['patent'].search([])
        vals = {'patents': patents, 'page_name': 'patent_list_view'}
        return request.render("research-portal.patent_list_view_portal", vals)

    # <----------------------TREE VIEW single publication/project-------------------------->
    @http.route('/faculty/publication/<int:publication_id>', type='http', auth='user', website=True)
    def publication_details(self, publication_id):
        publication = request.env['research_publication'].sudo().browse(publication_id)
        if not publication.exists():
            return request.render('website.404')
        return request.render('research-portal.publication_list_view_form', {
            'publication': publication,
            'page_name': 'publication_form_view'
        })

    @http.route('/faculty/project/<int:project_id>', type='http', auth='user', website=True)
    def project_details(self, project_id):
        project = request.env['research_project'].sudo().browse(project_id)
        if not project.exists():
            return request.render('website.404')
        return request.render('research-portal.project_list_view_form', {
            'project': project,
            'page_name': 'project_form_view'
        })

    @http.route('/faculty/training/<int:training_id>', type='http', auth='user', website=True)
    def training_details(self, training_id):
        training = request.env['faculty_training'].sudo().browse(training_id)
        if not training.exists():
            return request.render('website.404')
        return request.render('research-portal.training_list_view_form', {
            'training': training,
            'page_name': 'training_form_view'
        })

    @http.route('/faculty/achievement/<int:achievement_id>', type='http', auth='user', website=True)
    def achievement_details(self, achievement_id):
        achievement = request.env['award_achievement'].sudo().browse(achievement_id)
        if not achievement.exists():
            return request.render('website.404')
        return request.render('research-portal.achievement_list_view_form', {
            'achievement': achievement,
            'page_name': 'achievement_form_view'
        })

    @http.route('/faculty/patent/<int:patent_id>', type='http', auth='user', website=True)
    def patent_details(self, patent_id):
        patent = request.env['patent'].sudo().browse(patent_id)
        if not patent.exists():
            return request.render('website.404')
        return request.render('research-portal.patent_list_view_form', {
            'patent': patent,
            'page_name': 'patent_form_view'
        })

        # <-----------------Only saving data in DATABASE ---------------------->

    # ----------------------------------------------------------------------------------------------------
    @http.route(['/faculty/newform'], type='http', methods=["POST", "GET"], auth="user", website=True)
    def publication_new_form(self, **kw):
        sdgs = request.env['research_tag'].search([])
        faculty = request.env['faculty_information'].search([])
        other_author = request.env['other_author'].search([])

        if request.httprequest.method == "POST":
            list_sdg = request.httprequest.form.getlist('permit_id')
            final_ids = []
            for s in sdgs:
                if s.name in list_sdg:
                    final_ids.append(s.id)

            list_faculty = request.httprequest.form.getlist('author_id')
            author_ids = []
            for f in faculty:
                if f.name in list_faculty:
                    author_ids.append(f.id)

            list_other_faculty = request.httprequest.form.getlist('other_author_id')
            other_author_ids = []
            for f in other_author:
                if f.name in list_other_faculty:
                    other_author_ids.append(f.id)

            new_publication = request.env['research_publication'].create({

                "name": kw.get("name"),
                "title": kw.get("title"),
                "category": kw.get("category"),
                "abstract": kw.get("abstract"),
                "hjrs_category": kw.get("hjrs_category"),
                "doi": kw.get("doi"),
                "issn": kw.get("issn"),
                "year": kw.get("year"),
                "publisher": kw.get("publisher"),
                "volume": kw.get("volume"),
                "issue": kw.get("issue"),
                "pages": kw.get("pages"),
                "location": kw.get("location"),
                "affiliated_organization": kw.get("affiliated_organization"),
                "date": kw.get("date"),
                "impact_factor": kw.get("impact_factor"),
                "tag_ids": [(6, 0, final_ids)],
                "faculty_ids": [(6, 0, author_ids)],
                'other_ids': [(6, 0, other_author_ids)],
                "flag_hod": False,
                "state": 'draft',
                "edit_rights": 0

            })
            attached_files = request.httprequest.files.getlist('attachment0')

            publication = request.env['research_publication'].sudo().browse(new_publication.id)

            for attachment_new in attached_files:

                attached_file = base64.b64encode(attachment_new.read())

                request.env['ir.attachment'].sudo().create({
                    'name': attachment_new.filename,
                    'res_model': 'research_publication',
                    'res_id': new_publication.id,
                    'type': 'binary',
                    'res_field': 'attachment0',
                    'datas': attached_file,
                })
                publication.write({"attachment_name0": attachment_new.filename})

                attached_files = request.httprequest.files.getlist('attachment1')

                for attachment_new in attached_files:
                    attached_file = base64.b64encode(attachment_new.read())

                    request.env['ir.attachment'].sudo().create({
                        'name': attachment_new.filename,
                        'res_model': 'research_publication',
                        'res_id': new_publication.id,
                        'type': 'binary',
                        'res_field': 'attachment1',
                        'datas': attached_file,
                    })
                    publication.write({"attachment_name1": attachment_new.filename})

            # attached_files = request.httprequest.files.getlist('attachments')
            #
            # # print("=======================>", attached_files)
            # publication = request.env['research_publication'].sudo().browse(new_publication.id)
            # flag=0
            # for attachment_new in attached_files:
            #
            #     attached_file = base64.b64encode(attachment_new.read())
            #     # print("=======================>", attached_file)
            #     # attached_file = attachment.read()
            #     request.env['ir.attachment'].sudo().create({
            #         'name': attachment_new.filename,
            #         'res_model': 'research_publication',
            #         'res_id': new_publication.id,
            #         'type': 'binary',
            #         'res_field': 'attachment'+ str(flag),
            #         'datas': attached_file,
            #     })
            #     publication.write({"attachment_name"+ str(flag) :attachment_new.filename})
            #     flag = flag+1

            vals = {'page_name': 'new_form_view'}
            return request.redirect('/faculty/publications')
            # return request.render("research-portal.publication_list_view_portal", vals)

        else:
            return request.render("research-portal.new_publication_form_view_portal", {'sdgs': sdgs, 'faculty': faculty,
                                                                                       'other_author': other_author})

    @http.route(['/faculty/project/newform'], type='http', methods=["POST", "GET"], auth="user", website=True)
    def project_new_form(self, **kw):
        sdgs = request.env['research_tag'].search([])
        faculty = request.env['faculty_information'].search([])

        if request.httprequest.method == "POST":
            list_sdg = request.httprequest.form.getlist('permit_id')
            final_ids = []
            for s in sdgs:
                if s.name in list_sdg:
                    final_ids.append(s.id)
            list_faculty = request.httprequest.form.getlist('author_id')
            author_ids = []
            for f in faculty:
                if f.name in list_faculty:
                    author_ids.append(f.id)

            new_project = request.env['research_project'].create({
                "title": kw.get("title"),
                "funding_agency": kw.get("funding_agency"),
                "grant": kw.get("grant"),
                "project_cat": kw.get("project_cat"),
                "project_type": kw.get("project_type"),
                "project_scope": kw.get("project_scope"),
                "remarks": kw.get("remarks"),
                "hr_induction": kw.get("hr_induction"),
                "procurement": kw.get("procurement"),
                "project_status": 'inprogress',
                "tag_ids": [(6, 0, final_ids)],
                "faculty_ids": [(6, 0, author_ids)],

            })
            vals = {'page_name': 'project_new_form_view'}
            attached_files = request.httprequest.files.getlist('attachment0')

            project = request.env['research_project'].sudo().browse(new_project.id)

            for attachment_new in attached_files:

                attached_file = base64.b64encode(attachment_new.read())

                request.env['ir.attachment'].sudo().create({
                    'name': attachment_new.filename,
                    'res_model': 'research_project',
                    'res_id': new_project.id,
                    'type': 'binary',
                    'res_field': 'attachment0',
                    'datas': attached_file,
                })
                project.write({"attachment_name0": attachment_new.filename})

                attached_files = request.httprequest.files.getlist('attachment1')

                for attachment_new in attached_files:
                    attached_file = base64.b64encode(attachment_new.read())

                    request.env['ir.attachment'].sudo().create({
                        'name': attachment_new.filename,
                        'res_model': 'research_project',
                        'res_id': new_project.id,
                        'type': 'binary',
                        'res_field': 'attachment1',
                        'datas': attached_file,
                    })
                    project.write({"attachment_name1": attachment_new.filename})

            return request.redirect('/faculty/projects')
            # return request.render(, vals)

        else:
            return request.render("research-portal.new_project_form_view_portal", {'sdgs': sdgs, 'faculty': faculty})

    @http.route(['/faculty/training/newform'], type='http', methods=["POST", "GET"], auth="user", website=True)
    def training_new_form(self, **kw):
        if request.httprequest.method == "POST":
            request.env['faculty_training'].create({
                "title": kw.get("title"),
                "date_from": kw.get("date_from"),
                "date_to": kw.get("date_to"),
                "organization": kw.get("organization"),
                "remarks": kw.get("remarks"),
            })

            return request.redirect('/faculty/trainings')
        else:
            return request.render("research-portal.new_training_form_view_portal")

    @http.route(['/faculty/achievement/newform'], type='http', methods=["POST", "GET"], auth="user", website=True)
    def achievement_new_form(self, **kw):
        if request.httprequest.method == "POST":
            request.env['award_achievement'].create({
                "title": kw.get("title"),
                "type": kw.get("type"),
                "details": kw.get("details"),

            })

            return request.redirect('/faculty/achievements')
        else:
            return request.render("research-portal.new_achievement_form_view_portal")

    @http.route(['/faculty/patent/newform'], type='http', methods=["POST", "GET"], auth="user", website=True)
    def patent_new_form(self, **kw):
        if request.httprequest.method == "POST":
            request.env['patent'].create({
                "patent_title": kw.get("patent_title"),
                "patent_pi": kw.get("patent_pi"),
                "patent_license": kw.get("patent_license"),
                "patent_status": kw.get("patent_status"),

            })

            return request.redirect('/faculty/patents')
        else:
            return request.render("research-portal.new_patent_form_view_portal")

    # ------------------------------------------------------------------------------------------------
    @http.route('/faculty/delete/<int:publication_id>', type='http', auth='user', website=True)
    def delete_publication(self, publication_id):
        publication = request.env['research_publication'].sudo().browse(publication_id)
        if not publication.exists():
            return request.render('website.404')
        if publication.state in ['hod', 'dor', 'dou']:
            return request.redirect('/faculty/publications/?error=deletion_not_allowed')
        publication.unlink()
        return request.redirect('/faculty/publications/')

    @http.route('/faculty/project/delete/<int:project_id>', type='http', auth='user', website=True)
    def delete_project(self, project_id):
        project = request.env['research_project'].sudo().browse(project_id)
        if not project.exists():
            return request.render('website.404')
        if project.state in ['hod', 'dor', 'dou']:
            return request.redirect('/faculty/publications/?error=deletion_not_allowed')
        project.unlink()
        return request.redirect('/faculty/projects/')

    @http.route('/faculty/training/delete/<int:training_id>', type='http', auth='user', website=True)
    def delete_training(self, training_id):
        training = request.env['faculty_training'].sudo().browse(training_id)
        if not training.exists():
            return request.render('website.404')
        if training.state in ['hod', 'dor', 'dou']:
            return request.redirect('/faculty/publications/?error=deletion_not_allowed')
        training.unlink()
        return request.redirect('/faculty/trainings/')

    @http.route('/faculty/achievement/delete/<int:achievement_id>', type='http', auth='user', website=True)
    def delete_achievement(self, achievement_id):
        achievement = request.env['award_achievement'].sudo().browse(achievement_id)
        if not achievement.exists():
            return request.render('website.404')
        if achievement.state in ['hod', 'dor', 'dou']:
            return request.redirect('/faculty/achievement/?error=deletion_not_allowed')
        achievement.unlink()
        return request.redirect('/faculty/achievements/')

    @http.route('/faculty/patent/delete/<int:patent_id>', type='http', auth='user', website=True)
    def delete_patent(self, patent_id):
        patent = request.env['patent'].sudo().browse(patent_id)
        if not patent.exists():
            return request.render('website.404')
        if patent.state in ['director']:
            return request.redirect('/faculty/patent/?error=deletion_not_allowed')
        patent.unlink()
        return request.redirect('/faculty/patents/')

    # <-----------------Sendign to HOD ---------------------->

    # -------------------------------------------------------------------------------------------------
    @http.route(['/faculty/send_to_hod/<int:publication_id>'], type='http', methods=['GET'], auth='user', website=True)
    def send_publication_to_hod(self, publication_id):
        publication = request.env['research_publication'].sudo().browse(publication_id)
        if not publication.exists() or publication.state != 'draft':
            return request.render('website.404')
        publication.sudo().write({'state': 'hod', 'flag_hod': True, 'edit_rights': True})
        return request.redirect('/faculty/publications')

    @http.route(['/faculty/project/send_to_hod/<int:project_id>'], type='http', methods=['GET'], auth='user',
                website=True)
    def send_project_to_hod(self, project_id):
        project = request.env['research_project'].sudo().browse(project_id)
        if not project.exists() or project.state != 'draft':
            return request.render('website.404')
        project.sudo().write({'state': 'hod', 'flag_hod_project': True, 'edit_rights': True})
        return request.redirect('/faculty/projects')

    @http.route(['/faculty/training/send_to_hod/<int:training_id>'], type='http', methods=['GET'], auth='user',
                website=True)
    def send_training_to_hod(self, training_id):
        training = request.env['faculty_training'].sudo().browse(training_id)
        if not training.exists() or training.state != 'draft':
            return request.render('website.404')
        training.sudo().write({'state': 'hod', 'flag_training_hod': True, 'edit_rights': True})
        return request.redirect('/faculty/trainings')

    @http.route(['/faculty/achievement/send_to_hod/<int:achievement_id>'], type='http', methods=['GET'], auth='user',
                website=True)
    def send_achievement_to_hod(self, achievement_id):
        achievement = request.env['award_achievement'].sudo().browse(achievement_id)
        if not achievement.exists() or achievement.state != 'draft':
            return request.render('website.404')
        achievement.sudo().write({'state': 'hod', 'flag_award_hod': True, 'edit_rights': True})
        return request.redirect('/faculty/achievements')

    @http.route(['/faculty/patent/send_to_director/<int:patent_id>'], type='http', methods=['GET'], auth='user',
                website=True)
    def send_patent_to_director(self, patent_id):
        patent = request.env['patent'].sudo().browse(patent_id)
        if not patent.exists() or patent.state != 'draft':
            return request.render('website.404')
        patent.sudo().write({'state': 'noric', 'flag_director': True, 'edit_rights': True})
        return request.redirect('/faculty/patents')

    # <-------------------EDITING THE RECORD------------------>
    @http.route('/publication/other_author', type='http', auth='user', website=True)
    def add_publication_other_author(self, **kw):
        if request.httprequest.method == 'POST':
            new_publication = request.env['other_author'].create({
                "name": kw.get("name"),
                "affiliated_organization": kw.get("affiliated_organization"),
                "remarks": kw.get("remarks"),

            })
            return request.redirect('/faculty/newform')
        return request.render('research-portal.add_other_author_form')

    @http.route('/publication/modal', type='http', auth='user', website=True)
    def add_publication_other_author_modal(self, **kw):
        return request.render('research-portal.modal_subscription_form')


    @http.route('/faculty/edit_publication/<int:publication_id>', type='http', auth='user', website=True)
    def edit_publication_button(self, publication_id, **kw):

        sdgs = request.env['research_tag'].search([])
        faculty = request.env['faculty_information'].search([])
        other_author = request.env['other_author'].search([])
        publication = request.env['research_publication'].sudo().browse(publication_id)
        list_sdg = request.httprequest.form.getlist('permit_id')
        final_ids = [2, 3]
        for s in sdgs:
            if s.name in list_sdg:
                final_ids.append(s.id)

        list_faculty = request.httprequest.form.getlist('author_id')
        author_ids = []
        for f in faculty:
            if f.name in list_faculty:
                author_ids.append(f.id)

        list_other_faculty = request.httprequest.form.getlist('other_author_id')
        other_author_ids = []
        for f in other_author:
            if f.name in list_other_faculty:
                other_author_ids.append(f.id)

        if not publication.exists():
            return request.render('website.404')
        if publication.state != 'draft':
            return request.render('website.403')  # You can define a custom 403 template
        if request.httprequest.method == 'POST':
            data = request.params
            try:
                publication.write({

                    'name': data.get('name'),
                    'affiliated_organization': data.get('affiliated_organization'),
                    'title': data.get('title'),
                    'abstract': data.get('abstract'),
                    'year': data.get('year'),
                    # 'sdg': data.get('sdg'),
                    'publisher': data.get('publisher'),
                    'issn': data.get('issn'),
                    # 'tag_ids': [(6, 0, final_ids)],
                    'faculty_ids': [(6, 0, author_ids)],
                    'other_ids': [(6, 0, other_author_ids)],
                    'volume': data.get('volume'),
                    'issue': data.get('issue'),
                    'pages': data.get('pages'),
                    'location': data.get('location'),
                    'category': data.get('category'),
                    # 'attachment': data.get('attachment'),
                    # 'attachment_name': data.get('attachment_name'),
                    # 'attachment_two': data.get('attachment_two'),
                    # 'attachment_two_name': data.get('attachment_two_name'),
                    'date': data.get('date'),
                    'impact_factor': data.get('impact_factor'),
                    'hjrs_category': data.get('hjrs_category'),


                })

                return request.redirect('/faculty/publications')
            except Exception as e:
                print(str(e))

        return request.render('research-portal.edit_publication_template', {
            'publication': publication, 'faculty': faculty, 'other_author': other_author, 'sdgs': sdgs
        })

    @http.route('/faculty/project/edit_project/<int:project_id>', type='http', auth='user', website=True)
    def edit_project_button(self, project_id, **kw):

        project = request.env['research_project'].sudo().browse(project_id)
        sdgs = request.env['research_tag'].search([])
        faculty = request.env['faculty_information'].search([])

        list_sdg = request.httprequest.form.getlist('permit_id')
        final_ids = []
        for s in sdgs:
            if s.name in list_sdg:
                final_ids.append(s.id)

        list_faculty = request.httprequest.form.getlist('author_id')
        author_ids = []
        for f in faculty:
            if f.name in list_faculty:
                author_ids.append(f.id)

        if not project.exists():
            return request.render('website.404')
        if project.state != 'draft':
            return request.render('website.403')
        if request.httprequest.method == 'POST':
            data = request.params
            try:
                project.write({
                    "title": data.get("title"),
                    # "co_pi": data.get("co_pi"),
                    "funding_agency": data.get("funding_agency"),
                    "grant": data.get("grant"),
                    "project_type": data.get("project_type"),
                    "project_cat": data.get("project_cat"),
                    "project_scope": data.get("project_scope"),
                    "remarks": data.get("remarks"),
                    "hr_induction": data.get("hr_induction"),
                    "procurement": data.get("procurement"),
                    "project_status": data.get("project_status"),
                    "tag_ids": [(6, 0, final_ids)],
                    'faculty_ids': [(6, 0, author_ids)],

                })

                return request.redirect('/faculty/projects')
            except Exception as e:
                request._logger.error("Error updating project (ID: %s): %s" % (project.id, str(e)))

        return request.render('research-portal.edit_project_template',
                              {'project': project, 'faculty': faculty, 'sdgs': sdgs,

                               })

    @http.route('/faculty/training/edit_training/<int:training_id>', type='http', auth='user', website=True)
    def edit_training_button(self, training_id, **kw):
        training = request.env['faculty_training'].sudo().browse(training_id)

        if not training.exists():
            return request.render('website.404')
        if training.state != 'draft':
            return request.render('website.403')
        if request.httprequest.method == 'POST':
            data = request.params
            try:
                training.write({
                    "title": data.get("title"),
                    "organization": data.get("organization"),
                    "date_from": data.get("date_from"),
                    "date_to": data.get("date_to"),
                    "remarks": data.get("remarks"),

                })

                return request.redirect('/faculty/trainings')
            except Exception as e:
                request._logger.error("Error updating project (ID: %s): %s" % (training.id, str(e)))

        return request.render('research-portal.edit_training_template', {
            'training': training,
        })

    @http.route('/faculty/achievement/edit_achievement/<int:achievement_id>', type='http', auth='user', website=True)
    def edit_achievement_button(self, achievement_id, **kw):
        achievement = request.env['award_achievement'].sudo().browse(achievement_id)

        if not achievement.exists():
            return request.render('website.404')
        if achievement.state != 'draft':
            return request.render('website.403')
        if request.httprequest.method == 'POST':
            data = request.params
            try:
                achievement.write({
                    "title": data.get("title"),
                    "details": data.get("details"),
                    "type": data.get("type"),

                })

                return request.redirect('/faculty/achievements')
            except Exception as e:
                request._logger.error("Error updating project (ID: %s): %s" % (achievement.id, str(e)))

        return request.render('research-portal.edit_achievement_template', {
            'achievement': achievement,
        })

    @http.route('/faculty/patent/edit_patent/<int:patent_id>', type='http', auth='user', website=True)
    def edit_patent_button(self, patent_id, **kw):
        patent = request.env['patent'].sudo().browse(patent_id)

        if not patent.exists():
            return request.render('website.404')
        if patent.state != 'draft':
            return request.render('website.403')
        if request.httprequest.method == 'POST':
            data = request.params
            try:
                patent.write({
                    "patent_title": data.get("patent_title"),
                    "patent_pi": data.get("patent_pi"),
                    "patent_license": data.get("patent_license"),
                    "patent_status": data.get("patent_status"),

                })

                return request.redirect('/faculty/patents')
            except Exception as e:
                request._logger.error("Error updating project (ID: %s): %s" % (patent.id, str(e)))

        return request.render('research-portal.edit_patent_template', {
            'patent': patent,
        })

    # -------------------------------------------------------------------------------------------------

    @http.route('/faculty/info', type='http', auth='user', website=True)
    def faculty_info(self, **kw):
        faculty = request.env['faculty'].sudo().search([('user_id', '=', request.env.user.id)])
        if not faculty:
            return request.render('website.404')
        return request.render("your_module.faculty_info_template", {'faculty': faculty})

# -------------------------------------------------------------------------------------------------
