from odoo import http
from odoo.http import request
import json


class EquipmentController(http.Controller):
    
    @http.route('/equipment/api/status_history/<int:equipment_id>', auth='user', type='json')
    def get_equipment_status_history(self, equipment_id):
        """API endpoint to get equipment status history"""
        try:
            equipment = request.env['equipment.equipment'].browse(equipment_id)
            if not equipment.exists():
                return {'status': 'error', 'message': 'Equipment not found'}
            
            history = equipment.get_status_history()
            return {
                'status': 'success',
                'equipment_id': equipment.id,
                'equipment_name': equipment.name,
                'history': history
            }
        except Exception as e:
            return {'status': 'error', 'message': str(e)}

    @http.route('/equipment/api/warranty_expiry_check', auth='user', type='json')
    def check_warranty_expiry_api(self):
        """API endpoint to manually trigger warranty expiry check"""
        try:
            if not request.env.user.has_group('it_equipment_management.group_equipment_it_manager'):
                return {'status': 'error', 'message': 'Insufficient permissions'}
            
            count = request.env['equipment.equipment'].search([]).check_warranty_expiry()
            return {
                'status': 'success',
                'message': f'Checked {count} equipment with expiring warranty'
            }
        except Exception as e:
            return {'status': 'error', 'message': str(e)}

    @http.route('/equipment/api/dashboard_stats', auth='user', type='json')
    def get_dashboard_stats(self):
        """API endpoint to get dashboard statistics"""
        try:
            Equipment = request.env['equipment.equipment']
            
            stock_count = Equipment.search_count([('status', '=', 'stock')])
            assigned_count = Equipment.search_count([('status', '=', 'assigned')])
            discarded_count = Equipment.search_count([('status', '=', 'discarded')])
            
            categories = Equipment.read_group(
                [('status', '!=', 'discarded')],
                ['category_id', 'acquisition_value'],
                ['category_id']
            )
            
            from datetime import timedelta
            from odoo import fields
            today = fields.Date.today()
            thirty_days = today + timedelta(days=30)
            warranty_expiring = Equipment.search_count([
                ('warranty_end_date', '>=', today),
                ('warranty_end_date', '<=', thirty_days)
            ])
            
            return {
                'status': 'success',
                'stock_count': stock_count,
                'assigned_count': assigned_count,
                'discarded_count': discarded_count,
                'categories': categories,
                'warranty_expiring_count': warranty_expiring
            }
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
