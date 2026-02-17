import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Arc
import matplotlib.lines as mlines

fig, ax = plt.subplots(figsize=(26, 34))
ax.set_xlim(0, 26)
ax.set_ylim(0, 34)
ax.axis('off')

# Color scheme
start_color = '#4CAF50'
process_color = '#2196F3'
decision_color = '#FF9800'
database_color = '#9C27B0'
screen_color = '#00BCD4'
end_color = '#F44336'
error_color = '#E91E63'

def draw_rounded_box(ax, x, y, width, height, text, color, fontsize=10, bold=False):
    box = FancyBboxPatch((x - width/2, y - height/2), width, height,
                         boxstyle="round,pad=0.1",
                         facecolor=color, edgecolor='black', linewidth=2.5)
    ax.add_patch(box)
    weight = 'bold' if bold else 'normal'
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
            weight=weight, wrap=True, color='white')

def draw_diamond(ax, x, y, width, height, text, color, fontsize=9):
    diamond = mpatches.FancyBboxPatch((x - width/2, y - height/2), width, height,
                                     boxstyle="round,pad=0.05",
                                     facecolor=color, edgecolor='black', linewidth=2.5,
                                     transform=ax.transData)
    ax.add_patch(diamond)
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
            weight='bold', color='white', wrap=True)

def draw_arrow(ax, x1, y1, x2, y2, label='', style='->', color='black', lw=2.5):
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                          arrowstyle=style, mutation_scale=22, linewidth=lw,
                          color=color)
    ax.add_patch(arrow)
    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x + 0.5, mid_y, label, fontsize=10,
                bbox=dict(boxstyle='round,pad=0.4', facecolor='yellow', alpha=0.9, edgecolor='black', linewidth=1.5),
                weight='bold')

def draw_database(ax, x, y, width, height, text, color):
    rect = FancyBboxPatch((x - width/2, y - height/2), width, height,
                         boxstyle="round,pad=0.1",
                         facecolor=color, edgecolor='black', linewidth=2.5)
    ax.add_patch(rect)
    ax.text(x, y, text, ha='center', va='center', fontsize=10,
            weight='bold', color='white', wrap=True)

# Title
ax.text(13, 33, 'Pharmacy Inventory Management System',
        ha='center', fontsize=22, weight='bold')
ax.text(13, 32.2, 'Complete Application Flowchart',
        ha='center', fontsize=16, weight='bold', color='#555')
ax.text(13, 31.5, 'Google Sheets Backend • PIN Authentication • Real-time Sync',
        ha='center', fontsize=12, style='italic', color='#777')

# START
draw_rounded_box(ax, 13, 30.2, 2.8, 0.8, 'START APP', start_color, 13, True)
draw_arrow(ax, 13, 29.8, 13, 29.2)

# Check PIN Setup
draw_diamond(ax, 13, 28.4, 3.2, 1, 'Is PIN\nAlready Setup?', decision_color, 11)
draw_arrow(ax, 14.6, 28.4, 19, 28.4, 'NO')
draw_arrow(ax, 13, 27.9, 13, 27.2, 'YES')

# ===== PIN Setup Branch (RIGHT SIDE) =====
draw_rounded_box(ax, 21, 28.4, 3, 0.9, 'PIN SETUP SCREEN', screen_color, 11, True)
draw_arrow(ax, 19, 28.4, 19.5, 28.4)
draw_rounded_box(ax, 21, 27, 3, 0.8, 'User Enters\n4-Digit PIN', process_color, 10)
draw_arrow(ax, 21, 27.95, 21, 27.4)
draw_rounded_box(ax, 21, 25.8, 3, 0.8, 'Re-enter PIN\nfor Confirmation', process_color, 10)
draw_arrow(ax, 21, 26.6, 21, 26.2)
draw_diamond(ax, 21, 24.5, 3, 0.9, 'PINs Match?', decision_color, 10)
draw_arrow(ax, 21, 25.4, 21, 24.95)

# NO path
draw_arrow(ax, 22.5, 24.5, 24, 24.5, 'NO')
draw_rounded_box(ax, 24, 23, 2, 0.7, 'Error: PINs\nDo Not Match', error_color, 9)
draw_arrow(ax, 24, 24.15, 24, 23.35)
draw_arrow(ax, 24, 22.65, 24, 22)
draw_arrow(ax, 24, 22, 21, 22)
draw_arrow(ax, 21, 22, 21, 26.2)

