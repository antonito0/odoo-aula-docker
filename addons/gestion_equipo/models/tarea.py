from dataclasses import fields
from addons.gestion_equipo import models

class GestionTarea(models.Model):
    _name = 'gestion.tarea'
    _description = 'Gestiónde Tarea'
    
    name = fields.Char(required=True)
    prioridad = fields.Selection([
        ('baja', 'Baja'), ('media', 'Media'), ('alta', 'Alta')])
    fecha_limite = fields.Date()
    horas_estimadas = fields.Integer()
    notas = fields.Float()