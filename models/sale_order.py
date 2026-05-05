from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    state = fields.Selection(selection_add=[
        ('request manager','Request Manager'),('request head', 'Request Head'),('sale',)
    ], string='Status', tracking=True, ondelete={'approve': 'cascade'}, copy=False)
    accepted_manager=fields.Boolean(string='Accepted',default=False)
    def action_confirm(self):
        if self.amount_total>= 25000 and self.accepted_manager==False:
            self.write({'state':'request manager'})
        else:
            return super(SaleOrder, self).action_confirm()


    def accept_sale_order_manager(self):
        self.accepted_manager = True
        self.write({'state': 'request head'})

    def accept_sale_order_head(self):
        if self.accepted_manager == True:
            self.write({'state': 'draft'})
            self.action_confirm()

