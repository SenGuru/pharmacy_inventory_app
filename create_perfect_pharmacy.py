import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Polygon

# Clean pharmacy flowchart
fig, ax = plt.subplots(figsize=(24, 36))
ax.set_xlim(0, 24)
ax.set_ylim(0, 108)
ax.axis('off')

COLORS = {
    'start': '#10B981',
    'home': '#3B82F6',
    'process': '#8B5CF6',
    'decision': '#F59E0B',
    'data': '#06B6D4',
    'success': '#84CC16',
    'screen': '#6366F1'
}

def box(x, y, w, h, text, color, fontsize=9):
    rect = FancyBboxPatch((x-w/2, y-h/2), w, h,
                          boxstyle="round,pad=0.08",
                          facecolor=color,
                          edgecolor='#1F2937',
                          linewidth=2)
    ax.add_patch(rect)
    ax.text(x, y, text, ha='center', va='center',
           fontsize=fontsize, weight='bold', color='white')

def diamond(x, y, size, text, color):
    points = [[x, y+size], [x+size, y], [x, y-size], [x-size, y]]
    poly = Polygon(points, facecolor=color, edgecolor='#1F2937', linewidth=2)
    ax.add_patch(poly)
    ax.text(x, y, text, ha='center', va='center', fontsize=8, weight='bold', color='white')

def arrow(x1, y1, x2, y2, label=''):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
               arrowprops=dict(arrowstyle='->', lw=1.5, color='#1F2937'))
    if label:
        mid_x, mid_y = (x1+x2)/2, (y1+y2)/2
        ax.text(mid_x+0.2, mid_y, label, fontsize=7, weight='bold', color='#1F2937',
               bbox=dict(boxstyle='round,pad=0.15', facecolor='white', edgecolor='#1F2937'))

# ============ START ============
y = 105
box(12, y, 3, 1.5, 'START', COLORS['start'])
arrow(12, y-0.75, 12, y-2)

y -= 3
box(12, y, 4, 1.5, 'Initialize App', COLORS['process'])
arrow(12, y-0.75, 12, y-2)

y -= 3
box(12, y, 4, 1.5, 'HOME SCREEN\n4 Options', COLORS['home'])

# Four columns
view_x = 3.5
add_x = 8.5
trans_x = 15.5
hist_x = 20.5

arrow(12, y-0.75, view_x, y-2.5, 'View')
arrow(12, y-0.75, add_x, y-2.5, 'Add')
arrow(12, y-0.75, trans_x, y-2.5, 'Trans')
arrow(12, y-0.75, hist_x, y-2.5, 'History')

# ============ VIEW PRODUCTS ============
y_v = y - 4

box(view_x, y_v, 3.5, 1.4, 'Products List', COLORS['screen'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.5, 1.4, 'Load from DB', COLORS['data'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
diamond(view_x, y_v, 1.1, 'Products\nExist?', COLORS['decision'])
arrow(view_x, y_v-1.1, view_x, y_v-2.4, 'YES')

y_v -= 3.5
box(view_x, y_v, 3.5, 1.4, 'Display List\n+ Search', COLORS['screen'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.5, 1.4, 'Edit Product', COLORS['screen'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.5, 1.4, 'Modify Details', COLORS['process'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
diamond(view_x, y_v, 1.1, 'Valid?', COLORS['decision'])
arrow(view_x, y_v-1.1, view_x, y_v-2.4, 'YES')

y_v -= 3.5
box(view_x, y_v, 3.5, 1.4, 'Update DB', COLORS['data'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.5, 1.4, 'Success', COLORS['success'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.5, 1.4, 'Reload List', COLORS['process'])

# ============ ADD PRODUCT ============
y_a = y - 4

box(add_x, y_a, 3.5, 1.4, 'Add Product', COLORS['screen'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.5, 1.4, 'Display Form', COLORS['screen'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.5, 1.6, 'Enter Details\nName, Qty,\nPrice, Cat', COLORS['process'])
arrow(add_x, y_a-0.8, add_x, y_a-2.1)

y_a -= 3
diamond(add_x, y_a, 1.1, 'Valid?', COLORS['decision'])
arrow(add_x, y_a-1.1, add_x, y_a-2.4, 'YES')

y_a -= 3.5
box(add_x, y_a, 3.5, 1.4, 'Create Object', COLORS['process'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.5, 1.4, 'Insert DB', COLORS['data'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.5, 1.4, 'Success', COLORS['success'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.5, 1.4, 'Return Home', COLORS['process'])

# ============ TRANSACTION ============
y_t = y - 4

box(trans_x, y_t, 3.5, 1.4, 'Transaction', COLORS['screen'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.5, 1.4, 'Load Products', COLORS['data'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.5, 1.4, 'Show Dropdown\n+ Qty Field', COLORS['screen'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
diamond(trans_x, y_t, 1.1, 'Product\nSelected?', COLORS['decision'])
arrow(trans_x, y_t-1.1, trans_x, y_t-2.4, 'YES')

y_t -= 3.5
box(trans_x, y_t, 3.5, 1.4, 'Show Stock\n& Price', COLORS['screen'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.5, 1.4, 'Enter Quantity', COLORS['process'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.5, 1.4, 'Calculate Total', COLORS['process'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
diamond(trans_x, y_t, 1.1, 'Qty\nValid?', COLORS['decision'])
arrow(trans_x, y_t-1.1, trans_x, y_t-2.4, 'YES')

y_t -= 3.5
diamond(trans_x, y_t, 1.1, 'Stock\nOK?', COLORS['decision'])
arrow(trans_x, y_t-1.1, trans_x, y_t-2.4, 'YES')

y_t -= 3.5
box(trans_x, y_t, 3.5, 1.4, 'Create Trans', COLORS['process'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.5, 1.4, 'Update Stock\n+ Insert', COLORS['data'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.5, 1.4, 'Success', COLORS['success'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.5, 1.4, 'Return Home', COLORS['process'])

# ============ HISTORY ============
y_h = y - 4

box(hist_x, y_h, 3.5, 1.4, 'History', COLORS['screen'])
arrow(hist_x, y_h-0.7, hist_x, y_h-1.9)

y_h -= 2.8
box(hist_x, y_h, 3.5, 1.4, 'Load Trans\nJOIN Products', COLORS['data'])
arrow(hist_x, y_h-0.7, hist_x, y_h-1.9)

y_h -= 2.8
diamond(hist_x, y_h, 1.1, 'Trans\nExist?', COLORS['decision'])
arrow(hist_x, y_h-1.1, hist_x, y_h-2.4, 'YES')

y_h -= 3.5
box(hist_x, y_h, 3.5, 1.4, 'Display List\nby Date', COLORS['screen'])
arrow(hist_x, y_h-0.7, hist_x, y_h-1.9)

y_h -= 2.8
box(hist_x, y_h, 3.5, 1.6, 'Show Details\nProduct, Qty,\nAmount', COLORS['screen'])
arrow(hist_x, y_h-0.8, hist_x, y_h-2.1)

y_h -= 3
box(hist_x, y_h, 3.5, 1.4, 'Return Home', COLORS['process'])

# ============ BOTTOM ============
bottom_y = 6

box(6, bottom_y, 4, 1.8, 'PRODUCTS\nTABLE', COLORS['data'])
box(12, bottom_y, 4, 1.8, 'TRANSACTIONS\nTABLE', COLORS['data'])
box(18, bottom_y, 4, 1.8, 'DATABASE\nHELPER', COLORS['process'])

plt.tight_layout()
plt.savefig('C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\pharmacy_perfect_v1.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("Pharmacy V1 - Fixed overlaps")
