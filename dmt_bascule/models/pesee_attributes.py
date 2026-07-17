# -*- coding: utf-8 -*-

from odoo import models, fields


class caracteristique(models.Model):
    _name = 'dmt_bascule.caracteristique'
    _description = 'DMT Caracteristique'

    name  = fields.Char(
        string='Caracteristique',
    )
    active = fields.Boolean(string="Active",  default=True)
        
    _sql_constraints = [
        ('name_unique', 'unique(name)', 'La caractéristique doit être unique.'),
    ]


class qualite(models.Model):
    _name = 'dmt_bascule.qualite'
    _description = 'DMT Qualité'

    name  = fields.Char(
        string='Qualité',
    )
    active = fields.Boolean(string="Active",  default=True)
    
    _sql_constraints = [
        ('name_unique', 'unique(name)', 'La qualité doit être unique.'),
    ]
    
class producttype(models.Model):
    _name = 'dmt_bascule.producttype'
    _description = 'DMT Product Type'

    name  = fields.Char(
        string='Produit',
    )
    active = fields.Boolean(string="Active",  default=True)
    
    _sql_constraints = [
        ('name_unique', 'unique(name)', 'Le produit doit être unique.'),
    ]
    
class conditionnement(models.Model):
    _name = 'dmt_bascule.conditionnement'
    _description = 'DMT Conditionnement'

    name  = fields.Char(
        string='Conditionnement',
    )
    active = fields.Boolean(string="Active",  default=True)
    
    _sql_constraints = [
        ('name_unique', 'unique(name)', 'Le conditionnement doit être unique.'),
    ]
    
class emplacement(models.Model):
    _name = 'dmt_bascule.emplacement'
    _description = 'DMT Emplacement'

    name  = fields.Char(
        string='Emplacement',
    )
    active = fields.Boolean(string="Active",  default=True)
    
    _sql_constraints = [
        ('name_unique', 'unique(name)', 'L’emplacement doit être unique.'),
    ]
    
class TransportType(models.Model):
    _name = 'dmt_bascule.transporttype'
    _description = 'DMT Type de Transport'
    _order = 'sequence, name'

    sequence = fields.Integer(string='Séquence', default=10)
    name = fields.Char(string='Type de transport', required=True, index=True)
    active = fields.Boolean(string='Active', default=True)

    stock_direction = fields.Selection(
        [
            ('positive', 'Augmente le stock'),
            ('negative', 'Diminue le stock'),
            ('neutral', 'Sans impact stock'),
        ],
        string='Impact stock',
        required=True,
        default='positive',
        help='Détermine le signe du tonnage signé dans les mouvements de stock.',
    )

    report_section = fields.Selection(
        [
            ('entry', 'Entrée'),
            ('output', 'Sortie'),
            ('adjust_plus', 'Régularisation +'),
            ('adjust_minus', 'Régularisation -'),
            ('transfer_in', 'Transfert Entrée'),
            ('transfer_out', 'Transfert Sortie'),
            ('other', 'Autre'),
        ],
        string='Section rapport',
        required=True,
        default='entry',
        help='Classe le type de transport dans les rapports PDF/Excel.',
    )

    _sql_constraints = [
        ('name_unique', 'unique(name)', 'Le type de transport doit être unique.'),
    ]


class transportmode(models.Model):
    _name = 'dmt_bascule.transportmode'
    _description = 'DMT Transport Mode'

    _order = 'sequence, name'

    sequence = fields.Integer(default=10)
    name = fields.Char(string='Mode de transport', required=True, index=True)
    active = fields.Boolean(string='Active', default=True)

    _sql_constraints = [
        ('name_unique', 'unique(name)', 'Le mode de transport doit être unique.'),
    ]

class Destination(models.Model):
    _name = 'dmt_bascule.destination'
    _description = 'DMT Destination'
    _order = 'name'

    name = fields.Char(string='Destination', required=True, index=True)
    active = fields.Boolean(string='Active', default=True)

    _sql_constraints = [
        ('name_unique', 'unique(name)', 'La destination doit être unique.'),
    ]
    
    # ----------------------------------------------------------------------------------------------------
    # 1- ORM Methods (create, write, unlink)
    # ----------------------------------------------------------------------------------------------------

    # ----------------------------------------------------------------------------------------------------
    # 2- Constraints methods (_check_***)
    # ----------------------------------------------------------------------------------------------------

    # ----------------------------------------------------------------------------------------------------
    # 3- Compute methods (namely _compute_***)
    # ----------------------------------------------------------------------------------------------------

    # ----------------------------------------------------------------------------------------------------
    # 4- Onchange methods (namely onchange_***)
    # ----------------------------------------------------------------------------------------------------

    # ----------------------------------------------------------------------------------------------------
    # 5- Actions methods (namely action_***)
    # ----------------------------------------------------------------------------------------------------


    # ----------------------------------------------------------------------------------------------------
    # 6- CRONs methods
    # ----------------------------------------------------------------------------------------------------

    # ----------------------------------------------------------------------------------------------------
    # 7- Technical methods (name must reflect the use)
    # ----------------------------------------------------------------------------------------------------