# YES path
draw_rounded_box(ax, 21, 22.8, 3, 0.8, 'Save PIN to\nSharedPreferences', database_color, 10, True)
draw_arrow(ax, 21, 24.05, 21, 23.2, 'YES')
draw_arrow(ax, 21, 22.4, 21, 21.5)
draw_arrow(ax, 21, 21.5, 13, 21.5)
draw_arrow(ax, 13, 21.5, 13, 21)

# ===== PIN Lock Branch (MAIN PATH) =====
draw_rounded_box(ax, 13, 26.5, 3, 0.9, 'PIN LOCK SCREEN', screen_color, 11, True)
draw_rounded_box(ax, 13, 25.2, 3, 0.8, 'User Enters\n4-Digit PIN', process_color, 10)
draw_arrow(ax, 13, 26.05, 13, 25.6)
draw_rounded_box(ax, 13, 23.9, 3, 0.8, 'Validate Against\nStored PIN', process_color, 10)
draw_arrow(ax, 13, 24.8, 13, 24.3)
draw_diamond(ax, 13, 22.7, 3, 0.9, 'PIN Correct?', decision_color, 10)
draw_arrow(ax, 13, 23.5, 13, 23.15)

# NO path
draw_arrow(ax, 11.5, 22.7, 9, 22.7, 'NO')
draw_rounded_box(ax, 9, 21.3, 2, 0.7, 'Error: Incorrect\nPIN', error_color, 9)
draw_arrow(ax, 9, 22.35, 9, 21.65)
draw_arrow(ax, 9, 20.95, 9, 20.2)
draw_arrow(ax, 9, 20.2, 13, 20.2)
draw_arrow(ax, 13, 20.2, 13, 24.3)

# HOME SCREEN
draw_rounded_box(ax, 13, 20.6, 3.5, 1, 'HOME SCREEN', start_color, 13, True)
draw_arrow(ax, 13, 22.25, 13, 21.1, 'YES')

ax.text(13, 19.8, '┌─── Four Main Navigation Options ───┐', ha='center', fontsize=11, family='monospace', color='#444')

# Branch positions - even more spread out
branch1_x = 5.5    # View Products (moved right to fit DELETE branch)
branch2_x = 11     # Add Product
branch3_x = 16.5   # New Transaction
branch4_x = 22     # Transaction History

# Colored arrows from home
draw_arrow(ax, 13, 20.1, branch1_x, 18.8, color='#00BCD4', lw=3)
draw_arrow(ax, 13, 20.1, branch2_x, 18.8, color='#FF9800', lw=3)
draw_arrow(ax, 13, 20.1, branch3_x, 18.8, color='#9C27B0', lw=3)
draw_arrow(ax, 13, 20.1, branch4_x, 18.8, color='#4CAF50', lw=3)

# ===== Branch 1: VIEW PRODUCTS =====
draw_rounded_box(ax, branch1_x, 18.3, 2.8, 0.8, 'View Products\nScreen', screen_color, 11, True)
draw_rounded_box(ax, branch1_x, 17, 2.8, 0.7, 'Fetch Products\nfrom Sheets API', process_color, 10)
draw_arrow(ax, branch1_x, 17.9, branch1_x, 17.35)
draw_database(ax, branch1_x, 16, 2.5, 0.7, 'Products Sheet\n(Google Sheets)', database_color)
draw_arrow(ax, branch1_x, 16.65, branch1_x, 16.35)
draw_rounded_box(ax, branch1_x, 15, 2.8, 0.7, 'Display Product List\n+ Search Bar', screen_color, 10)
draw_arrow(ax, branch1_x, 15.65, branch1_x, 15.35)

draw_diamond(ax, branch1_x, 14, 2.8, 0.8, 'User\nAction?', decision_color, 10)
draw_arrow(ax, branch1_x, 14.6, branch1_x, 14.4)

# EDIT branch (properly spaced)
draw_arrow(ax, branch1_x, 13.6, branch1_x, 13, 'EDIT')
draw_rounded_box(ax, branch1_x, 12.3, 2.5, 0.7, 'Edit Product Screen', screen_color, 9)
draw_arrow(ax, branch1_x, 12.65, branch1_x, 12.65)
draw_rounded_box(ax, branch1_x, 11.4, 2.5, 0.7, 'Modify Details', process_color, 9)
draw_arrow(ax, branch1_x, 11.95, branch1_x, 11.75)
draw_rounded_box(ax, branch1_x, 10.5, 2.5, 0.7, 'Update Sheet Row', database_color, 9)
draw_arrow(ax, branch1_x, 11.05, branch1_x, 10.85)
draw_arrow(ax, branch1_x, 10.15, branch1_x, 9.5)

