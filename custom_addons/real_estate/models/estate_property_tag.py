from odoo import models, fields


class EstatePropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'Estate Property Tag'

    _order = 'name'

    _sql_constraints = [
        ('check_tag', 'UNIQUE(name)', 'Tag should be unique!'),
    ]

    name = fields.Char(string='Tag', required=True)
    color = fields.Integer(string='Color')
    