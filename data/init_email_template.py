# -*- coding: utf-8 -*-
# This file initializes the handover email template

def create_handover_email_template(env):
    """Create the handover email template programmatically"""
    template_id = env.ref('it_equipment_management.handover_email_template', raise_if_not_found=False)
    
    if template_id:
        template_id.write({
            'body_html': '''<html>
    <head>
        <style>
            body { font-family: Arial, sans-serif; color: #333; }
            .header { background-color: #f5f5f5; padding: 20px; border-bottom: 2px solid #007bff; }
            .content { padding: 20px; }
            .section { margin-bottom: 20px; border: 1px solid #ddd; padding: 15px; }
            .section h3 { color: #007bff; margin-top: 0; }
            .label { font-weight: bold; }
            table { width: 100%; border-collapse: collapse; }
            table td { padding: 10px; border-bottom: 1px solid #ddd; }
            table td:first-child { width: 35%; background-color: #f9f9f9; }
        </style>
    </head>
    <body>
        <div class="header">
            <h2>Equipment Handover Report</h2>
            <p>Proces-Verbal de Predare/Primire</p>
        </div>
        
        <div class="content">
            <div class="section">
                <h3>Equipment Information</h3>
                <table>
                    <tr>
                        <td class="label">Equipment Name:</td>
                        <td>${object.equipment_id.name}</td>
                    </tr>
                    <tr>
                        <td class="label">Serial Number:</td>
                        <td>${object.equipment_id.serial_number or 'N/A'}</td>
                    </tr>
                    <tr>
                        <td class="label">Model:</td>
                        <td>${object.equipment_id.model or 'N/A'}</td>
                    </tr>
                    <tr>
                        <td class="label">Category:</td>
                        <td>${object.equipment_id.category_id.name or 'N/A'}</td>
                    </tr>
                    <tr>
                        <td class="label">Value:</td>
                        <td>${object.equipment_id.acquisition_value} ${object.equipment_id.currency_id.symbol or ''}</td>
                    </tr>
                </table>
            </div>

            <div class="section">
                <h3>Assignment Details</h3>
                <table>
                    <tr>
                        <td class="label">Assignment Reference:</td>
                        <td>${object.name}</td>
                    </tr>
                    <tr>
                        <td class="label">Assigned To:</td>
                        <td>${object.employee_id.name}</td>
                    </tr>
                    <tr>
                        <td class="label">Assignment Date:</td>
                        <td>${object.assignment_date.strftime('%d/%m/%Y')}</td>
                    </tr>
                    <tr>
                        <td class="label">Handed Over By:</td>
                        <td>${object.handover_by_id.name or 'N/A'}</td>
                    </tr>
                </table>
            </div>

            <div class="section">
                <h3>Equipment Condition</h3>
                <table>
                    <tr>
                        <td class="label">Equipment Condition:</td>
                        <td>${object.equipment_condition_at_assignment or 'Not recorded'}</td>
                    </tr>
                    % if object.damage_reported:
                    <tr>
                        <td class="label">Damage Reported:</td>
                        <td style="color: #dc3545;">Yes - ${object.damage_description or 'No details provided'}</td>
                    </tr>
                    % endif
                </table>
            </div>

            % if object.notes:
            <div class="section">
                <h3>Notes</h3>
                <p>${object.notes}</p>
            </div>
            % endif

            <div style="margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd; font-size: 12px; color: #666;">
                <p>This is an automated email from the IT Equipment Management System.</p>
                <p>Generated: ${object.create_date.strftime('%d/%m/%Y at %H:%M:%S')}</p>
            </div>
        </div>
    </body>
</html>'''
        })
    else:
        # Create new template
        env['mail.template'].create({
            'name': 'Equipment Handover Report - Email',
            'model_id': env.ref('it_equipment_management.model_equipment_assignment').id,
            'email_from': '${(object.company_id.email or user.email_formatted) | safe}',
            'email_to': '${object.employee_id.work_email or ""}',
            'subject': 'Equipment Handover Report - ${object.equipment_id.name} (${object.name})',
            'body_html': '''<html>
    <head>
        <style>
            body { font-family: Arial, sans-serif; color: #333; }
            .header { background-color: #f5f5f5; padding: 20px; border-bottom: 2px solid #007bff; }
            .content { padding: 20px; }
            .section { margin-bottom: 20px; border: 1px solid #ddd; padding: 15px; }
            .section h3 { color: #007bff; margin-top: 0; }
            .label { font-weight: bold; }
            table { width: 100%; border-collapse: collapse; }
            table td { padding: 10px; border-bottom: 1px solid #ddd; }
            table td:first-child { width: 35%; background-color: #f9f9f9; }
        </style>
    </head>
    <body>
        <div class="header">
            <h2>Equipment Handover Report</h2>
            <p>Proces-Verbal de Predare/Primire</p>
        </div>
        
        <div class="content">
            <div class="section">
                <h3>Equipment Information</h3>
                <table>
                    <tr>
                        <td class="label">Equipment Name:</td>
                        <td>${object.equipment_id.name}</td>
                    </tr>
                    <tr>
                        <td class="label">Serial Number:</td>
                        <td>${object.equipment_id.serial_number or 'N/A'}</td>
                    </tr>
                    <tr>
                        <td class="label">Model:</td>
                        <td>${object.equipment_id.model or 'N/A'}</td>
                    </tr>
                    <tr>
                        <td class="label">Category:</td>
                        <td>${object.equipment_id.category_id.name or 'N/A'}</td>
                    </tr>
                    <tr>
                        <td class="label">Value:</td>
                        <td>${object.equipment_id.acquisition_value} ${object.equipment_id.currency_id.symbol or ''}</td>
                    </tr>
                </table>
            </div>

            <div class="section">
                <h3>Assignment Details</h3>
                <table>
                    <tr>
                        <td class="label">Assignment Reference:</td>
                        <td>${object.name}</td>
                    </tr>
                    <tr>
                        <td class="label">Assigned To:</td>
                        <td>${object.employee_id.name}</td>
                    </tr>
                    <tr>
                        <td class="label">Assignment Date:</td>
                        <td>${object.assignment_date.strftime('%d/%m/%Y')}</td>
                    </tr>
                    <tr>
                        <td class="label">Handed Over By:</td>
                        <td>${object.handover_by_id.name or 'N/A'}</td>
                    </tr>
                </table>
            </div>

            <div class="section">
                <h3>Equipment Condition</h3>
                <table>
                    <tr>
                        <td class="label">Equipment Condition:</td>
                        <td>${object.equipment_condition_at_assignment or 'Not recorded'}</td>
                    </tr>
                    % if object.damage_reported:
                    <tr>
                        <td class="label">Damage Reported:</td>
                        <td style="color: #dc3545;">Yes - ${object.damage_description or 'No details provided'}</td>
                    </tr>
                    % endif
                </table>
            </div>

            % if object.notes:
            <div class="section">
                <h3>Notes</h3>
                <p>${object.notes}</p>
            </div>
            % endif

            <div style="margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd; font-size: 12px; color: #666;">
                <p>This is an automated email from the IT Equipment Management System.</p>
                <p>Generated: ${object.create_date.strftime('%d/%m/%Y at %H:%M:%S')}</p>
            </div>
        </div>
    </body>
</html>'''
        })

