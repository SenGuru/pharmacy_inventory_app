import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

fig = plt.figure(figsize=(24, 32))
ax = fig.add_subplot(111)
ax.set_xlim(0, 24)
ax.set_ylim(0, 100)
ax.axis('off')

# Colors
START = '#90EE90'
HOME = '#87CEEB'
SCREEN = '#E6F3FF'
PROCESS = '#FFF4E6'
DECISION = '#FFE4B5'
SUCCESS = '#98FB98'
ERROR = '#FFB6C6'
DB = '#D4EDDA'

def box(x, y, w, h, text, color, fontsize=9):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                          facecolor=color, edgecolor='black', linewidth=1.5)
    ax.add_patch(rect)
    ax.text(x+w/2, y+h/2, text, ha='center', va='center',
            fontsize=fontsize, weight='bold', wrap=True)

def diamond(x, y, w, h, text, color):
    points = [[x+w/2, y+h], [x+w, y+h/2], [x+w/2, y], [x, y+h/2]]
    polygon = mpatches.Polygon(points, facecolor=color, edgecolor='black', linewidth=1.5)
    ax.add_patch(polygon)
    ax.text(x+w/2, y+h/2, text, ha='center', va='center', fontsize=8, weight='bold')

def arrow(x1, y1, x2, y2, label='', curved=False):
    if curved:
        connectionstyle = "arc3,rad=.3"
    else:
        connectionstyle = "arc3,rad=0"

    arr = FancyArrowPatch((x1, y1), (x2, y2),
                         arrowstyle='->', mutation_scale=15,
                         linewidth=1.2, color='black',
                         connectionstyle=connectionstyle)
    ax.add_patch(arr)
    if label:
        mid_x, mid_y = (x1+x2)/2, (y1+y2)/2
        ax.text(mid_x, mid_y, label, fontsize=7, ha='center',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

# Title
ax.text(12, 98, 'PHARMACY INVENTORY APP - WORKFLOW', ha='center',
        fontsize=18, weight='bold', family='Arial')

# START
box(10.5, 94, 3, 1.5, 'START\nApp Launch', START)
arrow(12, 94, 12, 92.5)

# Initialize
box(10.5, 91, 3, 1.5, 'Initialize\nScreenUtil & App', PROCESS)
arrow(12, 91, 12, 89)

# HOME SCREEN
box(10.5, 87, 3, 2, 'HOME SCREEN\n4 Menu Options', HOME, 10)

# ============ COLUMN 1: VIEW PRODUCTS ============
col1_x = 2
arrow(10.5, 88, col1_x+1.5, 88, 'View\nProducts', True)

box(col1_x, 85, 3, 1.2, 'Products List\nScreen', SCREEN)
arrow(col1_x+1.5, 85, col1_x+1.5, 83.5)

box(col1_x, 82.5, 3, 1, 'Load Products\nfrom DB', PROCESS)
arrow(col1_x+1.5, 82.5, col1_x+1.5, 81)

diamond(col1_x+0.25, 79.5, 2.5, 1.5, 'Products\nExist?', DECISION)
arrow(col1_x+1.5, 79.5, col1_x+1.5, 78, 'Yes')

box(col1_x, 76.5, 3, 1.5, 'Display List\n+ Search', SCREEN)

# Search branch
arrow(col1_x+3, 77.25, col1_x+5.5, 77.25)
box(col1_x+5.5, 76.5, 2.5, 1.5, 'Filter by\nName/Cat', PROCESS)
arrow(col1_x+5.5, 77.25, col1_x+3, 77.25)

# Edit branch
arrow(col1_x+1.5, 76.5, col1_x+1.5, 75, 'Edit')
box(col1_x, 73.5, 3, 1.2, 'Edit Product\nScreen', SCREEN)
arrow(col1_x+1.5, 73.5, col1_x+1.5, 72)

box(col1_x, 70.8, 3, 1.2, 'Modify Details', PROCESS)
arrow(col1_x+1.5, 70.8, col1_x+1.5, 69.3)

diamond(col1_x+0.25, 67.8, 2.5, 1.5, 'Valid?', DECISION)
arrow(col1_x, 68.55, col1_x-2, 68.55, 'No')
box(col1_x-3.5, 68.05, 1.5, 1, 'Error', ERROR, 8)
arrow(col1_x-2, 68.55, col1_x-2, 71.4)
arrow(col1_x-2, 71.4, col1_x, 71.4)

arrow(col1_x+1.5, 67.8, col1_x+1.5, 66.3, 'Yes')
box(col1_x, 65.1, 3, 1.2, 'Update DB', DB)
arrow(col1_x+1.5, 65.1, col1_x+1.5, 63.6)

box(col1_x, 62.4, 3, 1.2, 'Success', SUCCESS)
arrow(col1_x+1.5, 62.4, col1_x+1.5, 60.9)

box(col1_x, 59.7, 3, 1.2, 'Reload List', PROCESS)
arrow(col1_x+1.5, 59.7, col1_x+1.5, 76.5)

# Delete branch
arrow(col1_x, 77.25, col1_x-2.5, 77.25, 'Del')
diamond(col1_x-3.75, 76, 2.5, 1.5, 'Confirm?', DECISION)
arrow(col1_x-2.5, 76, col1_x-2.5, 74.5, 'Yes')
box(col1_x-3.75, 73.3, 2.5, 1.2, 'Delete DB', DB)
arrow(col1_x-2.5, 73.3, col1_x-2.5, 71.8)
box(col1_x-3.75, 70.6, 2.5, 1.2, 'Success', SUCCESS)
arrow(col1_x-2.5, 70.6, col1_x-2.5, 61)
arrow(col1_x-2.5, 61, col1_x, 61)

# No products
arrow(col1_x+2.75, 80.25, col1_x+5, 80.25, 'No')
box(col1_x+5, 79.5, 2, 1.5, 'No Products', ERROR)
arrow(col1_x+7, 80.25, col1_x+7, 55)
arrow(col1_x+7, 55, 10.5, 55, 'Back')

# ============ COLUMN 2: ADD PRODUCT ============
col2_x = 8
arrow(10.5, 87.5, col2_x+1.5, 87.5, 'Add\nProduct', True)

box(col2_x, 85, 3, 1.2, 'Add Product\nScreen', SCREEN)
arrow(col2_x+1.5, 85, col2_x+1.5, 83.5)

box(col2_x, 82.5, 3, 1, 'Display Form', SCREEN)
arrow(col2_x+1.5, 82.5, col2_x+1.5, 81.2)

box(col2_x, 80.2, 3, 1, 'Enter Details', PROCESS)
arrow(col2_x+1.5, 80.2, col2_x+1.5, 78.9)

diamond(col2_x+0.25, 77.4, 2.5, 1.5, 'Valid?', DECISION)
arrow(col2_x, 78.15, col2_x-1.5, 78.15, 'No')
box(col2_x-2.5, 77.65, 1, 1, 'Error', ERROR, 8)
arrow(col2_x-1.5, 78.15, col2_x-1.5, 80.7)
arrow(col2_x-1.5, 80.7, col2_x, 80.7)

arrow(col2_x+1.5, 77.4, col2_x+1.5, 75.9, 'Yes')
box(col2_x, 74.9, 3, 1, 'Create Object', PROCESS)
arrow(col2_x+1.5, 74.9, col2_x+1.5, 73.6)

box(col2_x, 72.6, 3, 1, 'Insert DB', DB)
arrow(col2_x+1.5, 72.6, col2_x+1.5, 71.3)

box(col2_x, 70.3, 3, 1, 'Success', SUCCESS)
arrow(col2_x+1.5, 70.3, col2_x+1.5, 55)
arrow(col2_x+1.5, 55, 10.5, 55, 'Back')

# ============ COLUMN 3: TRANSACTION ============
col3_x = 14
arrow(13.5, 87.5, col3_x+1.5, 87.5, 'New\nTransaction', True)

box(col3_x, 85, 3, 1.2, 'Transaction\nScreen', SCREEN)
arrow(col3_x+1.5, 85, col3_x+1.5, 83.5)

box(col3_x, 82.5, 3, 1, 'Load Products', PROCESS)
arrow(col3_x+1.5, 82.5, col3_x+1.5, 81.2)

box(col3_x, 80.2, 3, 1, 'Show Dropdown\n+ Qty Field', SCREEN)
arrow(col3_x+1.5, 80.2, col3_x+1.5, 78.9)

diamond(col3_x+0.25, 77.4, 2.5, 1.5, 'Product\nSelected?', DECISION)
arrow(col3_x+1.5, 77.4, col3_x+1.5, 75.9, 'Yes')

box(col3_x, 74.9, 3, 1, 'Show Stock\n& Price', SCREEN)
arrow(col3_x+1.5, 74.9, col3_x+1.5, 73.6)

box(col3_x, 72.6, 3, 1, 'Enter Quantity', PROCESS)
arrow(col3_x+1.5, 72.6, col3_x+1.5, 71.3)

box(col3_x, 70.3, 3, 1, 'Calculate Total', PROCESS)
arrow(col3_x+1.5, 70.3, col3_x+1.5, 68.9)

diamond(col3_x+0.25, 67.4, 2.5, 1.5, 'Qty\nValid?', DECISION)
arrow(col3_x+2.75, 68.15, col3_x+4.5, 68.15, 'No')
box(col3_x+4.5, 67.65, 1.5, 1, 'Error', ERROR, 8)
arrow(col3_x+4.5, 68.15, col3_x+4.5, 80.7)
arrow(col3_x+4.5, 80.7, col3_x+3, 80.7)

arrow(col3_x+1.5, 67.4, col3_x+1.5, 65.9, 'Yes')
diamond(col3_x+0.25, 64.4, 2.5, 1.5, 'Stock\nOK?', DECISION)
arrow(col3_x+2.75, 65.15, col3_x+4.5, 65.15, 'No')
arrow(col3_x+4.5, 65.15, col3_x+4.5, 80.7)

arrow(col3_x+1.5, 64.4, col3_x+1.5, 62.9, 'Yes')
box(col3_x, 61.9, 3, 1, 'Create Trans', PROCESS)
arrow(col3_x+1.5, 61.9, col3_x+1.5, 60.6)

box(col3_x, 59.6, 3, 1, 'Update Stock\n& Insert Trans', DB)
arrow(col3_x+1.5, 59.6, col3_x+1.5, 58.3)

box(col3_x, 57.3, 3, 1, 'Update Revenue\nSuccess', SUCCESS)
arrow(col3_x+1.5, 57.3, col3_x+1.5, 55)
arrow(col3_x+1.5, 55, 12, 55, 'Back')

# ============ COLUMN 4: HISTORY ============
col4_x = 20
arrow(13.5, 88, col4_x+1.5, 88, 'View\nHistory', True)

box(col4_x, 85, 3, 1.2, 'History\nScreen', SCREEN)
arrow(col4_x+1.5, 85, col4_x+1.5, 83.5)

box(col4_x, 82.5, 3, 1, 'Load Trans\nJOIN Products', PROCESS)
arrow(col4_x+1.5, 82.5, col4_x+1.5, 81)

diamond(col4_x+0.25, 79.5, 2.5, 1.5, 'Trans\nExist?', DECISION)
arrow(col4_x+1.5, 79.5, col4_x+1.5, 78, 'Yes')

box(col4_x, 76.5, 3, 1.5, 'Display List\nby Date DESC', SCREEN)
arrow(col4_x+1.5, 76.5, col4_x+1.5, 74.7)

box(col4_x, 73.5, 3, 1.2, 'Show Details:\nName, Qty, Amount', SCREEN)
arrow(col4_x+1.5, 73.5, col4_x+1.5, 55)
arrow(col4_x+1.5, 55, 13.5, 55, 'Back')

# No transactions
arrow(col4_x, 80.25, col4_x-1.5, 80.25, 'No')
box(col4_x-3, 79.5, 1.5, 1.5, 'No\nTrans', ERROR)
arrow(col4_x-2.25, 79.5, col4_x-2.25, 56)
arrow(col4_x-2.25, 56, 13.5, 56)

# Back to home line
arrow(12, 55, 12, 87)

# Database representation
box(10.5, 50, 3, 1.5, 'SQLite Database', DB, 10)
ax.text(12, 48.5, 'Products Table', ha='center', fontsize=8, style='italic')
ax.text(12, 48, 'Transactions Table', ha='center', fontsize=8, style='italic')

# Legend
legend_x = 0.5
legend_y = 45
ax.text(legend_x+2, legend_y+1, 'LEGEND', fontsize=11, weight='bold')

items = [
    ('Start/End', START),
    ('Main Screen', HOME),
    ('Screen', SCREEN),
    ('Process', PROCESS),
    ('Decision', DECISION),
    ('Success', SUCCESS),
    ('Error', ERROR),
    ('Database', DB)
]

for i, (label, color) in enumerate(items):
    y = legend_y - i*0.7
    box(legend_x, y-0.3, 1.5, 0.5, label, color, 8)

# Key Features
features_x = 5
ax.text(features_x+1.5, legend_y+1, 'KEY FEATURES', fontsize=11, weight='bold')
features = [
    '• Add, Edit, Delete Products',
    '• Search by Name/Category',
    '• Process Sales Transactions',
    '• Auto Stock Deduction',
    '• Transaction History',
    '• Input Validation',
    '• Stock Level Validation',
    '• Revenue Tracking'
]
for i, feat in enumerate(features):
    ax.text(features_x, legend_y - i*0.6, feat, fontsize=8, va='top')

# Validation Rules
rules_x = 11
ax.text(rules_x+2, legend_y+1, 'VALIDATION RULES', fontsize=11, weight='bold')
rules = [
    '✓ No negative quantities',
    '✓ No negative prices',
    '✓ Required fields check',
    '✓ Stock availability check',
    '✓ Product selection required',
    '✓ Quantity must be > 0',
    '✓ Sufficient stock required'
]
for i, rule in enumerate(rules):
    ax.text(rules_x, legend_y - i*0.6, rule, fontsize=8, va='top')

# Tech Stack
tech_x = 17.5
ax.text(tech_x+2, legend_y+1, 'TECH STACK', fontsize=11, weight='bold')
tech = [
    '• Flutter 3.9.2',
    '• SQLite (sqflite)',
    '• Material Design',
    '• ScreenUtil',
    '• StatefulWidget'
]
for i, t in enumerate(tech):
    ax.text(tech_x, legend_y - i*0.6, t, fontsize=8, va='top')

plt.tight_layout()
plt.savefig('C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\pharmacy_workflow_neat.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("Neat flowchart saved!")
