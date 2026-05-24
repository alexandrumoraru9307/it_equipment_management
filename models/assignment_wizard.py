from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class EquipmentAssignmentWizard(models.TransientModel):
    _name = 'equipment.assignment.wizard'
    _description = 'Equipment Assignment Wizard'

    equipment_id = fields.Many2one(
        'equipment.equipment',
        string='Equipment',
        required=True,
        readonly=True
    )
    employee_id = fields.Many2one(
        'hr.employee',
        string='Assigned To',
        required=True
    )
    assignment_date = fields.Date(
        string='Assignment Date',
        required=True,
        default=fields.Date.today
    )
    equipment_condition_at_assignment = fields.Selection(
        selection=[
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        string='Equipment Condition',
        default='good'
    )
    notes = fields.Text(string='Notes')

    def action_assign(self):
        """Create the actual equipment assignment"""
        assignment_vals = {
            'equipment_id': self.equipment_id.id,
            'employee_id': self.employee_id.id,
            'assignment_date': self.assignment_date,
            'equipment_condition_at_assignment': self.equipment_condition_at_assignment,
            'notes': self.notes,
        }
        
        assignment = self.env['equipment.assignment'].create(assignment_vals)
        
        self.env.cr.commit()
        
        return {'type': 'ir.actions.act_window_close'}
