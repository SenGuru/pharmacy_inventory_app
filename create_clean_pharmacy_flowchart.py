import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Polygon

# Create large figure with proper spacing
fig, ax = plt.subplots(figsize=(28, 40))
ax.set_xlim(0, 28)
ax.set_ylim(0, 120)
ax.axis('off')

# Clean color palette
COLORS = {
    'start': '#10B981',      # Green
    'home': '#3B82F6',       # Blue
    'process': '#8B5CF6',    # Purple
    'decision': '#F59E0B',   # Orange
    'data': '#06B6D4',       # Cyan
    'success': '#84CC16',    # Lime
    'error': '#F87171',      # Light red
    'screen': '#6366F1'      # Indigo
}

def box(x, y, w, h, text, color, fontsize=10):
    """Simple clean box"""
    rect = FancyBboxPatch((x-w/2, y-h/2), w, h,
                          boxstyle="round,pad=0.1",
                          facecolor=color,
                          edgecolor='#1F2937',
                          linewidth=2.5)
    ax.add_patch(rect)
    ax.text(x, y, text,
           ha='center', va='center',
           fontsize=fontsize, weight='bold',
           color='white')

def diamond(x, y, size, text, color):
    """Diamond for decisions"""
    points = [[x, y+size], [x+size, y], [x, y-size], [x-size, y]]
    poly = Polygon(points,
                  facecolor=color,
                  edgecolor='#1F2937',
                  linewidth=2.5)
    ax.add_patch(poly)
    ax.text(x, y, text,
           ha='center', va='center',
           fontsize=9, weight='bold',
           color='white')

def arrow(x1, y1, x2, y2, label=''):
    """Simple straight arrow"""
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
               arrowprops=dict(arrowstyle='->', lw=2,
                             color='#1F2937'))
    if label:
        mid_x, mid_y = (x1+x2)/2, (y1+y2)/2
        ax.text(mid_x+0.5, mid_y, label,
               fontsize=9, weight='bold',
               color='#1F2937',
               bbox=dict(boxstyle='round,pad=0.3',
                        facecolor='white',
                        edgecolor='#1F2937'))

# ==================== START ====================
y = 116
box(14, y, 4, 2, 'START\nApp Launch', COLORS['start'])
arrow(14, y-1, 14, y-3)

y -= 4
box(14, y, 5, 2, 'Initialize\nScreenUtil & App', COLORS['process'])
arrow(14, y-1, 14, y-3)

y -= 4
box(14, y, 5, 2, 'HOME SCREEN\n4 Menu Options', COLORS['home'])

# Four branches
view_x = 4
add_x = 10
trans_x = 18
hist_x = 24

arrow(14, y-1, view_x, y-3, 'View')
arrow(14, y-1, add_x, y-3, 'Add')
arrow(14, y-1, trans_x, y-3, 'Trans')
arrow(14, y-1, hist_x, y-3, 'History')

# ==================== VIEW PRODUCTS COLUMN ====================
y_view = y - 5

ax.text(view_x, y_view+1.5, 'VIEW PRODUCTS', fontsize=11, weight='bold',
       ha='center', color=COLORS['screen'],
       bbox=dict(boxstyle='round,pad=0.4', facecolor='#E0E7FF',
                edgecolor=COLORS['screen'], linewidth=2))

box(view_x, y_view, 4, 2, 'Products List\nScreen', COLORS['screen'])
arrow(view_x, y_view-1, view_x, y_view-3)

y_view -= 4
box(view_x, y_view, 4, 2, 'Load Products\nfrom SQLite', COLORS['data'])
arrow(view_x, y_view-1, view_x, y_view-3)

y_view -= 4
diamond(view_x, y_view, 1.5, 'Products\nExist?', COLORS['decision'])
arrow(view_x, y_view-1.5, view_x, y_view-3.5, 'YES')

y_view -= 5
box(view_x, y_view, 4, 2, 'Display List\n+ Search', COLORS['screen'])
arrow(view_x, y_view-1, view_x, y_view-3, 'Edit')

# Edit flow
y_view -= 4
box(view_x, y_view, 4, 2, 'Edit Product\nScreen', COLORS['screen'])
arrow(view_x, y_view-1, view_x, y_view-3)

y_view -= 4
box(view_x, y_view, 4, 2, 'Modify\nDetails', COLORS['process'])
arrow(view_x, y_view-1, view_x, y_view-3)

