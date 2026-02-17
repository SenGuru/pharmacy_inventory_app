import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

# Create figure
fig, ax = plt.subplots(figsize=(28, 40))
ax.set_xlim(0, 28)
ax.set_ylim(0, 120)
ax.axis('off')

# Professional color palette
COLORS = {
    'start': '#4CAF50',
    'end': '#4CAF50',
    'process': '#2196F3',
    'decision': '#FFC107',
    'io': '#9C27B0',
    'data': '#00BCD4',
    'error': '#F44336',
    'success': '#8BC34A'
}

def create_box(x, y, w, h, text, color, shape='box'):
    """Create a flowchart box"""
    if shape == 'box':
        box = FancyBboxPatch((x-w/2, y-h/2), w, h,
                            boxstyle="round,pad=0.1",
                            facecolor=color,
                            edgecolor='#333',
                            linewidth=2)
        ax.add_patch(box)
    elif shape == 'diamond':
        points = [[x, y+h/2], [x+w/2, y], [x, y-h/2], [x-w/2, y]]
        poly = mpatches.Polygon(points,
                               facecolor=color,
                               edgecolor='#333',
                               linewidth=2)
        ax.add_patch(poly)
    elif shape == 'parallelogram':
        points = [[x-w/2+0.3, y-h/2], [x+w/2, y-h/2],
                  [x+w/2-0.3, y+h/2], [x-w/2, y+h/2]]
        poly = mpatches.Polygon(points,
                               facecolor=color,
                               edgecolor='#333',
                               linewidth=2)
        ax.add_patch(poly)
    elif shape == 'cylinder':
        # Database cylinder
        from matplotlib.patches import Ellipse
        rect = Rectangle((x-w/2, y-h/2+0.15), w, h-0.3,
                        facecolor=color,
                        edgecolor='#333',
                        linewidth=2)
        ax.add_patch(rect)
        top = Ellipse((x, y+h/2), w, 0.3,
                     facecolor=color,
                     edgecolor='#333',
                     linewidth=2)
        ax.add_patch(top)
        bottom = Ellipse((x, y-h/2), w, 0.3,
                        facecolor=color,
                        edgecolor='#333',
                        linewidth=2)
        ax.add_patch(bottom)

    # Add text
    ax.text(x, y, text,
           ha='center', va='center',
           fontsize=10, weight='bold',
           color='white' if color in ['#4CAF50', '#2196F3', '#9C27B0', '#F44336'] else '#333',
           wrap=True)

def create_arrow(x1, y1, x2, y2, label='', style='straight'):
    """Create an arrow between two points"""
    if style == 'straight':
        arrow = FancyArrowPatch((x1, y1), (x2, y2),
                               arrowstyle='->',
                               mutation_scale=20,
                               linewidth=2,
                               color='#333',
                               zorder=1)
    else:
        arrow = FancyArrowPatch((x1, y1), (x2, y2),
                               arrowstyle='->',
                               mutation_scale=20,
                               linewidth=2,
                               color='#333',
                               connectionstyle="arc3,rad=.3",
                               zorder=1)
    ax.add_patch(arrow)

    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x, mid_y, label,
               fontsize=9,
               ha='center', va='bottom',
               bbox=dict(boxstyle='round,pad=0.3',
                        facecolor='white',
                        edgecolor='#666',
                        linewidth=1))

# Title
ax.text(14, 117, 'PHARMACY INVENTORY MANAGEMENT SYSTEM',
       fontsize=22, weight='bold', ha='center',
       bbox=dict(boxstyle='round,pad=0.5', facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=3))
ax.text(14, 115, 'Complete Application Workflow',
       fontsize=14, ha='center', style='italic', color='#666')

# START
y_pos = 112
create_box(14, y_pos, 3, 1.2, 'START', COLORS['start'], 'box')
create_arrow(14, y_pos-0.6, 14, y_pos-2)

# Initialize App
y_pos -= 3
create_box(14, y_pos, 4, 1.2, 'Initialize Application\nScreenUtil & Material App', COLORS['process'])
create_arrow(14, y_pos-0.6, 14, y_pos-2)

# HOME SCREEN
y_pos -= 3
create_box(14, y_pos, 5, 1.5, 'HOME SCREEN\n4 Main Menu Options', COLORS['io'])

# Four main branches
branch_y = y_pos - 3

