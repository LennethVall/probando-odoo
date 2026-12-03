from odoo import fields, models


class GestionEtiqueta(models.Model):
    _name = "gestion.etiqueta"
    _description = "Etiqueta"

    name = fields.Char(required=True)
    color = fields.Integer()