y_view -= 4
diamond(view_x, y_view, 1.5, 'Valid?', COLORS['decision'])
arrow(view_x, y_view-1.5, view_x, y_view-3.5, 'YES')

# Error branch
arrow(view_x+1.5, y_view, view_x+3.5, y_view, 'NO')
box(view_x+3.5, y_view, 2.5, 1.5, 'Show\nError', COLORS['error'], 9)

y_view -= 5
box(view_x, y_view, 4, 2, 'Update\nDatabase', COLORS['data'])
arrow(view_x, y_view-1, view_x, y_view-3)

y_view -= 4
box(view_x, y_view, 4, 2, 'Success\nMessage', COLORS['success'])
arrow(view_x, y_view-1, view_x, y_view-3)

y_view -= 4
box(view_x, y_view, 4, 2, 'Reload\nProduct List', COLORS['process'])

# Delete flow (side branch)
y_del = y - 22
arrow(view_x-2, y_del+8, view_x-2, y_del+6, 'Delete')

diamond(view_x-2, y_del+4, 1.5, 'Confirm?', COLORS['decision'])
arrow(view_x-2, y_del+2.5, view_x-2, y_del+0.5, 'YES')

box(view_x-2, y_del-1, 3, 2, 'Delete from\nDatabase', COLORS['data'], 9)
arrow(view_x-2, y_del-2, view_x-2, y_del-4)

box(view_x-2, y_del-6, 3, 2, 'Success', COLORS['success'], 9)

# ==================== ADD PRODUCT COLUMN ====================
y_add = y - 5

ax.text(add_x, y_add+1.5, 'ADD PRODUCT', fontsize=11, weight='bold',
       ha='center', color=COLORS['screen'],
       bbox=dict(boxstyle='round,pad=0.4', facecolor='#E0E7FF',
                edgecolor=COLORS['screen'], linewidth=2))

box(add_x, y_add, 4, 2, 'Add Product\nScreen', COLORS['screen'])
arrow(add_x, y_add-1, add_x, y_add-3)

y_add -= 4
box(add_x, y_add, 4, 2, 'Display\nInput Form', COLORS['screen'])
arrow(add_x, y_add-1, add_x, y_add-3)

y_add -= 4
box(add_x, y_add, 4, 2, 'Enter Details:\nName, Qty,\nPrice, Category', COLORS['process'])
arrow(add_x, y_add-1, add_x, y_add-3)

y_add -= 4
diamond(add_x, y_add, 1.5, 'Valid\nInput?', COLORS['decision'])
arrow(add_x, y_add-1.5, add_x, y_add-3.5, 'YES')

# Error branch
arrow(add_x+1.5, y_add, add_x+3.5, y_add, 'NO')
box(add_x+3.5, y_add, 2.5, 1.5, 'Show\nError', COLORS['error'], 9)

y_add -= 5
box(add_x, y_add, 4, 2, 'Create Product\nObject', COLORS['process'])
arrow(add_x, y_add-1, add_x, y_add-3)

y_add -= 4
box(add_x, y_add, 4, 2, 'Insert into\nDatabase', COLORS['data'])
arrow(add_x, y_add-1, add_x, y_add-3)

y_add -= 4
box(add_x, y_add, 4, 2, 'Success\nMessage', COLORS['success'])
arrow(add_x, y_add-1, add_x, y_add-3)

y_add -= 4
box(add_x, y_add, 4, 2, 'Return to\nHome', COLORS['process'])

# ==================== TRANSACTION COLUMN ====================
y_trans = y - 5

ax.text(trans_x, y_trans+1.5, 'NEW TRANSACTION', fontsize=11, weight='bold',
       ha='center', color=COLORS['screen'],
       bbox=dict(boxstyle='round,pad=0.4', facecolor='#E0E7FF',
                edgecolor=COLORS['screen'], linewidth=2))

