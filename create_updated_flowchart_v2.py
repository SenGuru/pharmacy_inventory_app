import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

fig, ax = plt.subplots(figsize=(24, 32))
ax.set_xlim(0, 24)
ax.set_ylim(0, 32)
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
                         facecolor=color, edgecolor='black', linewidth=2)
    ax.add_patch(box)
    weight = 'bold' if bold else 'normal'
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
            weight=weight, wrap=True, color='white')

def draw_diamond(ax, x, y, width, height, text, color, fontsize=9):
    diamond = mpatches.FancyBboxPatch((x - width/2, y - height/2), width, height,
                                     boxstyle="round,pad=0.05",
                                     facecolor=color, edgecolor='black', linewidth=2,
                                     transform=ax.transData)
    ax.add_patch(diamond)
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
            weight='bold', color='white', wrap=True)

def draw_arrow(ax, x1, y1, x2, y2, label='', style='->', color='black', lw=2):
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                          arrowstyle=style, mutation_scale=20, linewidth=lw,
                          color=color)
    ax.add_patch(arrow)
    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x + 0.4, mid_y, label, fontsize=9,
                bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.8),
                weight='bold')

def draw_database(ax, x, y, width, height, text, color):
    rect = FancyBboxPatch((x - width/2, y - height/2), width, height,
                         boxstyle="round,pad=0.1",
                         facecolor=color, edgecolor='black', linewidth=2)
    ax.add_patch(rect)
    ax.text(x, y, text, ha='center', va='center', fontsize=9,
            weight='bold', color='white', wrap=True)

# Title
ax.text(12, 31, 'Pharmacy Inventory Management App - Complete Flowchart',
        ha='center', fontsize=20, weight='bold')
ax.text(12, 30.2, 'Google Sheets Backend with PIN Authentication',
        ha='center', fontsize=13, style='italic', color='#666')

# START
draw_rounded_box(ax, 12, 29, 2.5, 0.7, 'START APP', start_color, 12, True)
draw_arrow(ax, 12, 28.65, 12, 28.1)

# Check PIN Setup
draw_diamond(ax, 12, 27.5, 3, 0.9, 'PIN Already\nSetup?', decision_color, 10)
draw_arrow(ax, 13.5, 27.5, 17.5, 27.5, 'NO')
draw_arrow(ax, 12, 27.05, 12, 26.4, 'YES')

# PIN Setup Branch (RIGHT SIDE - Well Separated)
draw_rounded_box(ax, 19, 27.5, 2.8, 0.8, 'PIN Setup Screen', screen_color, 10, True)
draw_arrow(ax, 17.5, 27.5, 17.2, 27.5)
draw_rounded_box(ax, 19, 26.3, 2.8, 0.7, 'User Enters\n4-Digit PIN', process_color, 9)
draw_arrow(ax, 19, 27.1, 19, 26.7)
draw_rounded_box(ax, 19, 25.2, 2.8, 0.7, 'Confirm PIN\n(Re-enter)', process_color, 9)
draw_arrow(ax, 19, 25.9, 19, 25.55)
draw_diamond(ax, 19, 24.1, 2.8, 0.8, 'PINs Match?', decision_color, 9)
draw_arrow(ax, 19, 24.75, 19, 24.5)

# NO path for PIN mismatch
draw_arrow(ax, 20.4, 24.1, 21.5, 24.1, 'NO')
draw_rounded_box(ax, 21.5, 22.8, 1.8, 0.6, 'Show Error:\nPINs Mismatch', error_color, 8)
draw_arrow(ax, 21.5, 23.5, 21.5, 23.1)
# Loop back
draw_arrow(ax, 21.5, 22.5, 21.5, 21.8)
draw_arrow(ax, 21.5, 21.8, 19, 21.8)
draw_arrow(ax, 19, 21.8, 19, 25.55)