# Labels for branches
ax.text(4, branch_y+1.5, 'View Products', fontsize=11, weight='bold', ha='center',
       bbox=dict(boxstyle='round,pad=0.3', facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=2))
ax.text(10, branch_y+1.5, 'Add Product', fontsize=11, weight='bold', ha='center',
       bbox=dict(boxstyle='round,pad=0.3', facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=2))
ax.text(18, branch_y+1.5, 'New Transaction', fontsize=11, weight='bold', ha='center',
       bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFF3E0', edgecolor='#FF9800', linewidth=2))
ax.text(24, branch_y+1.5, 'View History', fontsize=11, weight='bold', ha='center',
       bbox=dict(boxstyle='round,pad=0.3', facecolor='#FCE4EC', edgecolor='#E91E63', linewidth=2))

# Draw branch arrows from home
create_arrow(14, y_pos-0.75, 4, branch_y+0.5, '', 'curved')
create_arrow(14, y_pos-0.75, 10, branch_y+0.5, '', 'curved')
create_arrow(14, y_pos-0.75, 18, branch_y+0.5, '', 'curved')
create_arrow(14, y_pos-0.75, 24, branch_y+0.5, '', 'curved')

# ==================== BRANCH 1: VIEW PRODUCTS ====================
x1 = 4
y = branch_y - 1
create_box(x1, y, 3, 1, 'Products List Screen', COLORS['io'])
create_arrow(x1, y-0.5, x1, y-1.5)

y -= 2
create_box(x1, y, 3, 1, 'Load Products\nfrom Database', COLORS['data'])
create_arrow(x1, y-0.5, x1, y-1.5)

y -= 2
create_box(x1, y, 2.5, 1.2, 'Products\nExist?', COLORS['decision'], 'diamond')
create_arrow(x1, y-0.8, x1, y-1.7, 'Yes')

y -= 2.5
create_box(x1, y, 3, 1, 'Display Product List\n+ Search Bar', COLORS['io'])

# Search sub-flow
create_arrow(x1+1.5, y, x1+4.5, y, 'Search')
create_box(x1+4.5, y, 2.5, 1, 'Filter Products', COLORS['process'])
create_arrow(x1+4.5, y-0.5, x1+4.5, y+1)
create_arrow(x1+4.5, y+1, x1+1.5, y+1)

# Edit sub-flow
create_arrow(x1, y-0.5, x1, y-1.5, 'Edit')
y -= 2
create_box(x1, y, 3, 1, 'Edit Product Screen', COLORS['io'])
create_arrow(x1, y-0.5, x1, y-1.5)

y -= 2
create_box(x1, y, 3, 1, 'Modify Product Details', COLORS['process'])
create_arrow(x1, y-0.5, x1, y-1.5)

y -= 2
create_box(x1, y, 2.5, 1.2, 'Form\nValid?', COLORS['decision'], 'diamond')
create_arrow(x1+1.25, y, x1+3, y, 'No')
create_box(x1+3, y, 1.5, 0.8, 'Show Error', COLORS['error'])
create_arrow(x1+3, y+0.4, x1+3, y+3)
create_arrow(x1+3, y+3, x1+1.5, y+3)

create_arrow(x1, y-0.8, x1, y-1.7, 'Yes')
y -= 2.5
create_box(x1, y, 3, 1, 'Update Database\n+ Timestamp', COLORS['data'])
create_arrow(x1, y-0.5, x1, y-1.5)

y -= 2
create_box(x1, y, 3, 1, 'Show Success Message', COLORS['success'])
create_arrow(x1, y-0.5, x1, y-1.5)

y -= 2
create_box(x1, y, 3, 1, 'Reload Product List', COLORS['process'])

# Delete sub-flow (parallel to edit)
y_del = branch_y - 7
create_arrow(x1-1.5, y_del+2.5, x1-3, y_del+2, '', 'curved')
create_box(x1-3, y_del, 2.5, 1.2, 'Confirm\nDelete?', COLORS['decision'], 'diamond')
create_arrow(x1-3, y_del-0.8, x1-3, y_del-1.7, 'Yes')

y_del -= 2.5
create_box(x1-3, y_del, 2.5, 1, 'Delete from Database', COLORS['data'])
create_arrow(x1-3, y_del-0.5, x1-3, y_del-1.5)

y_del -= 2
create_box(x1-3, y_del, 2.5, 1, 'Show Success', COLORS['success'])

# No products flow
y_no = branch_y - 5
create_arrow(x1+1.25, y_no+1, x1+3, y_no, 'No')
create_box(x1+3, y_no, 2, 1, 'No Products\nFound', COLORS['error'])

# ==================== BRANCH 2: ADD PRODUCT ====================
x2 = 10
y = branch_y - 1
create_box(x2, y, 3, 1, 'Add Product Screen', COLORS['io'])
create_arrow(x2, y-0.5, x2, y-1.5)

y -= 2
create_box(x2, y, 3, 1, 'Display Input Form', COLORS['io'])
create_arrow(x2, y-0.5, x2, y-1.5)

y -= 2
create_box(x2, y, 3, 1, 'Enter Product Details\nName, Qty, Price, Cat', COLORS['process'])
create_arrow(x2, y-0.5, x2, y-1.5)

y -= 2
create_box(x2, y, 2.5, 1.2, 'Input\nValid?', COLORS['decision'], 'diamond')
create_arrow(x2+1.25, y, x2+3, y, 'No')
create_box(x2+3, y, 1.5, 0.8, 'Show Error', COLORS['error'])
create_arrow(x2+3, y+0.4, x2+3, y+2)
create_arrow(x2+3, y+2, x2+1.5, y+2)

create_arrow(x2, y-0.8, x2, y-1.7, 'Yes')
y -= 2.5
create_box(x2, y, 3, 1, 'Create Product Object', COLORS['process'])
create_arrow(x2, y-0.5, x2, y-1.5)

y -= 2
create_box(x2, y, 3, 1, 'Insert into Database', COLORS['data'])
create_arrow(x2, y-0.5, x2, y-1.5)

y -= 2
create_box(x2, y, 3, 1, 'Show Success Message', COLORS['success'])
create_arrow(x2, y-0.5, x2, y-1.5)

y -= 2
create_box(x2, y, 3, 1, 'Return to Home', COLORS['process'])

# ==================== BRANCH 3: TRANSACTION ====================
x3 = 18
y = branch_y - 1
create_box(x3, y, 3, 1, 'Transaction Screen', COLORS['io'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 3, 1, 'Load Products from DB', COLORS['data'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 3, 1, 'Display Product\nDropdown + Qty Field', COLORS['io'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 2.5, 1.2, 'Product\nSelected?', COLORS['decision'], 'diamond')
create_arrow(x3, y-0.8, x3, y-1.7, 'Yes')

y -= 2.5
create_box(x3, y, 3, 1, 'Show Stock & Price', COLORS['io'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 3, 1, 'Enter Quantity', COLORS['process'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 3, 1, 'Calculate Total Amount', COLORS['process'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 2.5, 1.2, 'Quantity\nValid?', COLORS['decision'], 'diamond')
create_arrow(x3+1.25, y, x3+3, y, 'No')
create_box(x3+3, y, 1.5, 0.8, 'Show Error', COLORS['error'])
create_arrow(x3+3, y+0.4, x3+3, y+10)
create_arrow(x3+3, y+10, x3+1.5, y+10)

create_arrow(x3, y-0.8, x3, y-1.7, 'Yes')
y -= 2.5
create_box(x3, y, 2.5, 1.2, 'Stock\nSufficient?', COLORS['decision'], 'diamond')
create_arrow(x3+1.25, y, x3+3, y, 'No')
create_arrow(x3+3, y, x3+3, y+12.5)

create_arrow(x3, y-0.8, x3, y-1.7, 'Yes')
y -= 2.5
create_box(x3, y, 3, 1, 'Create Transaction', COLORS['process'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 3, 1, 'Update Stock\n+ Insert Transaction', COLORS['data'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 3, 1, 'Update Revenue\n+ Show Success', COLORS['success'])
create_arrow(x3, y-0.5, x3, y-1.5)

y -= 2
create_box(x3, y, 3, 1, 'Return to Home', COLORS['process'])

# ==================== BRANCH 4: HISTORY ====================
x4 = 24
y = branch_y - 1
create_box(x4, y, 3, 1, 'History Screen', COLORS['io'])
create_arrow(x4, y-0.5, x4, y-1.5)

y -= 2
create_box(x4, y, 3, 1, 'Load Transactions\nJOIN Products', COLORS['data'])
create_arrow(x4, y-0.5, x4, y-1.5)

y -= 2
create_box(x4, y, 2.5, 1.2, 'Transactions\nExist?', COLORS['decision'], 'diamond')
create_arrow(x4, y-0.8, x4, y-1.7, 'Yes')

y -= 2.5
create_box(x4, y, 3, 1, 'Display Transaction List\nSorted by Date DESC', COLORS['io'])
create_arrow(x4, y-0.5, x4, y-1.5)

y -= 2
create_box(x4, y, 3, 1, 'Show Details:\nProduct, Qty, Amount', COLORS['io'])
create_arrow(x4, y-0.5, x4, y-1.5)

y -= 2
create_box(x4, y, 3, 1, 'Return to Home', COLORS['process'])

# No transactions
y_no_trans = branch_y - 5
create_arrow(x4-1.25, y_no_trans+1, x4-3, y_no_trans, 'No')
create_box(x4-3, y_no_trans, 2, 1, 'No Transactions', COLORS['error'])

# ==================== DATABASE SECTION ====================
db_y = 15
ax.text(14, db_y+2, 'DATABASE LAYER', fontsize=14, weight='bold', ha='center',
       bbox=dict(boxstyle='round,pad=0.4', facecolor='#E0F7FA', edgecolor='#00BCD4', linewidth=2))

create_box(9, db_y, 3.5, 1.5, 'PRODUCTS TABLE\nid, name, quantity\nprice, category\nlast_updated', COLORS['data'], 'cylinder')
create_box(19, db_y, 3.5, 1.5, 'TRANSACTIONS TABLE\nid, product_id\nquantity_sold\ntotal_amount\ntransaction_date', COLORS['data'], 'cylinder')

# Relationship
create_arrow(12.5, db_y, 15.5, db_y, '1:N')

# ==================== LEGEND ====================
legend_y = 8
ax.text(14, legend_y+2, 'LEGEND & KEY INFORMATION', fontsize=14, weight='bold', ha='center',
       bbox=dict(boxstyle='round,pad=0.4', facecolor='#F5F5F5', edgecolor='#666', linewidth=2))

# Legend items
legend_items = [
    ('Start/End', COLORS['start']),
    ('Process', COLORS['process']),
    ('Decision', COLORS['decision']),
    ('Input/Output', COLORS['io']),
    ('Database', COLORS['data']),
    ('Error', COLORS['error']),
    ('Success', COLORS['success'])
]

x_legend = 3
for i, (label, color) in enumerate(legend_items):
    y_leg = legend_y - i*0.9
    create_box(x_legend, y_leg, 2, 0.6, label, color)

# Features
x_feat = 10
ax.text(x_feat, legend_y+0.5, 'KEY FEATURES:', fontsize=11, weight='bold')
features = [
    '✓ Complete CRUD Operations',
    '✓ Real-time Search & Filter',
    '✓ Transaction Processing',
    '✓ Automatic Stock Management',
    '✓ Transaction History Tracking',
    '✓ Input Validation',
    '✓ Stock Level Validation',
    '✓ Revenue Tracking'
]
for i, feat in enumerate(features):
    ax.text(x_feat, legend_y - i*0.7, feat, fontsize=9)

# Tech Info
x_tech = 20
ax.text(x_tech, legend_y+0.5, 'TECHNOLOGY STACK:', fontsize=11, weight='bold')
tech = [
    'Framework: Flutter 3.9.2',
    'Database: SQLite',
    'UI: Material Design',
    'Responsive: ScreenUtil',
    'State: StatefulWidget',
    'Platform: Cross-platform'
]
for i, t in enumerate(tech):
    ax.text(x_tech, legend_y - i*0.7, t, fontsize=9)

# Footer
ax.text(14, 1, 'Pharmacy Inventory Management System - Complete Workflow Diagram',
       fontsize=10, ha='center', style='italic', color='#666')
ax.text(14, 0.3, 'Client: Rajesh | Location: Chennai | Version: 1.0',
       fontsize=8, ha='center', color='#999')

plt.tight_layout()
plt.savefig('C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\pharmacy_complete_workflow.png',
            dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
print("Professional flowchart created successfully!")
print("Saved as: pharmacy_complete_workflow.png")
