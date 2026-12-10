from odoo import fields, models


class GestionHoras(models.Model):
    _name = "gestion.horas"
    _description = "Horas de tarea"

    tarea_id = fields.Many2one(
        "gestion.tarea",
        string="Tarea",
        required=True,
        ondelete="cascade",
    )
    fecha = fields.Date(string="Fecha")
    horas = fields.Float(string="Horas")
    descripcion = fields.Text(string="Descripción")
    estado = fields.Selection(
        [
            ("borrador", "Borrador"),
            ("confirmada", "Confirmada"),
            ("cancelada", "Cancelada"),
        ],
        string="Estado",
        default="borrador",
        required=True,
    )

    def action_confirmar(self):
        for registro in self:
            if registro.estado == "confirmada":
                continue

    def action_cancelar(self):
        for registro in self:
            if registro.estado == "cancelada":
                continue