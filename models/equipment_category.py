from odoo import models, fields, api


class EquipmentCategory(models.Model):
    _name = 'equipment.category'
    _description = 'Equipment Category'
    _order = 'name asc'

    name = fields.Char(string='Category Name', required=True, index=True)
    description = fields.Text(string='Description')
    code = fields.Char(string='Category Code', required=True, unique=True)
    equipment_count = fields.Integer(
        string='Equipment Count',
        compute='_compute_equipment_count',
        store=True
    )
    equipment_ids = fields.One2many(
        'equipment.equipment',
        'category_id',
        string='Equipment'
    )

    @api.depends('equipment_ids')
    def _compute_equipment_count(self):
        for category in self:
            category.equipment_count = self.env['equipment.equipment'].search_count([
                ('category_id', '=', category.id)
            ])
