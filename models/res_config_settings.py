from odoo import api, fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    pos_receipt_limiter = fields.Integer(
        string="POS Receipt Limiter",
        config_parameter ='rg_pos_receipt_print_limiter_advance.pos_receipt_limiter'
        
    )

    enable_receipt_limiter_restaurant = fields.Boolean(
        string="Enable in Restaurant",
        config_parameter ='rg_pos_receipt_print_limiter_advance.enable_receipt_limiter_restaurant',
        help="Apply receipt print limit in Restaurant POS as well."
    )


    pos_bill_limiter = fields.Integer(
        string="POS Bill Print Limiter",
        config_parameter="rg_pos_receipt_print_limiter_advance.pos_bill_limiter"
    )


class PosConfig(models.Model):
    _inherit = "pos.config"

    pos_receipt_limiter = fields.Integer(
        string="POS Receipt Limiter",
        compute="_compute_pos_limits",
        store=False,
    )
    enable_receipt_limiter_restaurant = fields.Boolean(
        string="Enable Receipt Limiter in Restaurant",
        compute="_compute_pos_limits",
        store=False,
    )
    pos_bill_limiter = fields.Integer(
        string="POS Bill Print Limiter",
        compute="_compute_pos_limits",
        store=False,
    )

    @api.depends("company_id")
    def _compute_pos_limits(self):
        for config in self:
            config.pos_receipt_limiter = int(
                self.env["ir.config_parameter"].sudo().get_param(
                    "rg_pos_receipt_print_limiter_advance.pos_receipt_limiter", default=0
                )
            )
            config.enable_receipt_limiter_restaurant = bool(
                self.env["ir.config_parameter"].sudo().get_param(
                    "rg_pos_receipt_print_limiter_advance.enable_receipt_limiter_restaurant", default=False
                )
            )
            config.pos_bill_limiter = int(
                self.env["ir.config_parameter"].sudo().get_param(
                    "rg_pos_receipt_print_limiter_advance.pos_bill_limiter", default=0
                )
            )     