from odoo import models, fields, api
from datetime import timedelta


class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Estate Property Offer'

    _order = 'price desc'
    _sql_constraints = [
        ('check_offer_price', 'CHECK(price >= 0)', 'Offer price should be positive!'),
    ]

    price = fields.Float(string="Price")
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