# DELETE branch (left side)
draw_arrow(ax, branch1_x - 1.4, 14, branch1_x - 2.5, 14, 'DELETE')
draw_rounded_box(ax, branch1_x - 3.5, 14, 2.2, 0.7, 'Confirm Delete?', decision_color, 9)
draw_arrow(ax, branch1_x - 2.5, 14, branch1_x - 2.4, 14)
draw_rounded_box(ax, branch1_x - 3.5, 12.8, 2.2, 0.7, 'Delete Sheet Row', database_color, 9)
draw_arrow(ax, branch1_x - 3.5, 13.65, branch1_x - 3.5, 13.15)
draw_rounded_box(ax, branch1_x - 3.5, 11.8, 2.2, 0.7, 'Success Message', start_color, 9)
draw_arrow(ax, branch1_x - 3.5, 12.45, branch1_x - 3.5, 12.15)
draw_arrow(ax, branch1_x - 3.5, 11.45, branch1_x - 3.5, 9.5)
draw_arrow(ax, branch1_x - 3.5, 9.5, branch1_x, 9.5)

# BACK branch
draw_arrow(ax, branch1_x + 1.4, 14, branch1_x + 2.5, 14, 'BACK')
draw_arrow(ax, branch1_x + 2.5, 14, branch1_x + 2.5, 9.5)
draw_arrow(ax, branch1_x + 2.5, 9.5, branch1_x, 9.5)

# Convergence
draw_arrow(ax, branch1_x, 9.5, branch1_x, 8.5)

# ===== Branch 2: ADD PRODUCT =====
draw_rounded_box(ax, branch2_x, 18.3, 2.8, 0.8, 'Add Product\nScreen', screen_color, 11, True)
draw_rounded_box(ax, branch2_x, 17, 2.8, 0.7, 'Enter: Name, Qty,\nPrice, Category', process_color, 10)
draw_arrow(ax, branch2_x, 17.9, branch2_x, 17.35)

draw_diamond(ax, branch2_x, 15.9, 2.8, 0.8, 'Valid Inputs?\n(Not Empty)', decision_color, 9)
draw_arrow(ax, branch2_x, 16.7, branch2_x, 16.3)

# Invalid
draw_arrow(ax, branch2_x + 1.4, 15.9, branch2_x + 3, 15.9, 'INVALID')
draw_rounded_box(ax, branch2_x + 3, 14.8, 1.8, 0.6, 'Show Input\nError', error_color, 9)
draw_arrow(ax, branch2_x + 3, 15.6, branch2_x + 3, 15.1)
draw_arrow(ax, branch2_x + 3, 14.5, branch2_x + 3, 13.8)
draw_arrow(ax, branch2_x + 3, 13.8, branch2_x, 13.8)
draw_arrow(ax, branch2_x, 13.8, branch2_x, 16.3)

# Valid
draw_rounded_box(ax, branch2_x, 14.8, 2.8, 0.7, 'Append Row to\nProducts Sheet', database_color, 10)
draw_arrow(ax, branch2_x, 15.5, branch2_x, 15.15, 'VALID')
draw_database(ax, branch2_x, 13.7, 2.5, 0.7, 'Products Sheet\n(Google Sheets)', database_color)
draw_arrow(ax, branch2_x, 14.45, branch2_x, 14.05)
draw_rounded_box(ax, branch2_x, 12.7, 2.8, 0.7, 'Success!\nProduct Added', start_color, 10)
draw_arrow(ax, branch2_x, 13.35, branch2_x, 13.05)
draw_arrow(ax, branch2_x, 12.35, branch2_x, 8.5)

# ===== Branch 3: NEW TRANSACTION =====
draw_rounded_box(ax, branch3_x, 18.3, 2.8, 0.8, 'New Transaction\nScreen', screen_color, 11, True)
draw_rounded_box(ax, branch3_x, 17, 2.8, 0.7, 'Select Product\nfrom Dropdown', process_color, 10)
draw_arrow(ax, branch3_x, 17.9, branch3_x, 17.35)
draw_rounded_box(ax, branch3_x, 15.9, 2.8, 0.7, 'Enter Quantity\nto Sell', process_color, 10)
draw_arrow(ax, branch3_x, 16.65, branch3_x, 16.25)

