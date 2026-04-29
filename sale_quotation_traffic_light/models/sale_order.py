from odoo import models, fields, api
from datetime import date

DAYS_URGENT = 3
DAYS_SOON = 7


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    expiry_status = fields.Selection(
        selection=[
            ('none', 'No Expiry'),
            ('ok', 'Valid'),
            ('soon', 'Expiring Soon'),
            ('urgent', 'Urgent'),
            ('expired', 'Expired'),
        ],
        string='Expiry Status',
        compute='_compute_expiry_status',
    )
    days_to_expire = fields.Integer(
        string='Days Left',
        compute='_compute_expiry_status',
    )

    @api.depends('validity_date', 'state')
    def _compute_expiry_status(self):
        today = date.today()
        for order in self:
            if order.state not in ('draft', 'sent') or not order.validity_date:
                order.expiry_status = 'none'
                order.days_to_expire = 0
                continue

            days = (order.validity_date - today).days
            order.days_to_expire = days

            if days < 0:
                order.expiry_status = 'expired'
            elif days <= DAYS_URGENT:
                order.expiry_status = 'urgent'
            elif days <= DAYS_SOON:
                order.expiry_status = 'soon'
            else:
                order.expiry_status = 'ok'
