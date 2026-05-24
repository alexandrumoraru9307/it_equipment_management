from odoo import models, fields, api
from datetime import timedelta
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class Equipment(models.Model):
    _name = 'equipment.equipment'
    _description = 'IT Equipment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name asc'

    name = fields.Char(
        string='Equipment Name',
        required=True,
        index=True,
        tracking=True
    )
    serial_number = fields.Char(
        string='Serial Number',
        required=True,
        unique=True,
        index=True,
        tracking=True
    )
    model = fields.Char(
        string='Model',
        required=True,
        tracking=True
    )
    category_id = fields.Many2one(
        'equipment.category',
        string='Category',
        required=True,
        tracking=True
    )
    
    supplier_id = fields.Many2one(
        'res.partner',
        string='Supplier',
        domain=[('supplier_rank', '>', 0)],
        tracking=True
    )
    acquisition_date = fields.Date(
        string='Acquisition Date',
        required=True,
        tracking=True
    )
    acquisition_value = fields.Float(
        string='Acquisition Value (Currency)',
        required=True,
        tracking=True
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id,
        required=True
    )
    
    warranty_start_date = fields.Date(
        string='Warranty Start Date',
        required=True,
        tracking=True
    )
    warranty_end_date = fields.Date(
        string='Warranty End Date',
        compute='_compute_warranty_end_date',
        store=True,
        tracking=True
    )
    warranty_months = fields.Integer(
        string='Warranty Period (Months)',
        required=True,
        default=12,
        tracking=True
    )
    warranty_expiry_notification_sent = fields.Boolean(
        string='Warranty Expiry Notification Sent',
        default=False
    )
    
    status = fields.Selection(
        selection=[
            ('stock', 'Stock'),
            ('assigned', 'Assigned'),
            ('discarded', 'Discarded'),
        ],
        string='Status',
        default='stock',
        required=True,
        tracking=True,
        index=True
    )
    
    assigned_to_id = fields.Many2one(
        'hr.employee',
        string='Assigned To',
        tracking=True
    )
    current_assignment_id = fields.Many2one(
        'equipment.assignment',
        string='Current Assignment',
        compute='_compute_current_assignment',
        store=False
    )
    
    location = fields.Char(
        string='Physical Location',
        tracking=True
    )
    notes = fields.Text(string='Notes')
    image_1920 = fields.Image(string='Image', max_width=1920, max_height=1920)
    
    assignment_ids = fields.One2many(
        'equipment.assignment',
        'equipment_id',
        string='Assignment History'
    )
    
    status_change_ids = fields.One2many(
        'equipment.status.change',
        'equipment_id',
        string='Status Changes'
    )
    
    days_until_warranty_expiry = fields.Integer(
        string='Days Until Warranty Expiry',
        compute='_compute_days_until_warranty_expiry',
        store=False
    )
    
    warranty_expired = fields.Boolean(
        string='Warranty Expired',
        compute='_compute_warranty_expired',
        store=True,
        tracking=True
    )
    
    last_status_change_date = fields.Datetime(
        string='Last Status Change Date',
        compute='_compute_last_status_change_date',
        store=False
    )

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company
    )

    @api.depends('warranty_months', 'warranty_start_date')
    def _compute_warranty_end_date(self):
        for equipment in self:
            if equipment.warranty_start_date and equipment.warranty_months:
                warranty_end = fields.Date.from_string(equipment.warranty_start_date)
                warranty_end += timedelta(days=30 * equipment.warranty_months)
                equipment.warranty_end_date = warranty_end
            else:
                equipment.warranty_end_date = False

    @api.depends('warranty_end_date')
    def _compute_days_until_warranty_expiry(self):
        for equipment in self:
            if equipment.warranty_end_date:
                delta = fields.Date.from_string(equipment.warranty_end_date) - fields.Date.today()
                equipment.days_until_warranty_expiry = delta.days
            else:
                equipment.days_until_warranty_expiry = 0

    @api.depends('warranty_end_date', 'warranty_start_date', 'warranty_months')
    def _compute_warranty_expired(self):
        today = fields.Date.today()
        for equipment in self:
            equipment.warranty_expired = equipment.warranty_end_date < today if equipment.warranty_end_date else False

    def _compute_current_assignment(self):
        for equipment in self:
            current_assignment = equipment.assignment_ids.filtered(
                lambda x: x.status == 'active'
            ).sorted('assignment_date', reverse=True)
            equipment.current_assignment_id = current_assignment[0] if current_assignment else False

    def _compute_last_status_change_date(self):
        for equipment in self:
            if equipment.status_change_ids:
                equipment.last_status_change_date = equipment.status_change_ids.sorted(
                    'created_at', reverse=True
                )[0].created_at
            else:
                equipment.last_status_change_date = equipment.create_date

    @api.constrains('warranty_months')
    def _check_warranty_months(self):
        for equipment in self:
            if equipment.warranty_months < 0:
                raise ValidationError('Warranty period cannot be negative.')

    @api.constrains('acquisition_value')
    def _check_acquisition_value(self):
        for equipment in self:
            if equipment.acquisition_value < 0:
                raise ValidationError('Acquisition value cannot be negative.')

    def write(self, vals):
        if 'status' in vals:
            for equipment in self:
                if equipment.status != vals['status']:
                    try:
                        self.env['equipment.status.change'].create({
                            'equipment_id': equipment.id,
                            'old_status': equipment.status,
                            'new_status': vals['status'],
                        })
                    except Exception as e:
                        _logger.error(f'Failed to create status change record: {str(e)}')
        
        return super().write(vals)

    @api.model
    def check_warranty_expiry(self):

        _logger.info("Starting warranty expiry check")

        today = fields.Date.today()
        thirty_days_later = today + timedelta(days=30)

        equipment_records = self.search([
            #('warranty_end_date', '>=', today),
            ('warranty_end_date', '<=', thirty_days_later),
            ('warranty_expiry_notification_sent', '=', False),
        ])

        _logger.info(
            "Found %s equipment with expiring warranties",
            len(equipment_records)
        )

        template = self.env.ref(
            'it_equipment_management.equipment_warranty_expiry_email_template'
        )

        for equipment in equipment_records:
            try:

                recipients = []
                
                if equipment.company_id.email:
                    recipients.append(str(equipment.company_id.email))

                if equipment.assigned_to_id and equipment.assigned_to_id.email:
                    recipients.append(str(equipment.assigned_to_id.email))

                if not recipients:
                    _logger.warning(f"No recipients found for equipment {equipment.name}, skipping email")
                    continue

                email_values = {
                    'email_to': ", ".join(recipients)
                }

                _logger.info(f"Sending warranty email to: {email_values['email_to']}")

                template.send_mail(equipment.id, force_send=True, email_values=email_values)

                _logger.info(
                    "Warranty email sent for equipment %s",
                    equipment.name
                )

                equipment.write({
                   'warranty_expiry_notification_sent': True
                })

            except Exception:
                _logger.exception(
                    "Failed processing equipment %s",
                    equipment.name
                )

        _logger.info("Warranty expiry check completed")

    def action_assign(self):
        """Open the assignment wizard"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Assign Equipment',
            'res_model': 'equipment.assignment.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_equipment_id': self.id,
            }
        }

    def action_view_assignments(self):
        """View assignment history"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Assignment History',
            'res_model': 'equipment.assignment',
            'view_mode': 'tree,form',
            'target': 'current',
            'domain': [('equipment_id', '=', self.id)],
        }

    def action_discard(self):
        """Discard the equipment"""
        self.write({'status': 'discarded'})
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'equipment.equipment',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_return_to_stock(self):
        """Return equipment to stock"""
        if self.status == 'assigned':
            active_assignment = self.assignment_ids.filtered(lambda x: x.status == 'active')
            active_assignment.write({'status': 'closed', 'return_date': fields.Date.today()})
        
        self.write({'status': 'stock', 'assigned_to_id': False})
        
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'equipment.equipment',
            'res_id': self.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def get_status_history(self):
        """Get status change history for the equipment"""
        self.ensure_one()
        
        history = []
        if self.status_change_ids:
            for change in self.status_change_ids.sorted('created_at', reverse=True):
                history.append({
                    'old_status': change.old_status,
                    'new_status': change.new_status,
                    'created_at': change.created_at.strftime('%d/%m/%Y %H:%M:%S') if change.created_at else '',
                    'changed_by': change.changed_by_id.name,
                })
        
        return history
