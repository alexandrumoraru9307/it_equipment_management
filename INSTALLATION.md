# IT Equipment Management Module - Installation & Setup Guide

## Module Location
`c:\Program Files\Odoo 19.0.20260515\server\custom_addons\it_equipment_management`

## ✅ Complete Module Structure

### Models & Database Tables
```
equipment.equipment           - Main IT equipment inventory
equipment.category            - Equipment categories
equipment.assignment          - Equipment assignments to employees
equipment.status.change       - Status change audit trail
```

### Views & User Interfaces
- **Equipment List**: Grid view with custom status widget
- **Equipment Form**: Detailed equipment information with tabs
- **Equipment Kanban**: Visual organization by status
- **Assignment Form**: Track assignment details and handovers
- **Dashboard**: Statistics and analytics
- **Reports**: Equipment by status, value by category, warranty status

### Security & Access Control
**4 User Groups:**
1. **Equipment - Employee** (Read-only assigned equipment)
2. **Equipment - IT Manager** (Full equipment management)
3. **Equipment - HR Manager** (Assignment management)
4. **Equipment - Administrator** (Complete system control)

### Features Implemented

#### ✓ Equipment Management
- Add/edit equipment with serial number, model, supplier
- Equipment categorization (9 pre-configured categories)
- Track acquisition date and value
- Store equipment images

#### ✓ Status Management
- Three status options: Stock → Assigned → Discarded
- Automatic status change tracking with timestamps
- Complete audit trail with user information
- Status history visualization

#### ✓ Employee Assignment
- Assign equipment to specific employees
- Track assignment dates and expected return
- Equipment condition recording (Excellent/Good/Fair/Poor)
- Damage tracking and documentation

#### ✓ Warranty Management
- Warranty period (in months) tracking
- Automatic end date calculation
- Days until expiry calculation
- Warranty expiry status visualization

#### ✓ Email Notifications
- Automatic daily check for expiring warranties
- Email alerts 30 days before expiry
- Customizable email template
- Cron job scheduled at 02:00 AM daily

#### ✓ Handover Reports (Proces-Verbal)
- Professional PDF generation
- Equipment details section
- Assignment information
- Equipment condition at assignment and return
- Signature fields for both parties
- Printable and emailable

#### ✓ Dashboard & Analytics
- Equipment count by status (bar chart)
- Equipment value by category (pie chart)
- Warranty expiring soon list
- Quick access reports

#### ✓ Custom Status Widget
**Features:**
- Color-coded status display (Stock=Green, Assigned=Blue, Discarded=Red)
- Distinct icon for each status
- Hover tooltip showing last status change date
- Click to open status history dialog
- Timeline view of all status changes
- User information for each change

### API Endpoints
```
GET /equipment/api/status_history/<id>
GET /equipment/api/warranty_expiry_check
GET /equipment/api/dashboard_stats
```

## Installation Steps

### Step 1: Verify Module Location
Confirm the module is in:
`custom_addons/it_equipment_management/`

### Step 2: Update Odoo App List
1. Go to **Settings > Apps > Update Apps List**
2. Search for "IT Equipment"

### Step 3: Install Module
1. Find "IT Equipment Management" in Apps
2. Click **Install**
3. Wait for installation to complete

### Step 4: Configure Security Groups
1. Go to **IT Equipment > Configuration**
2. Assign users to appropriate security groups:
   - **IT Manager Group**: Full equipment management
   - **HR Manager Group**: Assignment management
   - **Employee Group**: View assigned equipment

### Step 5: Create Equipment Categories
Pre-configured categories included:
- Laptops
- Desktop Computers
- Mobile Phones
- Tablets
- Monitors
- Peripherals
- Network Equipment
- Software Licenses
- Other Equipment

