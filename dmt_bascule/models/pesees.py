# -*- coding: utf-8 -*-

from odoo import models, fields


class pesees(models.Model):
    _name = 'dmt_bascule.pesees'
    _description = 'DMT Pesées'

    name = fields.Char( string='Numéro de Pesée',)
    
    active = fields.Boolean(
        string="Active", 
        default=True
    )
    
    state = fields.Selection( 
        string='statut',selection=[
                ('out','Pesée double'), 
                ('in-out','Pesée unique'), 
            ], 
        )
    
    bascule_id = fields.Integer( string='Bascule id',)
    basculeid = fields.Integer( string='basculeid',)
    reex = fields.Char( string='Reex',)
    
    code_client = fields.Many2one(
        string='Client',
        comodel_name='res.partner',
        required=True,
    )
    code_produit = fields.Many2one(
        string='Produit',
        comodel_name='dmt_bascule.producttype',
        required=True,
    )
    code_caract = fields.Many2one(
        string='Caracteristique',
        comodel_name='dmt_bascule.caracteristique',
        required=True,
    )
    code_qualite = fields.Many2one(
        string='Qualité',
        comodel_name='dmt_bascule.qualite',
        required=True,
    )
    code_condit = fields.Many2one(
        string='Conditionnement',
        comodel_name='dmt_bascule.conditionnement',
        required=True,
    )
    code_emplac = fields.Many2one(
        string='Emplacement',
        comodel_name='dmt_bascule.emplacement',
        required=True,
    )

    vehicule = fields.Char( string='vehiculeid',)
    
    nom_transp = fields.Char( string='Transporteur',)
    nom_sstrait = fields.Char( string='Sous-traitant',)
    nom_origin = fields.Char( string='Origine',)
    nom_destin = fields.Char( string='Destination',)
    numtac = fields.Char( string='N° TAC',)
    poids_acquit = fields.Char( string='poids_acquit',)
    nom_contact = fields.Char( string='Contact',)
    tare1 = fields.Integer( string='Tare véhicule entrée',)
    poids1 = fields.Integer( string='Poids entreé',)
    dsd1 = fields.Char( string='DSD entrée',)
    date1 = fields.Datetime( string='Date pesée entrée',)
    tare2 = fields.Integer( string='Tare véhicule sortie',)
    poids2 = fields.Integer( string='Poids sortie',)
    dsd2 = fields.Char( string='DSD sortie',)
    date2 = fields.Datetime( string='Date pesée sortie',)
    brut = fields.Integer( string='Poids Max',)
    tare = fields.Integer( string='Poids Min',)
    net = fields.Integer( string='Poids Diff',)
    comments = fields.Char( string='Commentaires',)
    datecrea = fields.Datetime( string='Date de creéation',)
    datemodif = fields.Datetime( string='Date de modification',)
    nom_modifiedby = fields.Char( string='Modifié par',)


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