# YES path
draw_rounded_box(ax, 19, 22.8, 2.8, 0.7, 'Save PIN to\nSharedPreferences', database_color, 9, True)
draw_arrow(ax, 19, 23.7, 19, 23.15, 'YES')
draw_arrow(ax, 19, 22.45, 19, 21.8)
draw_arrow(ax, 19, 21.8, 12, 21.8)
draw_arrow(ax, 12, 21.8, 12, 21.3)

# PIN Lock Branch (MAIN PATH - LEFT SIDE)
draw_rounded_box(ax, 12, 25.9, 2.8, 0.8, 'PIN Lock Screen', screen_color, 10, True)
draw_rounded_box(ax, 12, 24.8, 2.8, 0.7, 'User Enters PIN', process_color, 9)
draw_arrow(ax, 12, 25.5, 12, 25.15)
draw_rounded_box(ax, 12, 23.7, 2.8, 0.7, 'Validate PIN with\nStored PIN', process_color, 9)
draw_arrow(ax, 12, 24.45, 12, 24.05)
draw_diamond(ax, 12, 22.6, 2.8, 0.8, 'PIN Correct?', decision_color, 9)
draw_arrow(ax, 12, 23.35, 12, 22.95)

# NO path for wrong PIN
draw_arrow(ax, 10.6, 22.6, 8.5, 22.6, 'NO')
draw_rounded_box(ax, 8.5, 21.3, 1.8, 0.6, 'Show Error:\nIncorrect PIN', error_color, 8)
draw_arrow(ax, 8.5, 22.3, 8.5, 21.6)
# Loop back
draw_arrow(ax, 8.5, 21, 8.5, 20.3)
draw_arrow(ax, 8.5, 20.3, 12, 20.3)
draw_arrow(ax, 12, 20.3, 12, 24.05)

# HOME SCREEN
draw_rounded_box(ax, 12, 20.8, 3, 0.9, 'HOME SCREEN', start_color, 12, True)
draw_arrow(ax, 12, 22.2, 12, 21.25, 'YES')

# Four main branches from home - BETTER SPACING
ax.text(12, 20, '4 Main Navigation Options:', ha='center', fontsize=10, style='italic', color='#333')

# Branch positions - more spread out
branch1_x = 3.5    # View Products
branch2_x = 9      # Add Product
branch3_x = 15     # New Transaction
branch4_x = 21     # Transaction History

# Arrows from home to branches
draw_arrow(ax, 12, 20.35, branch1_x, 19, color='#00BCD4')
draw_arrow(ax, 12, 20.35, branch2_x, 19, color='#FF9800')
draw_arrow(ax, 12, 20.35, branch3_x, 19, color='#9C27B0')
draw_arrow(ax, 12, 20.35, branch4_x, 19, color='#4CAF50')

# Branch 1: VIEW PRODUCTS (Far Left)
draw_rounded_box(ax, branch1_x, 18.5, 2.5, 0.7, 'View Products', screen_color, 10, True)
draw_rounded_box(ax, branch1_x, 17.4, 2.5, 0.6, 'Query Products\nSheet', process_color, 9)
draw_arrow(ax, branch1_x, 18.15, branch1_x, 17.7)
draw_database(ax, branch1_x, 16.5, 2.2, 0.6, 'Products Sheet', database_color)
draw_arrow(ax, branch1_x, 17.1, branch1_x, 16.8)
draw_rounded_box(ax, branch1_x, 15.6, 2.5, 0.6, 'Display List\nwith Search', screen_color, 9)
draw_arrow(ax, branch1_x, 16.2, branch1_x, 15.9)

draw_diamond(ax, branch1_x, 14.6, 2.5, 0.7, 'User Action?', decision_color, 9)
draw_arrow(ax, branch1_x, 15.25, branch1_x, 14.95)

