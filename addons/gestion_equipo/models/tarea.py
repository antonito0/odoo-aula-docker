from odoo import fields, models

class GestionTarea(models.Model):
    _name = 'gestion.tarea'
    _description = 'Gestión de Tarea'
    
    name = fields.Char(required=True)
    prioridad = fields.Selection([
        ('baja', 'Baja'), ('media', 'Media'), ('alta', 'Alta')])
    fecha_limite = fields.Date()
    horas_estimadas = fields.Integer()
    notas = fields.Char()

    responsable_id = fields.Many2one(
        'res.partner', required=True)
