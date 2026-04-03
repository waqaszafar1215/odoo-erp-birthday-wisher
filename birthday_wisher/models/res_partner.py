# -*- coding: utf-8 -*-
from odoo import api, fields, models
import logging
from datetime import date
import email

_logger = logging.getLogger(__name__)


class ResPartner(models.Model):
    _inherit = 'res.partner'

    birthday = fields.Date(string='Birthday')

    birthday_day = fields.Integer(
        string='Birth Day', compute='_compute_birthday_parts', store=True)
    birthday_month = fields.Integer(
        string='Birth Month', compute='_compute_birthday_parts', store=True)

    is_birthday_today = fields.Boolean(
        string='Birthday Today', compute='_compute_is_birthday_today', store=True)

    @api.depends('birthday')
    def _compute_birthday_parts(self):
        for partner in self:
            if partner.birthday:
                partner.birthday_day = partner.birthday.day
                partner.birthday_month = partner.birthday.month
            else:
                partner.birthday_day = 0
                partner.birthday_month = 0

    @api.depends('birthday')
    def _compute_is_birthday_today(self):
        today = date.today()
        for partner in self:
            if partner.birthday:
                partner.is_birthday_today = (
                    partner.birthday.day == today.day and
                    partner.birthday.month == today.month
                )
            else:
                partner.is_birthday_today = False

    @api.model
    def send_birthday_wishes(self):
        """Called by the daily cron job."""
        today = date.today()
        birthday_partners = self.search([
            ('birthday_day', '=', today.day),
            ('birthday_month', '=', today.month),
            ('email', '!=', False),
            ('is_company', '=', False),
        ])

        template = self.env.ref(
            'birthday_wisher.email_template_birthday_wish', raise_if_not_found=False)

        if not template:
            _logger.warning('Birthday email template not found.')
            return

        for partner in birthday_partners:
            try:
                template.send_mail(partner.id, force_send=True)
                _logger.info('Birthday wish sent to %s (%s)', partner.name, partner.email)
            except Exception as e:
                _logger.error('Failed to send birthday wish to %s: %s', partner.name, e)