# Edit option
draw_arrow(ax, branch1_x - 1.25, 14.6, branch1_x - 2, 14.6, 'EDIT')
draw_rounded_box(ax, branch1_x - 3.5, 14.6, 1.8, 0.5, 'Edit Screen', screen_color, 8)
draw_arrow(ax, branch1_x - 2, 14.6, branch1_x - 2.6, 14.6)
draw_rounded_box(ax, branch1_x - 3.5, 13.6, 1.8, 0.5, 'Update Row', database_color, 8)
draw_arrow(ax, branch1_x - 3.5, 14.35, branch1_x - 3.5, 13.85)
draw_arrow(ax, branch1_x - 3.5, 13.35, branch1_x - 3.5, 12.5)
draw_arrow(ax, branch1_x - 3.5, 12.5, branch1_x, 12.5)

# Delete option
draw_arrow(ax, branch1_x + 1.25, 14.6, branch1_x + 2, 14.6, 'DELETE')
draw_rounded_box(ax, branch1_x + 3.5, 14.6, 1.8, 0.5, 'Confirm\nDelete', decision_color, 8)
draw_arrow(ax, branch1_x + 2, 14.6, branch1_x + 2.6, 14.6)
draw_rounded_box(ax, branch1_x + 3.5, 13.6, 1.8, 0.5, 'Delete Row', database_color, 8)
draw_arrow(ax, branch1_x + 3.5, 14.35, branch1_x + 3.5, 13.85)
draw_arrow(ax, branch1_x + 3.5, 13.35, branch1_x + 3.5, 12.5)
draw_arrow(ax, branch1_x + 3.5, 12.5, branch1_x, 12.5)

# Back option
draw_arrow(ax, branch1_x, 14.25, branch1_x, 13, 'BACK')
draw_arrow(ax, branch1_x, 13, branch1_x, 12.5)

# Convergence point
draw_arrow(ax, branch1_x, 12.5, branch1_x, 11.5)

# Branch 2: ADD PRODUCT (Left-Center)
draw_rounded_box(ax, branch2_x, 18.5, 2.5, 0.7, 'Add Product', screen_color, 10, True)
draw_rounded_box(ax, branch2_x, 17.4, 2.5, 0.6, 'Enter: Name,\nQty, Price, Cat', process_color, 9)
draw_arrow(ax, branch2_x, 18.15, branch2_x, 17.7)

draw_diamond(ax, branch2_x, 16.4, 2.5, 0.7, 'Inputs Valid?\n(No empty fields)', decision_color, 8)
draw_arrow(ax, branch2_x, 17.1, branch2_x, 16.75)

# Invalid path
draw_arrow(ax, branch2_x + 1.25, 16.4, branch2_x + 2.5, 16.4, 'INVALID')
draw_rounded_box(ax, branch2_x + 2.5, 15.3, 1.5, 0.5, 'Show Error', error_color, 8)
draw_arrow(ax, branch2_x + 2.5, 16.15, branch2_x + 2.5, 15.55)
draw_arrow(ax, branch2_x + 2.5, 15.05, branch2_x + 2.5, 14.5)
draw_arrow(ax, branch2_x + 2.5, 14.5, branch2_x, 14.5)
draw_arrow(ax, branch2_x, 14.5, branch2_x, 17.1)

# Valid path
draw_rounded_box(ax, branch2_x, 15.3, 2.5, 0.6, 'Append Row to\nProducts Sheet', database_color, 9)
draw_arrow(ax, branch2_x, 16.05, branch2_x, 15.6, 'VALID')
draw_database(ax, branch2_x, 14.4, 2.2, 0.6, 'Products Sheet', database_color)
draw_arrow(ax, branch2_x, 15, branch2_x, 14.7)
draw_rounded_box(ax, branch2_x, 13.4, 2.5, 0.6, 'Success!\nProduct Added', start_color, 9)
draw_arrow(ax, branch2_x, 14.1, branch2_x, 13.7)
draw_arrow(ax, branch2_x, 13.1, branch2_x, 11.5)

