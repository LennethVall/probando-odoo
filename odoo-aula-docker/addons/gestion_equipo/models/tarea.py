from odoo import fields, models


class GestionTarea(models.Model):
    _name = "gestion.tarea"
    _description = "Tarea"

    name = fields.Char(required=True)
    prioridad = fields.Selection([
        ("baja", "Baja"),
        ("media", "Media"),
        ("alta", "Alta"),
    ])
    fecha_limite = fields.Date()
    horas_estimadas = fields.Float()
    notas = fields.Text()