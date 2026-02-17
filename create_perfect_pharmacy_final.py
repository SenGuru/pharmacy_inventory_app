import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Polygon

# FINAL pharmacy with all NO branches handled
fig, ax = plt.subplots(figsize=(22, 36))
ax.set_xlim(0, 22)
ax.set_ylim(0, 108)
ax.axis('off')

COLORS = {
    'start': '#10B981',
    'home': '#3B82F6',
    'process': '#8B5CF6',
    'decision': '#F59E0B',
    'data': '#06B6D4',
    'success': '#84CC16',
    'error': '#F87171',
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
box(11, y, 3, 1.5, 'START', COLORS['start'])
arrow(11, y-0.75, 11, y-2)

y -= 3
box(11, y, 4, 1.5, 'Initialize App', COLORS['process'])
arrow(11, y-0.75, 11, y-2)

y -= 3
box(11, y, 4, 1.5, 'HOME SCREEN\n4 Menu Options', COLORS['home'])

# Four columns
view_x = 3
add_x = 8
trans_x = 14
hist_x = 19

arrow(11, y-0.75, view_x, y-2.5, 'View')
arrow(11, y-0.75, add_x, y-2.5, 'Add')
arrow(11, y-0.75, trans_x, y-2.5, 'Trans')
arrow(11, y-0.75, hist_x, y-2.5, 'History')

# ============ VIEW PRODUCTS ============
y_v = y - 4

box(view_x, y_v, 3.2, 1.4, 'Products List', COLORS['screen'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.2, 1.4, 'Load DB', COLORS['data'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
diamond(view_x, y_v, 1, 'Exists?', COLORS['decision'])
arrow(view_x, y_v-1, view_x, y_v-2.3, 'YES')
# NO branch
arrow(view_x+1, y_v, view_x+2.3, y_v, 'NO')
box(view_x+2.3, y_v, 2, 1, 'No Products', COLORS['error'], 8)

y_v -= 3.3
box(view_x, y_v, 3.2, 1.4, 'Display List', COLORS['screen'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.2, 1.4, 'Edit Product', COLORS['screen'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.2, 1.4, 'Modify', COLORS['process'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
diamond(view_x, y_v, 1, 'Valid?', COLORS['decision'])
arrow(view_x, y_v-1, view_x, y_v-2.3, 'YES')
# NO branch
arrow(view_x+1, y_v, view_x+2.3, y_v, 'NO')
box(view_x+2.3, y_v, 2, 1, 'Error', COLORS['error'], 8)

y_v -= 3.3
box(view_x, y_v, 3.2, 1.4, 'Update DB', COLORS['data'])
arrow(view_x, y_v-0.7, view_x, y_v-1.9)

y_v -= 2.8
box(view_x, y_v, 3.2, 1.4, 'Success', COLORS['success'])

# ============ ADD PRODUCT ============
y_a = y - 4

box(add_x, y_a, 3.2, 1.4, 'Add Product', COLORS['screen'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.2, 1.4, 'Display Form', COLORS['screen'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.2, 1.5, 'Enter Details', COLORS['process'])
arrow(add_x, y_a-0.75, add_x, y_a-2)

y_a -= 2.9
diamond(add_x, y_a, 1, 'Valid?', COLORS['decision'])
arrow(add_x, y_a-1, add_x, y_a-2.3, 'YES')
# NO branch
arrow(add_x+1, y_a, add_x+2.3, y_a, 'NO')
box(add_x+2.3, y_a, 2, 1, 'Error', COLORS['error'], 8)

y_a -= 3.3
box(add_x, y_a, 3.2, 1.4, 'Create Object', COLORS['process'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.2, 1.4, 'Insert DB', COLORS['data'])
arrow(add_x, y_a-0.7, add_x, y_a-1.9)

y_a -= 2.8
box(add_x, y_a, 3.2, 1.4, 'Success', COLORS['success'])

# ============ TRANSACTION ============
y_t = y - 4

box(trans_x, y_t, 3.2, 1.4, 'Transaction', COLORS['screen'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.2, 1.4, 'Load Products', COLORS['data'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.2, 1.4, 'Dropdown + Qty', COLORS['screen'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
diamond(trans_x, y_t, 1, 'Selected?', COLORS['decision'])
arrow(trans_x, y_t-1, trans_x, y_t-2.3, 'YES')
# NO branch
arrow(trans_x+1, y_t, trans_x+2.3, y_t, 'NO')
box(trans_x+2.3, y_t, 2, 1, 'Error', COLORS['error'], 8)

y_t -= 3.3
box(trans_x, y_t, 3.2, 1.4, 'Show Stock', COLORS['screen'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.2, 1.4, 'Enter Qty', COLORS['process'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.2, 1.4, 'Calculate', COLORS['process'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
diamond(trans_x, y_t, 1, 'Valid?', COLORS['decision'])
arrow(trans_x, y_t-1, trans_x, y_t-2.3, 'YES')
# NO branch
arrow(trans_x+1, y_t, trans_x+2.3, y_t, 'NO')
box(trans_x+2.3, y_t, 2, 1, 'Error', COLORS['error'], 8)

y_t -= 3.3
diamond(trans_x, y_t, 1, 'Stock\nOK?', COLORS['decision'])
arrow(trans_x, y_t-1, trans_x, y_t-2.3, 'YES')
# NO branch
arrow(trans_x+1, y_t, trans_x+2.3, y_t, 'NO')
box(trans_x+2.3, y_t, 2, 1.2, 'Insufficient\nStock', COLORS['error'], 8)

y_t -= 3.3
box(trans_x, y_t, 3.2, 1.4, 'Create Trans', COLORS['process'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.2, 1.4, 'Update Stock', COLORS['data'])
arrow(trans_x, y_t-0.7, trans_x, y_t-1.9)

y_t -= 2.8
box(trans_x, y_t, 3.2, 1.4, 'Success', COLORS['success'])

# ============ HISTORY ============
y_h = y - 4

box(hist_x, y_h, 3.2, 1.4, 'History', COLORS['screen'])
arrow(hist_x, y_h-0.7, hist_x, y_h-1.9)

y_h -= 2.8
box(hist_x, y_h, 3.2, 1.4, 'Load Trans', COLORS['data'])
arrow(hist_x, y_h-0.7, hist_x, y_h-1.9)

y_h -= 2.8
diamond(hist_x, y_h, 1, 'Exists?', COLORS['decision'])
arrow(hist_x, y_h-1, hist_x, y_h-2.3, 'YES')
# NO branch
arrow(hist_x+1, y_h, hist_x+2.3, y_h, 'NO')
box(hist_x+2.3, y_h, 2, 1, 'No Trans', COLORS['error'], 8)

y_h -= 3.3
box(hist_x, y_h, 3.2, 1.4, 'Display List', COLORS['screen'])
arrow(hist_x, y_h-0.7, hist_x, y_h-1.9)

y_h -= 2.8
box(hist_x, y_h, 3.2, 1.5, 'Show Details', COLORS['screen'])

# ============ BOTTOM ============
bottom_y = 6

box(5.5, bottom_y, 3.5, 1.8, 'PRODUCTS\nTABLE', COLORS['data'])
box(11, bottom_y, 3.5, 1.8, 'TRANSACTIONS\nTABLE', COLORS['data'])
box(16.5, bottom_y, 3.5, 1.8, 'DATABASE\nHELPER', COLORS['process'])

plt.tight_layout()
plt.savefig('C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\pharmacy_perfect_final.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("FINAL PHARMACY - All YES/NO branches handled!")
