# -*- coding: utf-8 -*-
from odoo import fields, models


class Destination(models.Model):
    _name = 'dmt_bascule.destination'
    _description = 'DMT Destination'
    _order = 'name'

    name = fields.Char(string='Destination', required=True, index=True)
    active = fields.Boolean(string='Active', default=True)

    _sql_constraints = [
        ('name_unique', 'unique(name)', 'La destination doit être unique.'),
    ]
