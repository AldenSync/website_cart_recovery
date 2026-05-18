from odoo import models, fields, api
from datetime import datetime, timedelta

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    is_abandoned_cart = fields.Boolean(
        compute='_compute_abandoned_cart',
        store=True,
        string='Panier Abandonné'
    )
    recovery_email_sent = fields.Integer(
        default=0,
        string='Emails de relance envoyés'
    )
    last_recovery_sent = fields.Datetime(
        string='Dernier email de récupération'
    )

    @api.depends('write_date', 'state', 'website_id', 'order_line')
    def _compute_abandoned_cart(self):
        threshold = datetime.now() - timedelta(minutes=30)
        for order in self:
            order.is_abandoned_cart = (
                order.state == 'draft'
                and order.website_id
                and order.order_line
                and order.partner_id.email
                and not order.partner_id.opt_out
                and order.write_date < threshold
            )

    def action_send_recovery_email(self, template_id):
        """Appelé par les Automated Actions"""
        self.ensure_one()
        template = self.env['mail.template'].browse(template_id)
        template.send_mail(self.id, force_send=True)
        self.write({
            'recovery_email_sent': self.recovery_email_sent + 1,
            'last_recovery_sent': fields.Datetime.now(),
        })