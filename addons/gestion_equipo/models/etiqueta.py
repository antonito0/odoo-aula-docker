from odoo import fields, models

class GestionEtiqueta(models.Model):
    _name = 'gestion.etiqueta'
    _description = 'Gestión de Etiqueta'
    
    name = fields.Char(required=True)
    color = fields.Integer()