box(trans_x, y_trans, 4, 2, 'Transaction\nScreen', COLORS['screen'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
box(trans_x, y_trans, 4, 2, 'Load Products\nfrom Database', COLORS['data'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
box(trans_x, y_trans, 4, 2, 'Show Dropdown\n+ Qty Field', COLORS['screen'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
diamond(trans_x, y_trans, 1.5, 'Product\nSelected?', COLORS['decision'])
arrow(trans_x, y_trans-1.5, trans_x, y_trans-3.5, 'YES')

y_trans -= 5
box(trans_x, y_trans, 4, 2, 'Show Stock\n& Price', COLORS['screen'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
box(trans_x, y_trans, 4, 2, 'Enter\nQuantity', COLORS['process'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
box(trans_x, y_trans, 4, 2, 'Calculate\nTotal Amount', COLORS['process'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
diamond(trans_x, y_trans, 1.5, 'Qty\nValid?', COLORS['decision'])
arrow(trans_x, y_trans-1.5, trans_x, y_trans-3.5, 'YES')

# Error branch
arrow(trans_x+1.5, y_trans, trans_x+3.5, y_trans, 'NO')
box(trans_x+3.5, y_trans, 2.5, 1.5, 'Show\nError', COLORS['error'], 9)

y_trans -= 5
diamond(trans_x, y_trans, 1.5, 'Stock\nOK?', COLORS['decision'])
arrow(trans_x, y_trans-1.5, trans_x, y_trans-3.5, 'YES')

# Insufficient stock
arrow(trans_x+1.5, y_trans, trans_x+3.5, y_trans, 'NO')
box(trans_x+3.5, y_trans, 2.5, 1.5, 'Insufficient\nStock', COLORS['error'], 9)

y_trans -= 5
box(trans_x, y_trans, 4, 2, 'Create\nTransaction', COLORS['process'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
box(trans_x, y_trans, 4, 2, 'Update Stock\n+ Insert Trans', COLORS['data'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
box(trans_x, y_trans, 4, 2, 'Success\nMessage', COLORS['success'])
arrow(trans_x, y_trans-1, trans_x, y_trans-3)

y_trans -= 4
box(trans_x, y_trans, 4, 2, 'Return to\nHome', COLORS['process'])

# ==================== TRANSACTION HISTORY COLUMN ====================
y_hist = y - 5

ax.text(hist_x, y_hist+1.5, 'TRANSACTION HISTORY', fontsize=11, weight='bold',
       ha='center', color=COLORS['screen'],
       bbox=dict(boxstyle='round,pad=0.4', facecolor='#E0E7FF',
                edgecolor=COLORS['screen'], linewidth=2))

box(hist_x, y_hist, 4, 2, 'History\nScreen', COLORS['screen'])
arrow(hist_x, y_hist-1, hist_x, y_hist-3)

y_hist -= 4
box(hist_x, y_hist, 4, 2, 'Load Trans\nJOIN Products', COLORS['data'])
arrow(hist_x, y_hist-1, hist_x, y_hist-3)

y_hist -= 4
diamond(hist_x, y_hist, 1.5, 'Trans\nExist?', COLORS['decision'])
arrow(hist_x, y_hist-1.5, hist_x, y_hist-3.5, 'YES')

# No transactions
arrow(hist_x+1.5, y_hist, hist_x+3.5, y_hist, 'NO')
box(hist_x+3.5, y_hist, 2.5, 1.5, 'No Trans\nYet', COLORS['error'], 9)

y_hist -= 5
box(hist_x, y_hist, 4, 2, 'Display List\nby Date DESC', COLORS['screen'])
arrow(hist_x, y_hist-1, hist_x, y_hist-3)

y_hist -= 4
box(hist_x, y_hist, 4, 2, 'Show Details:\nProduct, Qty,\nAmount, Date', COLORS['screen'])
arrow(hist_x, y_hist-1, hist_x, y_hist-3)

y_hist -= 4
box(hist_x, y_hist, 4, 2, 'Return to\nHome', COLORS['process'])

# ==================== DATABASE SECTION ====================
db_y = 10

ax.text(14, db_y+5, 'DATA LAYER', fontsize=12, weight='bold',
       ha='center', color='#1F2937',
       bbox=dict(boxstyle='round,pad=0.4', facecolor='#F3F4F6',
                edgecolor='#1F2937', linewidth=2))

box(8, db_y, 5, 2.5, 'PRODUCTS\nTABLE\nSQLite', COLORS['data'])
box(14, db_y, 5, 2.5, 'TRANSACTIONS\nTABLE\nSQLite', COLORS['data'])
box(20, db_y, 5, 2.5, 'DATABASE\nHELPER\nSingleton', COLORS['process'])

plt.tight_layout()
plt.savefig('C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\pharmacy_clean_flowchart.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("Clean pharmacy flowchart created!")
print("No overlaps, minimal text, clean design!")
