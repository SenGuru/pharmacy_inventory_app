import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

fig, ax = plt.subplots(1, 1, figsize=(20, 28))
ax.set_xlim(0, 20)
ax.set_ylim(0, 100)
ax.axis('off')

# Colors
color_start = '#90EE90'
color_home = '#87CEEB'
color_screen = '#E6F3FF'
color_process = '#FFF4E6'
color_decision = '#FFE4B5'
color_success = '#98FB98'
color_error = '#FFB6C6'
color_db = '#F0FFF0'

def draw_box(x, y, w, h, text, color, style='round'):
    if style == 'round':
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1",
                            facecolor=color, edgecolor='black', linewidth=2)
    elif style == 'diamond':
        # Draw diamond for decisions
        points = [[x+w/2, y+h], [x+w, y+h/2], [x+w/2, y], [x, y+h/2]]
        polygon = mpatches.Polygon(points, facecolor=color, edgecolor='black', linewidth=2)
        ax.add_patch(polygon)
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=8, weight='bold', wrap=True)
        return
    elif style == 'cylinder':
        # Database symbol
        ellipse_top = mpatches.Ellipse((x+w/2, y+h), w/2, h/8, facecolor=color, edgecolor='black', linewidth=2)
        rect = mpatches.Rectangle((x, y+h-h/8), w, h-h/8, facecolor=color, edgecolor='black', linewidth=2)
        ellipse_bottom = mpatches.Ellipse((x+w/2, y), w/2, h/8, facecolor=color, edgecolor='black', linewidth=2)
        ax.add_patch(rect)
        ax.add_patch(ellipse_top)
        ax.add_patch(ellipse_bottom)
        ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=8, weight='bold')
        return

    ax.add_patch(box)
    ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=8, weight='bold', wrap=True)

def draw_arrow(x1, y1, x2, y2, label='', style='->'):
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                           arrowstyle=style, mutation_scale=20,
                           linewidth=1.5, color='black')
    ax.add_patch(arrow)
    if label:
        mid_x, mid_y = (x1+x2)/2, (y1+y2)/2
        ax.text(mid_x, mid_y, label, fontsize=7, ha='center',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='none'))

# Title
ax.text(10, 98, 'Pharmacy Inventory App - Complete Workflow',
        ha='center', fontsize=16, weight='bold')

# Start
draw_box(8.5, 94, 3, 1.5, 'App Launch\nStart', color_start, 'round')

# Initialize
draw_arrow(10, 94, 10, 92.5)
draw_box(8, 91, 4, 1.5, 'Initialize App\nScreenUtil & MaterialApp', color_process)

# Home Screen
draw_arrow(10, 91, 10, 89)
draw_box(8, 87, 4, 2, 'HOME SCREEN\n4 Menu Cards', color_home)

# Four main branches
# Branch 1: View Products (LEFT)
draw_arrow(8, 88, 4, 88, 'View Products')
draw_box(0.5, 86, 3, 1.5, 'Products List\nScreen', color_screen)
draw_arrow(2, 86, 2, 84.5)
draw_box(0.5, 83, 3, 1.5, 'Load Products\nfrom DB', color_process)
draw_arrow(2, 83, 2, 81.5)
draw_box(0.5, 79.5, 3, 2, 'Products\nExist?', color_decision, 'diamond')
draw_arrow(2, 79.5, 2, 77.5, 'Yes')
draw_box(0.5, 76, 3, 1.5, 'Display Product\nList + Search', color_screen)

# Search
draw_arrow(3.5, 76.75, 5.5, 76.75, 'Search')
draw_box(5.5, 76, 3, 1.5, 'Filter by\nName/Category', color_process)
draw_arrow(5.5, 76.75, 3.5, 76.75)

# Edit Flow
draw_arrow(2, 76, 2, 74.5, 'Edit')
draw_box(0.5, 73, 3, 1.5, 'Edit Product\nScreen', color_screen)
draw_arrow(2, 73, 2, 71.5)
draw_box(0.5, 70, 3, 1.5, 'Modify Product\nDetails', color_process)
draw_arrow(2, 70, 2, 68.5)
draw_box(0.5, 66.5, 3, 2, 'Form\nValid?', color_decision, 'diamond')
draw_arrow(0.5, 67.5, -1, 67.5, 'No')
draw_box(-3, 67, 2, 1, 'Show\nError', color_error)
draw_arrow(-1, 67.5, -1, 71)
draw_arrow(-1, 71, 0.5, 71)
draw_arrow(2, 66.5, 2, 65, 'Yes')
draw_box(0.5, 63.5, 3, 1.5, 'Update in DB\n+ Timestamp', color_db)
draw_arrow(2, 63.5, 2, 62)
draw_box(0.5, 60.5, 3, 1.5, 'Success\nMessage', color_success)
draw_arrow(2, 60.5, 2, 59)
draw_box(0.5, 57.5, 3, 1.5, 'Reload Products\nList', color_process)
draw_arrow(2, 57.5, 2, 76)

