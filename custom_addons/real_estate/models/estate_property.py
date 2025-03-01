from odoo import models, fields, api
from datetime import date, timedelta


class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Estate Property'

    active = fields.Boolean(default=True)
    bedrooms = fields.Integer(
        string='Bedrooms',
        default=2
    )
    date_availability = fields.Date(
        string='Availability From',
        copy=False,
        default=lambda self: date.today() + timedelta(days=90)
    )
    description = fields.Text(string='Description')
    expected_price = fields.Float(
        string='Expected Price',
        required=True
    )
    facades = fields.Integer(string='Facades')
    garage = fields.Boolean(string='Garage')
    garden = fields.Boolean(string='Garden')
    garden_area = fields.Integer(string='Garden Area (sqm)')
    garden_orientation = fields.Selection(
        selection=[
            ('north', 'North'),
            ('south', 'South'),
            ('east', 'East'),
            ('west', 'West'),
        ],
        string='Garden Orientation',
    )
    living_area = fields.Integer(string='Living Area (sqm)')
    name = fields.Char(
        string='Title',
        required=True,
        help='The name of the property.',
        index=True
    )
    postcode = fields.Char(string='Postcode')
    state = fields.Selection(
        selection=[
            ('new', 'New'),
            ('offer_received', 'Offer Received'),
            ('offer_accepted', 'Offer Accepted'),
        ],
        string='State',
        default='new'
    )
    selling_price = fields.Float(
        string='Selling Price',
        readonly=True,
        copy=False
    )
    total_area = fields.Float(
        string="Total Area (sqm)",
        compute="_compute_total_area"
    )
    best_price = fields.Float(
        string="Best Price",
        compute="_compute_best_price",
        # search="_search_best_price",
        # store=True,
    )

    property_type_id = fields.Many2one(
        'estate.property.type',
        string='Type',
    )
    buyer_id = fields.Many2one(
        'res.partner',
        string='Buyer',
        default=lambda self: self.env.user.partner_id,
    )
    seller_id = fields.Many2one(
        'res.users',
        string='Seller',
        copy=False
    )
    property_tag_ids = fields.Many2many(
        'estate.property.tag',
        string='Tag',
    )
    offer_ids = fields.One2many(
        'estate.property.offer',
        'property_id',
        string='Offers',
    )

    @api.depends('living_area', 'garden_area')
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends('offer_ids')
    def _compute_best_price(self):
        for record in self:
            record.best_price = max(record.offer_ids.mapped('price'), default=0)

    @api.onchange('garden')
    def _onchange_garden(self):
        if self.garden:
            self.garden_area = 10
            self.garden_orientation = 'north'
        else:
            self.garden_area = 0
            self.garden_orientation = ''

    # def _search_is_ongoing(self, operator, value):
    #     if operator not in ['=', '!=']:
    #         raise ValueError(_('This operator is not supported'))
    #     if not isinstance(value, bool):
    #         raise ValueError(_('Value should be True or False (not %s)'), value)
    #     now = fields.Datetime.now()
    #     if (operator == '=' and value) or (operator == '!=' and not value):
    #         domain = [('date_begin', '<=', now), ('date_end', '>', now)]
    #     else:
    #         domain = ['|', ('date_begin', '>', now), ('date_end', '<=', now)]
    #     event_ids = self.env['event.event']._search(domain)
    #     return [('id', 'in', event_ids)]