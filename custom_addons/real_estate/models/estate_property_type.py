from odoo import models, fields


class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Estate Property Type'

    _order = 'name'

    sequence = fields.Integer(
        default=1,
    )
    name = fields.Char(string='Type', required=True)
