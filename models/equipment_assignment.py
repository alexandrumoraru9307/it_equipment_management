from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class EquipmentAssignment(models.Model):
    _name = 'equipment.assignment'
    _description = 'Equipment Assignment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'assignment_date DESC'

    name = fields.Char(
        string='Assignment Reference',
        required=True,
        copy=False,
        readonly=True,
        default='New'
    )
    
    equipment_id = fields.Many2one(
        'equipment.equipment',
        string='Equipment',
        required=True,
        tracking=True,
        ondelete='cascade'
    )
    employee_id = fields.Many2one(
        'hr.employee',
        string='Assigned To',
        required=True,
        tracking=True
    )
    
    assignment_date = fields.Date(
        string='Assignment Date',
        required=True,
        default=fields.Date.today,
        tracking=True
    )
    return_date = fields.Date(
        string='Return Date',
        tracking=True
    )
    
    status = fields.Selection(
        selection=[
            ('active', 'Active'),
            ('closed', 'Closed'),
        ],
        string='Status',
        default='active',
        required=True,
        tracking=True,
        index=True
    )
    
    handover_by_id = fields.Many2one(
        'res.users',
        string='Handed Over By',
        default=lambda self: self.env.user,
        tracking=True
    )
    
    receiving_employee_signature = fields.Binary(
        string='Receiving Employee Signature'
    )
    
    return_receiving_signature = fields.Binary(
        string='Return Receiving Signature'
    )
    
    notes = fields.Text(string='Notes')
    return_notes = fields.Text(string='Return Notes')
    
    equipment_condition_at_assignment = fields.Selection(
        selection=[
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        string='Equipment Condition at Assignment',
        default='good',
        tracking=True
    )
    
    equipment_condition_at_return = fields.Selection(
        selection=[
            ('excellent', 'Excellent'),
            ('good', 'Good'),
            ('fair', 'Fair'),
            ('poor', 'Poor'),
        ],
        string='Equipment Condition at Return',
        tracking=True
    )
    
    damage_reported = fields.Boolean(
        string='Damage Reported',
        default=False,
        tracking=True
    )
    
    damage_description = fields.Text(
        string='Damage Description',
        tracking=True
    )
    
    duration_days = fields.Integer(
        string='Assignment Duration (Days)',
        compute='_compute_duration_days',
        store=False
    )
    
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company
    )

    @api.model
    def create(self, vals):
        is_list = isinstance(vals, list)
        vals_list = vals if is_list else [vals]
        
        for val in vals_list:
            if val.get('name', 'New') == 'New':
                val['name'] = self.env['ir.sequence'].next_by_code('equipment.assignment') or 'New'
        
        assignments = super().create(vals_list if is_list else vals)
        
        assignment_list = assignments if is_list else [assignments]
        for assignment in assignment_list:
            try:
                assignment.equipment_id.with_context(skip_create_tracking=True).write({
                    'status': 'assigned',
                    'assigned_to_id': assignment.employee_id.id,
                })
            except Exception as e:
                _logger.error(f'Failed to update equipment {assignment.equipment_id.id}: {str(e)}', exc_info=True)
        
        return assignments if is_list else assignments[0] if assignment_list else assignments

    @api.depends('assignment_date', 'return_date', 'status')
    def _compute_duration_days(self):
        for assignment in self:
            if assignment.assignment_date:
                end_date = assignment.return_date or fields.Date.today()
                delta = end_date - assignment.assignment_date
                assignment.duration_days = delta.days
            else:
                assignment.duration_days = 0

    def write(self, vals):
        result = super().write(vals)
        
        if 'status' in vals and vals['status'] == 'closed':
            for assignment in self:
                if assignment.equipment_id.status == 'assigned':
                    assignment.equipment_id.write({
                        'status': 'stock',
                        'assigned_to_id': False,
                    })
        
        return result

    @api.constrains('return_date', 'assignment_date')
    def _check_return_date(self):
        for assignment in self:
            if assignment.return_date and assignment.assignment_date:
                if assignment.return_date < assignment.assignment_date:
                    raise ValidationError('Return date cannot be before assignment date.')

    def action_generate_handover_report(self):
        """Generate handover report (proces-verbal)"""
        return self.env.ref('it_equipment_management.action_report_equipment_handover').report_action(self)

    def action_close_assignment(self):
        """Close the assignment and return equipment to stock"""
        self.write({
            'status': 'closed',
            'return_date': fields.Date.today(),
        })
        
        for assignment in self:
            if assignment.equipment_id.status == 'assigned':
                assignment.equipment_id.write({
                    'status': 'stock',
                    'assigned_to_id': False,
                })
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'equipment.assignment',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_generate_handover_report(self):
        """Generate and print the handover report"""
        self.ensure_one()
        return {
            'type': 'ir.actions.report',
            'report_name': 'it_equipment_management.report_equipment_handover',
            'report_type': 'qweb-pdf',
            'model': self._name,
        }

    def action_send_handover_report(self):
        """Send handover report by email"""
        self.ensure_one()
        
        _logger.info(f'[HANDOVER EMAIL] Sending report for assignment {self.id}')
        _logger.info(f'[HANDOVER EMAIL] Employee: {self.employee_id.name}')
        _logger.info(f'[HANDOVER EMAIL] Employee work_email: {self.employee_id.work_email}')
        
        if not self.employee_id.work_email:
            _logger.warning(f'[HANDOVER EMAIL] Employee {self.employee_id.name} has no work_email configured')
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': 'Email Not Set',
                    'message': f'Employee {self.employee_id.name} does not have an email address configured in HR.',
                    'type': 'warning',
                    'sticky': True,
                }
            }
        
        try:
            template = self.env.ref('it_equipment_management.handover_email_template', raise_if_not_found=False)
            
            try:
                _logger.info(f'[HANDOVER EMAIL] Sending email to {self.employee_id.work_email}')
                email_values = {
                    'email_to': self.employee_id.work_email,
                }
                template.send_mail(self.id, force_send=True, email_values=email_values)
                
                _logger.info(f'[HANDOVER EMAIL] Email sent successfully')
                return {
                    'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': 'Report Sent Successfully',
                        'message': f'Handover report has been sent to {self.employee_id.work_email}. Please check your email (including spam folder).',
                        'type': 'success',
                        'sticky': False,
                    }
                }
            except Exception as send_error:
                error_msg = str(send_error)
                _logger.error(f'[HANDOVER EMAIL] Error sending email: {error_msg}', exc_info=True)
                
                if 'mail server' in error_msg.lower() or 'smtp' in error_msg.lower():
                    return {
                        'type': 'ir.actions.client',
                        'tag': 'display_notification',
                        'params': {
                            'title': 'Mail Server Not Configured',
                            'message': 'The outgoing email server is not configured. Please configure your mail settings in Settings > Technical > Email > Outgoing Mail Servers.',
                            'type': 'warning',
                            'sticky': True,
                        }
                    }
                else:
                    return {
                        'type': 'ir.actions.client',
                        'tag': 'display_notification',
                        'params': {
                            'title': 'Error Sending Email',
                            'message': f'Failed to send email: {error_msg}',
                            'type': 'danger',
                            'sticky': True,
                        }
                    }
        except Exception as e:
            _logger.error(f'[HANDOVER EMAIL] Unexpected error: {str(e)}', exc_info=True)
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': 'Unexpected Error',
                    'message': f'An unexpected error occurred: {str(e)}',
                    'type': 'danger',
                    'sticky': True,
                }
            }