draw_diamond(ax, branch3_x, 14.8, 2.8, 0.8, 'Stock\nAvailable?', decision_color, 10)
draw_arrow(ax, branch3_x, 15.55, branch3_x, 15.2)

# NO path
draw_arrow(ax, branch3_x + 1.4, 14.8, branch3_x + 3, 14.8, 'NO')
draw_rounded_box(ax, branch3_x + 3, 13.7, 2, 0.7, 'Error: Not\nEnough Stock', error_color, 9)
draw_arrow(ax, branch3_x + 3, 14.45, branch3_x + 3, 14.05)
draw_arrow(ax, branch3_x + 3, 13.35, branch3_x + 3, 12.7)
draw_arrow(ax, branch3_x + 3, 12.7, branch3_x, 12.7)
draw_arrow(ax, branch3_x, 12.7, branch3_x, 15.2)

# YES path
draw_rounded_box(ax, branch3_x, 13.7, 2.8, 0.7, 'Calculate:\nTotal = Qty × Price', process_color, 10)
draw_arrow(ax, branch3_x, 14.4, branch3_x, 14.05, 'YES')
draw_rounded_box(ax, branch3_x, 12.6, 2.8, 0.7, 'Update Product:\nQty = Qty - Sold', database_color, 10)
draw_arrow(ax, branch3_x, 13.35, branch3_x, 12.95)
draw_rounded_box(ax, branch3_x, 11.5, 2.8, 0.7, 'Add Transaction\nto Trans Sheet', database_color, 10)
draw_arrow(ax, branch3_x, 12.25, branch3_x, 11.85)
draw_database(ax, branch3_x, 10.4, 2.5, 0.7, 'Both Sheets\nUpdated', database_color)
draw_arrow(ax, branch3_x, 11.15, branch3_x, 10.75)
draw_rounded_box(ax, branch3_x, 9.4, 2.8, 0.7, 'Sale Complete!', start_color, 10)
draw_arrow(ax, branch3_x, 10.05, branch3_x, 9.75)
draw_arrow(ax, branch3_x, 9.05, branch3_x, 8.5)

# ===== Branch 4: TRANSACTION HISTORY =====
draw_rounded_box(ax, branch4_x, 18.3, 2.8, 0.8, 'Transaction\nHistory Screen', screen_color, 11, True)
draw_rounded_box(ax, branch4_x, 17, 2.8, 0.7, 'Fetch Transactions\nfrom Sheets API', process_color, 10)
draw_arrow(ax, branch4_x, 17.9, branch4_x, 17.35)
draw_database(ax, branch4_x, 16, 2.5, 0.7, 'Transactions Sheet\n(Google Sheets)', database_color)
draw_arrow(ax, branch4_x, 16.65, branch4_x, 16.35)
draw_rounded_box(ax, branch4_x, 15, 2.8, 0.7, 'Sort by Date\n(Newest First)', process_color, 10)
draw_arrow(ax, branch4_x, 15.65, branch4_x, 15.35)
draw_rounded_box(ax, branch4_x, 14, 2.8, 0.7, 'Display List:\nProduct, Qty, $, Date', screen_color, 10)
draw_arrow(ax, branch4_x, 14.65, branch4_x, 14.35)
draw_rounded_box(ax, branch4_x, 13, 2.8, 0.7, 'Read-Only View\n(No Editing)', process_color, 10)
draw_arrow(ax, branch4_x, 13.65, branch4_x, 13.35)
draw_arrow(ax, branch4_x, 12.65, branch4_x, 8.5)

# ===== All branches converge =====
ax.text(13, 8, '└─── All Screens Return Here ───┘', ha='center', fontsize=11, family='monospace', color='#444')
draw_arrow(ax, branch1_x, 8.5, 13, 7.5)
draw_arrow(ax, branch2_x, 8.5, 13, 7.5)
draw_arrow(ax, branch3_x, 8.5, 13, 7.5)
draw_arrow(ax, branch4_x, 8.5, 13, 7.5)

# Continue decision
draw_diamond(ax, 13, 6.5, 3.2, 0.9, 'Continue\nUsing App?', decision_color, 11)
draw_arrow(ax, 13, 7.5, 13, 6.95)

# Simple loop back to home
draw_arrow(ax, 13, 6.05, 13, 5.5, 'YES')
ax.annotate('', xy=(10.75, 20.6), xytext=(10.75, 5.5),
            arrowprops=dict(arrowstyle='->', lw=2.5, color='black'))