# Delete Flow
draw_arrow(0.5, 76.75, -1.5, 76.75, 'Delete')
draw_box(-4, 76, 2.5, 1.5, 'Confirm\nDelete?', color_decision, 'diamond')
draw_arrow(-2.75, 76, -2.75, 74.5, 'Yes')
draw_box(-4, 73, 2.5, 1.5, 'Delete\nfrom DB', color_db)
draw_arrow(-2.75, 73, -2.75, 71.5)
draw_box(-4, 70, 2.5, 1.5, 'Success\nMessage', color_success)
draw_arrow(-2.75, 70, -2.75, 60)
draw_arrow(-2.75, 60, 0.5, 60)

# Branch 2: Add Product (CENTER-LEFT)
draw_arrow(8, 87.5, 6, 85, 'Add Product')
draw_box(5, 83.5, 3, 1.5, 'Add Product\nScreen', color_screen)
draw_arrow(6.5, 83.5, 6.5, 82)
draw_box(5, 80.5, 3, 1.5, 'Display Form\nName/Qty/Price', color_screen)
draw_arrow(6.5, 80.5, 6.5, 79)
draw_box(5, 77.5, 3, 1.5, 'User Enters\nDetails', color_process)
draw_arrow(6.5, 77.5, 6.5, 76)
draw_box(5, 74, 3, 2, 'Valid\nInput?', color_decision, 'diamond')
draw_arrow(5, 75, 3.5, 75, 'No')
draw_box(1.5, 74.5, 2, 1, 'Show\nError', color_error)
draw_arrow(3.5, 75, 3.5, 78)
draw_arrow(3.5, 78, 5, 78)
draw_arrow(6.5, 74, 6.5, 72.5, 'Yes')
draw_box(5, 71, 3, 1.5, 'Create Product\nObject', color_process)
draw_arrow(6.5, 71, 6.5, 69.5)
draw_box(5, 68, 3, 1.5, 'Insert into\nDatabase', color_db)
draw_arrow(6.5, 68, 6.5, 66.5)
draw_box(5, 65, 3, 1.5, 'Success\nMessage', color_success)
draw_arrow(6.5, 65, 8, 63)

# Branch 3: Transaction (CENTER-RIGHT)
draw_arrow(12, 87.5, 14, 85, 'New Transaction')
draw_box(13, 83.5, 3, 1.5, 'Transaction\nScreen', color_screen)
draw_arrow(14.5, 83.5, 14.5, 82)
draw_box(13, 80.5, 3, 1.5, 'Load Products\nfrom DB', color_process)
draw_arrow(14.5, 80.5, 14.5, 79)
draw_box(13, 77.5, 3, 1.5, 'Display Dropdown\n+ Qty Field', color_screen)
draw_arrow(14.5, 77.5, 14.5, 76)
draw_box(13, 74, 3, 2, 'Product\nSelected?', color_decision, 'diamond')
draw_arrow(14.5, 74, 14.5, 72.5, 'Yes')
draw_box(13, 71, 3, 1.5, 'Show Stock\n& Price', color_screen)
draw_arrow(14.5, 71, 14.5, 69.5)
draw_box(13, 68, 3, 1.5, 'Enter Quantity', color_process)
draw_arrow(14.5, 68, 14.5, 66.5)
draw_box(13, 65, 3, 1.5, 'Auto-Calculate\nTotal Amount', color_process)
draw_arrow(14.5, 65, 14.5, 63.5)
draw_box(13, 61.5, 3, 2, 'Quantity\nValid?', color_decision, 'diamond')
draw_arrow(16, 62.5, 17.5, 62.5, 'No')
draw_box(17.5, 62, 2, 1, 'Show\nError', color_error)
draw_arrow(17.5, 62.5, 17.5, 78)
draw_arrow(17.5, 78, 16, 78)
draw_arrow(14.5, 61.5, 14.5, 60, 'Yes')
draw_box(13, 58, 3, 2, 'Stock\nSufficient?', color_decision, 'diamond')
draw_arrow(16, 59, 17.5, 59, 'No')
draw_box(17.5, 58.5, 2, 1, 'Insufficient\nStock', color_error)
draw_arrow(17.5, 59, 17.5, 78)
draw_arrow(14.5, 58, 14.5, 56.5, 'Yes')
draw_box(13, 55, 3, 1.5, 'Create Transaction\nObject', color_process)
draw_arrow(14.5, 55, 14.5, 53.5)
draw_box(13, 52, 3, 1.5, 'Update Stock\n& Insert Trans', color_db)
draw_arrow(14.5, 52, 14.5, 50.5)
draw_box(13, 49, 3, 1.5, 'Update Revenue\n& Success Msg', color_success)
draw_arrow(14.5, 49, 12, 47)

