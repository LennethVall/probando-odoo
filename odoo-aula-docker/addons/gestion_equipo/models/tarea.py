from odoo import api, fields, models


class GestionTarea(models.Model):
    _name = "gestion.tarea"
    _description = "Tarea"

    name = fields.Char(required=True)
    responsable_id = fields.Many2one("res.partner", string="Responsable", required=True)
    etiqueta_ids = fields.Many2many("gestion.etiqueta", string="Etiquetas")
    prioridad = fields.Selection([
        ("baja", "Baja"),
        ("media", "Media"),
        ("alta", "Alta"),
    ])
    fecha_limite = fields.Date()
    dias_restantes = fields.Integer(
        string="Días restantes",
        compute="_compute_dias_restantes",
    )
    horas_estimadas = fields.Float()
    horas_ids = fields.One2many("gestion.horas", "tarea_id", string="Horas registradas")
    total_horas = fields.Float(
        string="Total de horas",
        compute="_compute_total_horas",
        store=True,
    )
    notas = fields.Text()

    @api.depends("fecha_limite")
    def _compute_dias_restantes(self):
        hoy = fields.Date.today()
        for tarea in self:
            if tarea.fecha_limite:
                tarea.dias_restantes = (tarea.fecha_limite - hoy).days
            else:
                tarea.dias_restantes = 0

    @api.depends("horas_ids.horas")
    def _compute_total_horas(self):
        for tarea in self:
            tarea.total_horas = sum(linea.horas for linea in tarea.horas_ids)