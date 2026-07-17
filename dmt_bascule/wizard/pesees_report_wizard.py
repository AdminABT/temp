# -*- coding: utf-8 -*-
from datetime import datetime, time

import pytz

from odoo import api, fields, models, _
from odoo.exceptions import UserError


class DmtBasculePeseesReportWizard(models.TransientModel):
    _name = 'dmt_bascule.pesees.report.wizard'
    _description = 'Assistant rapport pesées par emplacement et date'

    date_pesee = fields.Date(
        string='Date',
        required=True,
        default=fields.Date.context_today,
    )
    code_emplac = fields.Many2one(
        comodel_name='dmt_bascule.emplacement',
        string='Emplacement',
        required=True,
    )
    include_inactive = fields.Boolean(
        string='Inclure les pesées archivées',
        default=False,
    )

    def _get_utc_day_bounds(self):
        """Return UTC naive datetime string bounds for selected local day."""
        self.ensure_one()
        user_tz_name = self.env.user.tz or 'UTC'
        user_tz = pytz.timezone(user_tz_name)

        local_start = user_tz.localize(datetime.combine(self.date_pesee, time.min))
        local_end = user_tz.localize(datetime.combine(self.date_pesee, time.max)).replace(microsecond=0)

        utc_start = local_start.astimezone(pytz.UTC).replace(tzinfo=None)
        utc_end = local_end.astimezone(pytz.UTC).replace(tzinfo=None)
        return fields.Datetime.to_string(utc_start), fields.Datetime.to_string(utc_end)

    def _get_pesees_domain(self):
        self.ensure_one()
        start_dt, end_dt = self._get_utc_day_bounds()
        domain = [
            ('code_emplac', '=', self.code_emplac.id),
            '|',
                '&', ('date1', '>=', start_dt), ('date1', '<=', end_dt),
                '&', ('date2', '>=', start_dt), ('date2', '<=', end_dt),
        ]
        if not self.include_inactive:
            domain.insert(0, ('active', '=', True))
        return domain

    def action_print_report(self):
        self.ensure_one()
        pesees = self.env['dmt_bascule.pesees'].search(self._get_pesees_domain(), limit=1)
        if not pesees:
            raise UserError(_(
                "Aucune pesée trouvée pour l'emplacement '%s' à la date du %s."
            ) % (self.code_emplac.display_name, fields.Date.to_string(self.date_pesee)))

        return self.env.ref(
            'dmt_bascule.action_report_pesees_place'
        ).report_action(self)