# Branch 4: Transaction History (RIGHT)
draw_arrow(12, 88, 17.5, 88, 'View History')
draw_box(17, 86, 3, 1.5, 'Transaction\nHistory Screen', color_screen)
draw_arrow(18.5, 86, 18.5, 84.5)
draw_box(17, 83, 3, 1.5, 'Load Transactions\nJOIN Products', color_process)
draw_arrow(18.5, 83, 18.5, 81.5)
draw_box(17, 79.5, 3, 2, 'Transactions\nExist?', color_decision, 'diamond')
draw_arrow(18.5, 79.5, 18.5, 78, 'Yes')
draw_box(17, 76.5, 3, 1.5, 'Display List\nSorted by Date', color_screen)
draw_arrow(18.5, 76.5, 18.5, 75)
draw_box(17, 73.5, 3, 1.5, 'Show Details\nName/Qty/Amount', color_screen)

draw_arrow(18.5, 73.5, 18.5, 60)
draw_arrow(18.5, 60, 12, 60)

# Empty states
draw_arrow(3.5, 79.5, 5, 79.5, 'No')
draw_box(5, 79, 2, 1, 'No Products\nFound', color_screen)
draw_arrow(7, 79.5, 7, 60)
draw_arrow(7, 60, 12, 60)

draw_arrow(17, 80.5, 15.5, 80.5, 'No')
draw_box(14, 80, 1.5, 1, 'No Trans\nYet', color_screen)
draw_arrow(14.75, 80, 14.75, 60)

# Back to Home
draw_arrow(8, 63, 8, 87, 'Back')
draw_arrow(12, 47, 10, 87, 'Back')
draw_arrow(12, 60, 10, 87, 'Back')

# Database representation
draw_box(9, 44, 2, 2, 'SQLite\nDB', color_db, 'cylinder')
ax.text(10, 41.5, 'Products Table\nTransactions Table', ha='center', fontsize=7)

# Legend
legend_y = 38
ax.text(1, legend_y, 'Legend:', fontsize=10, weight='bold')
draw_box(0.5, legend_y-1.5, 2, 0.8, 'Start/End', color_start)
draw_box(0.5, legend_y-2.5, 2, 0.8, 'Main Screen', color_home)
draw_box(0.5, legend_y-3.5, 2, 0.8, 'Screen', color_screen)
draw_box(0.5, legend_y-4.5, 2, 0.8, 'Process', color_process)
draw_box(0.5, legend_y-5.5, 2, 0.8, 'Success', color_success)
draw_box(0.5, legend_y-6.5, 2, 0.8, 'Error', color_error)
draw_box(0.5, legend_y-7.5, 2, 0.8, 'Database', color_db)

# Database Schema
schema_x = 4
ax.text(schema_x+2.5, legend_y, 'Database Schema:', fontsize=10, weight='bold')
draw_box(schema_x, legend_y-2, 2, 1.5, 'PRODUCTS\nid, name, qty\nprice, category', color_db)
draw_box(schema_x+3, legend_y-2, 2.5, 1.5, 'TRANSACTIONS\nid, product_id\nqty_sold, amount', color_db)
draw_arrow(schema_x+2, legend_y-1.25, schema_x+3, legend_y-1.25, '1:N')

# Key Features
features_x = 10
ax.text(features_x+2, legend_y, 'Key Features:', fontsize=10, weight='bold')
features = [
    'Add/Edit/Delete Products',
    'Search by Name/Category',
    'Process Sales Transactions',
    'Auto Stock Deduction',
    'Transaction History',
    'Input Validation',
    'Stock Validation',
    'Revenue Tracking'
]
for i, feature in enumerate(features):
    ax.text(features_x, legend_y-1-i*0.6, f'• {feature}', fontsize=7)

plt.tight_layout()
plt.savefig('C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\pharmacy_workflow.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("Flowchart saved as pharmacy_workflow.png")