ax.text(10.2, 13, '↑\nLoop\nBack', ha='center', fontsize=9, rotation=90, color='#333', weight='bold')

# Exit
draw_arrow(ax, 14.6, 6.5, 16.5, 6.5, 'NO')
draw_rounded_box(ax, 18, 6.5, 2.5, 0.8, 'EXIT APP', end_color, 12, True)
draw_arrow(ax, 16.5, 6.5, 16.75, 6.5)

# ===== Legend Box =====
legend_x = 4
legend_y = 4
box = FancyBboxPatch((legend_x - 2.5, legend_y - 2.7), 4.5, 4.5,
                     boxstyle="round,pad=0.2", facecolor='#f5f5f5',
                     edgecolor='black', linewidth=2)
ax.add_patch(box)
ax.text(legend_x, legend_y + 1.5, 'LEGEND', fontsize=13, weight='bold', ha='center')
draw_rounded_box(ax, legend_x, legend_y + 0.7, 1.8, 0.5, 'Start/Success', start_color, 9)
draw_rounded_box(ax, legend_x, legend_y + 0, 1.8, 0.5, 'Process', process_color, 9)
draw_diamond(ax, legend_x, legend_y - 0.7, 1.8, 0.5, 'Decision', decision_color, 9)
draw_database(ax, legend_x, legend_y - 1.4, 1.8, 0.5, 'Database', database_color)
draw_rounded_box(ax, legend_x, legend_y - 2.1, 1.8, 0.5, 'Screen/Error', screen_color, 9)

# ===== Stats Box =====
stats_x = 22
stats_y = 4
box2 = FancyBboxPatch((stats_x - 2.5, stats_y - 2.7), 4.5, 4.5,
                      boxstyle="round,pad=0.2", facecolor='#e8f5e9',
                      edgecolor='black', linewidth=2)
ax.add_patch(box2)
ax.text(stats_x, stats_y + 1.5, 'DATABASE INFO', fontsize=13, weight='bold', ha='center')
ax.text(stats_x, stats_y + 0.8, '☁ Google Sheets Backend', fontsize=10, ha='center')
ax.text(stats_x, stats_y + 0.3, '📦 851 Products', fontsize=10, ha='center')
ax.text(stats_x, stats_y - 0.2, '💳 2000+ Transactions', fontsize=10, ha='center')
ax.text(stats_x, stats_y - 0.7, '🔄 Real-time Cloud Sync', fontsize=10, ha='center')
ax.text(stats_x, stats_y - 1.2, '🔐 Service Account Auth', fontsize=10, ha='center')
ax.text(stats_x, stats_y - 1.7, '✓ No Import/Export Needed', fontsize=10, ha='center')

# ===== Key Features Box =====
features_x = 13
features_y = 3.5
box3 = FancyBboxPatch((features_x - 4, features_y - 1.5), 8, 2.8,
                      boxstyle="round,pad=0.2", facecolor='#fff3e0',
                      edgecolor='black', linewidth=2)
ax.add_patch(box3)
ax.text(features_x, features_y + 0.9, 'KEY FEATURES', fontsize=13, weight='bold', ha='center')
ax.text(features_x - 2.5, features_y + 0.3, '✓ 4-Digit PIN Security', fontsize=10)
ax.text(features_x - 2.5, features_y - 0.2, '✓ Product CRUD Operations', fontsize=10)
ax.text(features_x - 2.5, features_y - 0.7, '✓ Stock Management', fontsize=10)
ax.text(features_x + 2.5, features_y + 0.3, '✓ Transaction Recording', fontsize=10)
ax.text(features_x + 2.5, features_y - 0.2, '✓ Transaction History', fontsize=10)
ax.text(features_x + 2.5, features_y - 0.7, '✓ Cloud-based Storage', fontsize=10)

# ===== Footer =====
ax.text(13, 0.6, 'Pharmacy Inventory Management System | IB Computer Science Internal Assessment',
        ha='center', fontsize=11, style='italic', weight='bold')
ax.text(13, 0.2, 'Final Version 3 - Optimized Layout & Complete Flow Documentation',
        ha='center', fontsize=10, style='italic', color='#666')

plt.tight_layout()
plt.savefig('pharmacy_flowchart_v3_FINAL.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("Flowchart v3 (FINAL) generated successfully!")
plt.close()
