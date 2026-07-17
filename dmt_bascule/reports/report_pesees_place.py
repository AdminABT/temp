# -*- coding: utf-8 -*-
from odoo import api, fields, models


class ReportDmtBasculePeseesPlace(models.AbstractModel):
    _name = 'dmt_bascule.x_pesees_place'
    _description = 'Rapport pesées par emplacement et date'

    @api.model
    def _get_report_values(self, docids, data=None):
        wizard = self.env['dmt_bascule.pesees.report.wizard'].browse(docids).exists()
        if not wizard:
            return {
                'doc_ids': docids,
                'doc_model': 'dmt_bascule.pesees.report.wizard',
                'docs': wizard,
                'lines': [],
            }
        wizard.ensure_one()

        pesees = self.env['dmt_bascule.pesees'].search(wizard._get_pesees_domain())
        pesees = pesees.sorted(key=lambda r: r.date2 or r.date1 or fields.Datetime.now())

        def fmt_dt(dt, fmt):
            if not dt:
                return ''
            return fields.Datetime.context_timestamp(wizard, dt).strftime(fmt)

        def fmt_int(value):
            if value in (False, None):
                return ''
            try:
                return f"{int(value):,}".replace(',', ' ')
            except Exception:
                return str(value)

        lines = []
        total_entree = 0
        total_retour = 0

        for rec in pesees:
            # Regle metier demandee :
            # poids1 = pesee 1, poids2 = pesee 2
            # si pesee 1 > pesee 2 => sens R, sinon E (entree)
            poids1 = rec.poids1 or 0
            poids2 = rec.poids2 or 0
            sens = 'R' if poids1 > poids2 else 'E'

            ref_dt = rec.date2 or rec.date1
            net = abs(rec.net or (poids1 - poids2) or 0)

            if sens == 'R':
                total_retour += net
            else:
                total_entree += net

            lines.append({
                'numero': rec.name or '',
                'date': fmt_dt(ref_dt, '%d/%m/%Y'),
                'heure': fmt_dt(ref_dt, '%H:%M'),
                'date1': fmt_dt(rec.date1, '%d/%m/%Y'),
                'heure1': fmt_dt(rec.date1, '%H:%M'),
                'date2': fmt_dt(rec.date2, '%d/%m/%Y'),
                'heure2': fmt_dt(rec.date2, '%H:%M'),
                'sens': sens,
                'basculeid': rec.basculeid or rec.bascule_id or '',
                'vehicule': rec.vehicule or '',
                'client': rec.code_client.display_name if rec.code_client else '',
                'produit': rec.code_produit.display_name if rec.code_produit else '',
                'caracteristique': rec.code_caract.display_name if rec.code_caract else '',
                'qualite': rec.code_qualite.display_name if rec.code_qualite else '',
                'conditionnement': rec.code_condit.display_name if rec.code_condit else '',
                'emplacement': rec.code_emplac.display_name if rec.code_emplac else '',
                'transporteur': rec.nom_transp or '',
                'sous_traitant': rec.nom_sstrait or '',
                'contact': rec.nom_contact or '',
                'origine': rec.nom_origin or '',
                'destination': rec.nom_destin or '',
                'tac': rec.numtac or '',
                'pesee1': fmt_int(rec.poids1),
                'pesee2': fmt_int(rec.poids2),
                'poids': fmt_int(net),
                'net': fmt_int(rec.net),
                'comments': rec.comments or '',
                'state': dict(rec._fields['state'].selection).get(rec.state, rec.state or ''),
            })

        solde = total_entree - total_retour

        return {
            'doc_ids': docids,
            'doc_model': 'dmt_bascule.pesees.report.wizard',
            'docs': wizard,
            'lines': lines,
            'total_entree': fmt_int(total_entree),
            'total_retour': fmt_int(total_retour),
            'solde': fmt_int(solde),
            'date_label': fields.Date.to_string(wizard.date_pesee),
            'emplacement_name': wizard.code_emplac.display_name,
        }
