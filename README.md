# IT Equipment Management Module

## Overview

The IT Equipment Management module is a comprehensive Odoo application designed to manage IT equipment inventory, assignments, and warranty tracking. It provides role-based access control, automated warranty notifications, and detailed reporting capabilities.

## Features

### 1. Equipment Management
- **Add IT Equipment**: Create records for laptops, phones, tablets, monitors, and other IT assets
- **Equipment Details**: Track serial numbers, models, suppliers, acquisition values, and warranty information
- **Equipment Categories**: Organize equipment into categories (Laptops, Desktops, Phones, etc.)
- **Status Tracking**: Monitor equipment status (In Stock, Assigned, Discarded)

### 2. Equipment Assignment
- **Assign to Employees**: Assign equipment to employees with specified periods
- **Assignment History**: View complete assignment history for each equipment
- **Condition Tracking**: Record equipment condition at assignment and return
- **Damage Reporting**: Track and document any damage during assignments

### 3. Warranty Management
- **Warranty Tracking**: Monitor warranty periods and expiry dates
- **Automatic Notifications**: Email alerts when warranty is expiring within 30 days
- **Warranty Reports**: View equipment with expiring warranties
- **Warranty Status**: Track warranty status and notify relevant stakeholders

### 4. Handover Reports
- **Generate Proces-Verbal**: Create professional handover/receipt reports (proces-verbal de predare/primire)
- **Digital Signatures**: Support for digital signatures on handover documents
- **Print Reports**: Generate printable PDF reports for documentation
- **Email Integration**: Send handover reports via email

### 5. Role-Based Access Control
- **Employee**: View assigned equipment and assignment history
- **IT Manager**: Full access to equipment management and configuration
- **HR Manager**: Manage equipment assignments and employee records
- **Administrator**: Complete system access and configuration

### 6. Dashboard & Reporting
- **Equipment Status Overview**: Visualize equipment count by status
- **Value Analysis**: View total equipment value by category
- **Warranty Alerts**: See equipment with warranty expiring soon
- **Status History**: Complete audit trail of equipment status changes

### 7. Custom Status Widget
- **Visual Status Indicators**: Color-coded status with distinct icons
- **Hover Tooltips**: Show last status change date on hover
- **Status History Popup**: Click to view complete status change history
- **List View Integration**: Works seamlessly in equipment list view

## Installation

1. Copy the `it_equipment_management` folder to `addons/` directory
2. Update the app list in Odoo
3. Install the module from Apps menu
4. Configure user groups and permissions
5. Set up equipment categories and suppliers

## Configuration

### Setting Up Security Groups

1. Go to **IT Equipment > Configuration**
2. Create or modify user access:
   - **Equipment - Employee**: Basic read access
   - **Equipment - IT Manager**: Full management access
   - **Equipment - HR Manager**: Assignment management
   - **Equipment - Administrator**: Complete control

### Adding Equipment

1. Go to **IT Equipment > Management > Equipment**
2. Click "Create" to add new equipment
3. Fill in required fields:
   - Equipment Name
   - Serial Number (must be unique)
   - Model
   - Category
   - Acquisition Date
   - Acquisition Value
   - Warranty Details

### Assigning Equipment

1. Select an equipment in "Stock" status
2. Click "Assign Equipment"
3. Select the employee
4. Set assignment date
5. Specify equipment condition
6. Click "Create"

### Managing Warranty

- The system automatically checks warranty expiry daily
- Notifications are sent 30 days before expiry
- View expiring warranties in **IT Equipment > Reports & Analytics > Warranty Expiring Soon**

## Usage

### Creating Equipment Records

```
Name: Dell Laptop XPS 13
Serial Number: DLXPS123456
Model: XPS 13 9310
Category: Laptops
Acquisition Date: 2024-01-15
Acquisition Value: 1500.00 EUR
Warranty Start: 2024-01-15
Warranty Period: 24 months
Supplier: Dell Computers
```

### Equipment Assignment Workflow