# Branch 3: NEW TRANSACTION (Right-Center)
draw_rounded_box(ax, branch3_x, 18.5, 2.5, 0.7, 'New Transaction', screen_color, 10, True)
draw_rounded_box(ax, branch3_x, 17.4, 2.5, 0.6, 'Select Product\nfrom List', process_color, 9)
draw_arrow(ax, branch3_x, 18.15, branch3_x, 17.7)
draw_rounded_box(ax, branch3_x, 16.4, 2.5, 0.6, 'Enter Quantity\nto Sell', process_color, 9)
draw_arrow(ax, branch3_x, 17.1, branch3_x, 16.7)

draw_diamond(ax, branch3_x, 15.3, 2.5, 0.7, 'Enough Stock?', decision_color, 9)
draw_arrow(ax, branch3_x, 16.1, branch3_x, 15.65)

# Not enough stock
draw_arrow(ax, branch3_x + 1.25, 15.3, branch3_x + 2.5, 15.3, 'NO')
draw_rounded_box(ax, branch3_x + 2.5, 14.2, 1.8, 0.5, 'Insufficient\nStock Error', error_color, 8)
draw_arrow(ax, branch3_x + 2.5, 15.05, branch3_x + 2.5, 14.45)
draw_arrow(ax, branch3_x + 2.5, 13.95, branch3_x + 2.5, 13.3)
draw_arrow(ax, branch3_x + 2.5, 13.3, branch3_x, 13.3)
draw_arrow(ax, branch3_x, 13.3, branch3_x, 16.1)

# Enough stock
draw_rounded_box(ax, branch3_x, 14.2, 2.5, 0.6, 'Calculate Total\n(Qty × Price)', process_color, 9)
draw_arrow(ax, branch3_x, 14.95, branch3_x, 14.5, 'YES')
draw_rounded_box(ax, branch3_x, 13.2, 2.5, 0.6, 'Update Product\nQuantity (-Qty)', database_color, 9)
draw_arrow(ax, branch3_x, 13.9, branch3_x, 13.5)
draw_rounded_box(ax, branch3_x, 12.2, 2.5, 0.6, 'Add Transaction\nRow', database_color, 9)
draw_arrow(ax, branch3_x, 12.9, branch3_x, 12.5)
draw_database(ax, branch3_x, 11.3, 2.2, 0.6, 'Both Sheets\nUpdated', database_color)
draw_arrow(ax, branch3_x, 11.95, branch3_x, 11.6)
draw_arrow(ax, branch3_x, 11, branch3_x, 11.5)

# Branch 4: TRANSACTION HISTORY (Far Right)
draw_rounded_box(ax, branch4_x, 18.5, 2.5, 0.7, 'Transaction\nHistory', screen_color, 10, True)
draw_rounded_box(ax, branch4_x, 17.4, 2.5, 0.6, 'Query Trans\nSheet', process_color, 9)
draw_arrow(ax, branch4_x, 18.15, branch4_x, 17.7)
draw_database(ax, branch4_x, 16.4, 2.2, 0.6, 'Transactions\nSheet', database_color)
draw_arrow(ax, branch4_x, 17.1, branch4_x, 16.7)
draw_rounded_box(ax, branch4_x, 15.5, 2.5, 0.6, 'Display List\nSorted by Date', screen_color, 9)
draw_arrow(ax, branch4_x, 16.1, branch4_x, 15.8)
draw_rounded_box(ax, branch4_x, 14.5, 2.5, 0.6, 'Show: Product\nQty, Total, Date', process_color, 8)
draw_arrow(ax, branch4_x, 15.2, branch4_x, 14.8)
draw_rounded_box(ax, branch4_x, 13.5, 2.5, 0.6, 'View Only\n(No Edit)', process_color, 8)
draw_arrow(ax, branch4_x, 14.2, branch4_x, 13.8)
draw_arrow(ax, branch4_x, 13.2, branch4_x, 11.5)