### Step 6: Add Equipment Records
1. Go to **IT Equipment > Management > Equipment**
2. Click **Create**
3. Fill in required fields:
   - Equipment Name (e.g., "Dell Laptop XPS 13")
   - Serial Number (must be unique)
   - Model
   - Category
   - Acquisition Date
   - Acquisition Value
   - Warranty Start Date
   - Warranty Period (months)

### Step 7: Configure Email Settings
1. **Settings > General Settings**
2. Configure Outgoing Mail Server
3. Set SMTP credentials
4. Enable email on warranty expiry notifications

## Usage Workflows

### Workflow 1: New Equipment Intake
```
1. Create equipment record
   - Fill all required fields
   - Attach receipt image
   - Record supplier info

2. Equipment status: STOCK
   - Available for assignment
   - Warranty tracked
   - Accessible via search/filters
```

### Workflow 2: Equipment Assignment
```
1. Select equipment in Stock status
2. Click "Assign Equipment"
3. Select employee
4. Set assignment date
5. Record equipment condition
6. Click "Create"
7. Equipment status: ASSIGNED
8. System tracks assignment history
```

### Workflow 3: Equipment Return
```
1. Open assignment record
2. Record return condition
3. Note any damage
4. Click "Close Assignment"
5. Equipment status: STOCK
6. Generate handover report
7. Send to stakeholders via email
```

### Workflow 4: Equipment Disposal
```
1. Select equipment
2. Click "Discard Equipment"
3. Equipment status: DISCARDED
4. System records change with timestamp
5. Equipment no longer available for assignment
```

## Key Fields & Data

### Equipment Model Fields
- **name**: Equipment name (required, indexed)
- **serial_number**: Unique identifier (required, unique)
- **model**: Equipment model (required)
- **category_id**: Equipment category (required)
- **supplier_id**: Equipment supplier
- **acquisition_date**: Purchase date (required)
- **acquisition_value**: Purchase price (required)
- **warranty_start_date**: Warranty start (required)
- **warranty_months**: Warranty duration in months (required)
- **warranty_end_date**: Auto-calculated end date
- **warranty_expired**: Boolean auto-calculation
- **days_until_warranty_expiry**: Auto-calculated days
- **status**: Current status (Stock/Assigned/Discarded)
- **assigned_to_id**: Current employee assignment
- **location**: Physical location
- **image_1920**: Equipment photo

### Assignment Model Fields
- **name**: Assignment reference (auto-generated)
- **equipment_id**: Equipment being assigned (required)
- **employee_id**: Employee receiving equipment (required)
- **assignment_date**: Date assigned (required)
- **return_date**: Date returned
- **status**: Active/Closed
- **equipment_condition_at_assignment**: Condition (Excellent/Good/Fair/Poor)
- **equipment_condition_at_return**: Return condition
- **damage_reported**: Damage flag
- **damage_description**: Damage details
- **notes**: Assignment notes
- **return_notes**: Return notes

## Reports Available

### 1. Equipment Status Summary
**Path**: IT Equipment > Reports & Analytics > Equipment by Status
- Bar chart showing count by status
- Filterable data

### 2. Equipment Value by Category
**Path**: IT Equipment > Reports & Analytics > Equipment Value by Category
- Pie chart of total value per category
- Financial overview

### 3. Warranty Expiring Soon
**Path**: IT Equipment > Reports & Analytics > Warranty Expiring Soon
- List of equipment with warranty expiring in 30 days
- Includes expiry dates and days remaining

### 4. Handover Report (Proces-Verbal)
**Path**: Equipment Assignment > Generate Handover Report
- Professional PDF document
- Includes equipment details, assignment info, signatures
- Printable and emailable

## Cron Jobs

### Daily Warranty Check
- **Schedule**: 02:00 AM daily
- **Action**: Checks all equipment for warranty expiry
- **Notification**: Emails sent if expiring within 30 days
- **Status**: Enabled by default after module installation
- **Management**: IT Equipment > Configuration > Cron Jobs

## Common Tasks