1. Equipment starts in "Stock" status
2. Manager assigns to employee → Status changes to "Assigned"
3. Employee signs receipt (proces-verbal)
4. Upon return: Equipment returns to "Stock" status
5. System tracks complete assignment history

### Warranty Notification Process

1. Cron job runs daily (02:00 AM)
2. Checks all equipment with warranty expiring in 30 days
3. Sends notification email to supplier/IT manager
4. Marks notification as sent to avoid duplicates
5. Can be manually triggered via Equipment model

## Reports & Analytics

### Dashboard
- **Equipment by Status**: Visual breakdown of equipment status
- **Value by Category**: Financial overview of inventory
- **Warranty Status**: Equipment requiring attention

### Available Views
- **List View**: Table format with status widget
- **Form View**: Detailed equipment information
- **Kanban View**: Visual organization by status
- **Tree View**: Category hierarchy

## Data Models

### Equipment (equipment.equipment)
Stores all IT equipment information with warranty and assignment tracking

### Equipment Category (equipment.category)
Categorizes equipment (Laptops, Phones, Monitors, etc.)

### Equipment Assignment (equipment.assignment)
Tracks equipment assignments to employees with dates and conditions

### Equipment Status Change (equipment.status.change)
Maintains complete audit trail of equipment status changes

## API Methods

### Equipment Model

- `check_warranty_expiry()`: Check and notify about expiring warranties
- `action_assign()`: Open assignment dialog
- `action_discard()`: Mark equipment as discarded
- `action_return_to_stock()`: Return equipment to stock
- `get_status_history()`: Retrieve status change history
- `action_view_assignments()`: View assignment history

### Assignment Model

- `action_generate_handover_report()`: Generate PDF report
- `action_close_assignment()`: Close and return equipment
- `action_send_handover_report()`: Email report to stakeholders

## Customization

### Add Custom Equipment Categories

Edit `data/equipment_category_data.xml` to add more categories:

```xml
<record id="equipment_category_custom" model="equipment.category">
    <field name="name">Custom Equipment Type</field>
    <field name="code">CUS</field>
    <field name="description">Description...</field>
</record>
```

### Extend Equipment Model

Create a custom module that extends `equipment.equipment`:

```python
class EquipmentExtended(models.Model):
    _inherit = 'equipment.equipment'
    
    custom_field = fields.Char(string='Custom Field')
```

### Customize Reports

Modify `reports/handover_report_template.xml` to change report layout

### Extend Status Widget

Customize styles in `static/src/css/status_widget.css`
Modify template in `static/src/xml/templates.xml`

## Email Templates

### Warranty Expiry Notification

- **To**: Equipment Supplier
- **Trigger**: 30 days before warranty expiry
- **Content**: Equipment details and warranty information
- **Frequency**: Daily check, once per equipment

## Cron Jobs

### Check Warranty Expiry
- **Schedule**: Daily at 02:00 AM
- **Action**: Checks expiring warranties and sends notifications
- **Configuration**: Edit in **IT Equipment > Configuration > Cron Jobs**

## Troubleshooting

### Warranty Notifications Not Sending
1. Check email configuration in Odoo settings
2. Verify supplier email is set on equipment supplier
3. Check if notification already sent (warranty_expiry_notification_sent field)
4. Manually trigger: Equipment > check_warranty_expiry()

### Status Widget Not Displaying
1. Ensure assets are rebuilt (System > Flush Caches)
2. Clear browser cache
3. Check if 'equipment_status_widget' is properly registered
4. Verify CSS and JS files are loaded

### Permission Issues
1. Add user to appropriate security group
2. Check model access rules in **Security > Access Rights**
3. Verify group-based access control

## Future Enhancements

- Mobile app for equipment assignment
- QR code scanning for equipment
- Advanced analytics and dashboards
- Integration with asset management accounting
- Maintenance scheduling
- Equipment depreciation tracking
- Cost center allocation
- Cross-site equipment transfers

## Support

For issues or questions, contact the IT Department or system administrator.

## License

This module is licensed under AGPL-3 license.

---

**Version**: 19.0.1.0.0
**Last Updated**: 2024-05-15
**Maintained By**: IT Team