# All branches converge
ax.text(12, 11, 'All Branches Return Here', ha='center', fontsize=9, style='italic', color='#666')
draw_arrow(ax, branch1_x, 11.5, 12, 10.5)
draw_arrow(ax, branch2_x, 11.5, 12, 10.5)
draw_arrow(ax, branch3_x, 11.5, 12, 10.5)
draw_arrow(ax, branch4_x, 11.5, 12, 10.5)

# Return to home decision
draw_diamond(ax, 12, 9.8, 3, 0.8, 'Continue Using\nApp?', decision_color, 10)
draw_arrow(ax, 12, 10.5, 12, 10.2)

# Loop back to home
draw_arrow(ax, 10.5, 9.8, 8, 9.8, 'YES')
draw_arrow(ax, 8, 9.8, 8, 20.8)
draw_arrow(ax, 8, 20.8, 10.5, 20.8)

# Exit path
draw_arrow(ax, 12, 9.4, 12, 8.8, 'NO')
draw_rounded_box(ax, 12, 8.2, 2, 0.7, 'EXIT APP', end_color, 11, True)
draw_arrow(ax, 12, 8.55, 12, 8.55)

# Legend
legend_x = 3
legend_y = 6
ax.text(legend_x, legend_y + 0.5, 'LEGEND:', fontsize=12, weight='bold')
draw_rounded_box(ax, legend_x, legend_y - 0.3, 1.5, 0.5, 'Start/End', start_color, 9)
draw_rounded_box(ax, legend_x, legend_y - 1, 1.5, 0.5, 'Process', process_color, 9)
draw_diamond(ax, legend_x, legend_y - 1.7, 1.5, 0.5, 'Decision', decision_color, 9)
draw_database(ax, legend_x, legend_y - 2.4, 1.5, 0.5, 'Database', database_color)
draw_rounded_box(ax, legend_x, legend_y - 3.1, 1.5, 0.5, 'Screen', screen_color, 9)
draw_rounded_box(ax, legend_x, legend_y - 3.8, 1.5, 0.5, 'Error', error_color, 9)

# Stats box
stats_x = 21
stats_y = 6
ax.text(stats_x, stats_y + 0.5, 'DATABASE INFO:', fontsize=11, weight='bold')
ax.text(stats_x, stats_y - 0.2, '• Google Sheets Backend', fontsize=9, ha='center')
ax.text(stats_x, stats_y - 0.7, '• 851 Products', fontsize=9, ha='center')
ax.text(stats_x, stats_y - 1.2, '• 2000+ Transactions', fontsize=9, ha='center')
ax.text(stats_x, stats_y - 1.7, '• Real-time Cloud Sync', fontsize=9, ha='center')
ax.text(stats_x, stats_y - 2.2, '• Service Account Auth', fontsize=9, ha='center')
ax.text(stats_x, stats_y - 2.7, '• No Import/Export Needed', fontsize=9, ha='center')

# Key Features box
features_x = 12
features_y = 5
ax.text(features_x, features_y + 0.5, 'KEY FEATURES:', fontsize=11, weight='bold', ha='center')
ax.text(features_x, features_y, '✓ PIN Security (SharedPreferences)', fontsize=9, ha='center')
ax.text(features_x, features_y - 0.5, '✓ Product CRUD Operations', fontsize=9, ha='center')
ax.text(features_x, features_y - 1, '✓ Stock Management & Validation', fontsize=9, ha='center')
ax.text(features_x, features_y - 1.5, '✓ Transaction Recording', fontsize=9, ha='center')
ax.text(features_x, features_y - 2, '✓ Cloud-based Database', fontsize=9, ha='center')

# Footer
ax.text(12, 0.8, 'Pharmacy Inventory Management App | IB Computer Science IA',
        ha='center', fontsize=10, style='italic', weight='bold')
ax.text(12, 0.3, 'Version 2 - Improved Spacing & Clarity',
        ha='center', fontsize=9, style='italic', color='#666')

plt.tight_layout()
plt.savefig('pharmacy_flowchart_v2.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("Flowchart v2 generated successfully!")
plt.close()