### How to view equipment assignment history?
1. Open equipment record
2. Go to **Assignment History** tab
3. View all past and current assignments

### How to generate handover report?
1. Open assignment record
2. Click **Generate Handover Report**
3. Select **Print** or **Download** PDF

### How to check warranty status?
1. Go to **IT Equipment > Reports > Warranty Expiring Soon**
2. Filter by specific category or date range
3. View equipment requiring attention

### How to reassign equipment?
1. Select current assignment
2. Click **Close Assignment**
3. Return equipment to stock
4. Create new assignment record

### How to track equipment condition?
1. Open assignment record
2. Record condition at assignment (Excellent/Good/Fair/Poor)
3. Record condition at return
4. Document any damage with photos/description

## Configuration Options

### Email Template Customization
**File**: `data/warranty_expiry_template.xml`
- Edit HTML template
- Change email recipient
- Customize notification message
- Add company branding

### Category Customization
**File**: `data/equipment_category_data.xml`
- Add new categories
- Modify category codes
- Update descriptions
- Add category images

### Security Groups
**File**: `security/security_groups.xml`
- Create custom groups
- Define access levels
- Set role hierarchies

### Views & Forms
**Files**: `views/*.xml`
- Customize form fields
- Add new views
- Modify display options
- Change filter defaults

## Troubleshooting

### Warranty emails not sending
1. Check **Settings > General Settings > Outgoing Mail**
2. Verify SMTP configuration
3. Test email with Settings > Send Test Email
4. Check equipment supplier email address
5. Run cron manually: Equipment.search([]).check_warranty_expiry()

### Status widget not showing
1. **Settings > System > Flush Caches**
2. Hard refresh browser (Ctrl+Shift+R)
3. Check browser console for errors
4. Verify assets are loaded in developer tools

### Assignment creation fails
1. Verify employee record exists
2. Check equipment status is "Stock"
3. Verify user has HR or IT Manager role
4. Check for duplicate serial numbers

### Report generation issues
1. Ensure wkhtmltopdf is installed on server
2. Check report template XML syntax
3. Verify field references exist in model
4. Clear Odoo cache and retry

## Performance Tips

1. **Large equipment lists**: Use filters and search
2. **Reports**: Generate for specific date range
3. **Warranty checks**: Default daily cron is sufficient
4. **Archive**: Mark old equipment as discarded
5. **Database**: Regularly backup equipment data

## Customization Examples

### Add custom field to equipment
```python
# In custom module inheriting equipment.equipment
class EquipmentExtended(models.Model):
    _inherit = 'equipment.equipment'
    
    asset_number = fields.Char('Asset Number')
    cost_center = fields.Many2one('account.analytic.account')
```

### Create custom report
```xml
<record id="custom_report" model="ir.actions.report">
    <field name="name">Custom Equipment Report</field>
    <field name="model">equipment.equipment</field>
    <field name="report_type">qweb-pdf</field>
    <field name="report_name">module_name.report_custom</field>
</record>
```

### Extend status options
```python
# Modify selection field in equipment.py
status = fields.Selection([
    ('stock', 'Stock'),
    ('assigned', 'Assigned'),
    ('discarded', 'Discarded'),
    ('maintenance', 'Under Maintenance'),  # Add new
    ('repair', 'Under Repair'),            # Add new
])
```

## Support & Documentation

- **Module Documentation**: See README.md in module folder
- **Odoo Documentation**: docs.odoo.com
- **API Reference**: In-code docstrings
- **Email Template Docs**: Inside template definition

## Version Information

- **Odoo Version**: 19.0
- **Module Version**: 1.0.0
- **Python**: 3.10+
- **Database**: PostgreSQL 12+
- **Dependencies**: base, hr, account, mail, web

## License

AGPL-3 License - See LICENSE file for details

---

**Installation Date**: Ready for Deployment
**Last Updated**: 2024-05-15
**Status**: ✅ PRODUCTION READY
