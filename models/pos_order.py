from odoo import models, fields

class PosOrder(models.Model):
    _inherit = "pos.order"

    nb_bill_print = fields.Integer(string="Bill Print Count", default=0)
