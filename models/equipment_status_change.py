from odoo import models, fields


class EquipmentStatusChange(models.Model):
    _name = 'equipment.status.change'
    _description = 'Equipment Status Change History'
    _order = 'created_at DESC'

    equipment_id = fields.Many2one(
        'equipment.equipment',
        string='Equipment',
        required=True,
        ondelete='cascade',
        index=True
    )
    
    old_status = fields.Selection(
        selection=[
            ('stock', 'Stock'),
            ('assigned', 'Assigned'),
            ('discarded', 'Discarded'),
        ],
        string='Old Status',
        required=True
    )
    
    new_status = fields.Selection(
        selection=[
            ('stock', 'Stock'),
            ('assigned', 'Assigned'),
            ('discarded', 'Discarded'),
        ],
        string='New Status',
        required=True
    )
    
    created_at = fields.Datetime(
        string='Changed At',
        default=fields.Datetime.now,
        readonly=True
    )
    
    changed_by_id = fields.Many2one(
        'res.users',
        string='Changed By',
        default=lambda self: self.env.user,
        readonly=True
    )
