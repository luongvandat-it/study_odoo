from odoo import models, fields, api
from odoo.exceptions import UserError
from datetime import timedelta


class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Estate Property Offer'

    _order = 'price desc'
    _sql_constraints = [
        ('check_offer_price', 'CHECK(price >= 0)', 'Offer price should be positive!'),
    ]

    price = fields.Float(
        string="Price",
        required=True
    )
    status = fields.Selection(
        selection=[
            ('accepted', 'Accepted'),
            ('rejected', 'Rejected'),
        ],
        string="Status",
        copy=False
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='Partner',
        required=True
    )
    property_id = fields.Many2one(
        'estate.property',
        string='Property',
        required=True
    )
    validity = fields.Integer(
        string='Validity',
        default=7,
    )
    date_deadline = fields.Datetime(
        string='Date Deadline',
        compute='_compute_date_deadline',
        inverse='_inverse_date_deadline',
    )
    property_type_id = fields.Many2one(
        'estate.property.type',
        related='property_id.property_type_id',
        string="Property Type",
        store=True,
        readonly=True
    )

    def _check_offer_price(self, vals):
        property_id = vals.get('property_id') or self.property_id.id
        if property_id and 'price' in vals:
            max_price = max(self.env['estate.property.offer'].search([
                ('property_id', '=', property_id),
            ]).mapped('price'), default=0)

            if vals['price'] <= max_price:
                raise UserError("Offer price should be greater than the current highest price!")

    @api.model
    def create(self, vals):
        self._check_offer_price(vals)
        offer = super().create(vals)

        if offer.property_id.status == 'new':
            offer.property_id.write({'status': 'offer_received'})

        return offer

    def write(self, vals):
        for record in self:
            record._check_offer_price(vals)

        return super().write(vals)

    @api.depends('validity')
    def _compute_date_deadline(self):
        for record in self:
            if record.create_date:
                record.date_deadline = record.create_date + timedelta(days=record.validity)

    def _inverse_date_deadline(self):
        for record in self:
            if record.create_date and record.date_deadline:
                record.validity = (record.date_deadline - record.create_date).days
            else:
                record.validity = 0

    def action_on_accept(self):
        self.status = 'accepted'
        self.property_id.buyer_id = self.partner_id.id
        self.property_id.selling_price = self.price

    def action_on_reject(self):
        self.status = 'rejected'