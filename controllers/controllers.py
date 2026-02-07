# -*- coding: utf-8 -*-
# from odoo import http


# class AddCountryCreate(http.Controller):
#     @http.route('/add_country_create/add_country_create', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/add_country_create/add_country_create/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('add_country_create.listing', {
#             'root': '/add_country_create/add_country_create',
#             'objects': http.request.env['add_country_create.add_country_create'].search([]),
#         })

#     @http.route('/add_country_create/add_country_create/objects/<model("add_country_create.add_country_create"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('add_country_create.object', {
#             'object': obj
#         })

