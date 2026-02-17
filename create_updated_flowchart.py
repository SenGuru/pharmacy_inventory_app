import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

fig, ax = plt.subplots(figsize=(20, 28))
ax.set_xlim(0, 20)
ax.set_ylim(0, 28)
ax.axis('off')

# Color scheme
start_color = '#4CAF50'
process_color = '#2196F3'
decision_color = '#FF9800'
database_color = '#9C27B0'
screen_color = '#00BCD4'
end_color = '#F44336'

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

def draw_arrow(ax, x1, y1, x2, y2, label='', style='->'):
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                          arrowstyle=style, mutation_scale=20, linewidth=2,
                          color='black')
    ax.add_patch(arrow)
    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x + 0.3, mid_y, label, fontsize=9,
                bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))

def draw_database(ax, x, y, width, height, text, color):
    rect = FancyBboxPatch((x - width/2, y - height/2), width, height,
                         boxstyle="round,pad=0.1",
                         facecolor=color, edgecolor='black', linewidth=2)
    ax.add_patch(rect)
    ax.text(x, y, text, ha='center', va='center', fontsize=9,
            weight='bold', color='white', wrap=True)

# Title
ax.text(10, 27, 'Pharmacy Inventory Management App - Complete Flowchart',
        ha='center', fontsize=18, weight='bold')
ax.text(10, 26.3, 'Google Sheets Backend with PIN Authentication',
        ha='center', fontsize=12, style='italic')

# START
draw_rounded_box(ax, 10, 25, 2, 0.6, 'START APP', start_color, 11, True)
draw_arrow(ax, 10, 24.7, 10, 24.2)

# Check PIN Setup
draw_diamond(ax, 10, 23.7, 3, 0.8, 'PIN Already\nSetup?', decision_color, 10)
draw_arrow(ax, 11.5, 23.7, 13, 23.7, 'NO')
draw_arrow(ax, 10, 23.3, 10, 22.8, 'YES')

# PIN Setup Branch (RIGHT)
draw_rounded_box(ax, 15, 23.7, 2.5, 0.7, 'PIN Setup Screen', screen_color, 10)
draw_arrow(ax, 13, 23.7, 13.5, 23.7)
draw_rounded_box(ax, 15, 22.7, 2.5, 0.7, 'User Enters\n4-Digit PIN', process_color, 9)
draw_arrow(ax, 15, 23.3, 15, 23.05)
draw_rounded_box(ax, 15, 21.7, 2.5, 0.7, 'Confirm PIN\n(Re-enter)', process_color, 9)
draw_arrow(ax, 15, 22.35, 15, 22.05)
draw_diamond(ax, 15, 20.7, 2.5, 0.7, 'PINs Match?', decision_color, 9)
draw_arrow(ax, 15, 21.35, 15, 21.05)
draw_arrow(ax, 16.5, 20.7, 17.5, 20.7, 'NO')
draw_rounded_box(ax, 17.5, 19.5, 1.5, 0.6, 'Show Error', end_color, 8)
draw_arrow(ax, 17.5, 20.4, 17.5, 19.8)
draw_arrow(ax, 17.5, 19.2, 17.5, 18.5)
draw_arrow(ax, 17.5, 18.5, 15, 18.5)
draw_arrow(ax, 15, 18.5, 15, 22.1)
draw_rounded_box(ax, 15, 19.5, 2, 0.6, 'Save PIN to\nSharedPreferences', database_color, 9)
draw_arrow(ax, 15, 20.35, 15, 19.8, 'YES')
draw_arrow(ax, 15, 19.2, 10, 19.2)
draw_arrow(ax, 10, 19.2, 10, 18.8)

# PIN Lock Branch (MAIN)
draw_rounded_box(ax, 10, 22.4, 2.5, 0.7, 'PIN Lock Screen', screen_color, 10)
draw_rounded_box(ax, 10, 21.4, 2.5, 0.7, 'User Enters PIN', process_color, 9)
draw_arrow(ax, 10, 22.05, 10, 21.75)
draw_rounded_box(ax, 10, 20.4, 2.5, 0.7, 'Validate PIN', process_color, 9)
draw_arrow(ax, 10, 21.05, 10, 20.75)
draw_diamond(ax, 10, 19.4, 2.5, 0.7, 'PIN Correct?', decision_color, 9)
draw_arrow(ax, 10, 20.05, 10, 19.75)
draw_arrow(ax, 8.5, 19.4, 7, 19.4, 'NO')
draw_rounded_box(ax, 7, 18.4, 1.8, 0.6, 'Show Error', end_color, 8)
draw_arrow(ax, 7, 19.05, 7, 18.7)
draw_arrow(ax, 7, 18.1, 7, 17.5)
draw_arrow(ax, 7, 17.5, 10, 17.5)
draw_arrow(ax, 10, 17.5, 10, 20.75)

# HOME SCREEN
draw_rounded_box(ax, 10, 18.2, 2.5, 0.7, 'HOME SCREEN', start_color, 11, True)
draw_arrow(ax, 10, 19.05, 10, 18.55, 'YES')

# Four main branches from home
draw_arrow(ax, 10, 17.85, 4, 16.5)
draw_arrow(ax, 10, 17.85, 7.5, 16.5)
draw_arrow(ax, 10, 17.85, 12.5, 16.5)
draw_arrow(ax, 10, 17.85, 16, 16.5)

# Branch 1: VIEW PRODUCTS (Far Left)
draw_rounded_box(ax, 4, 16, 2.2, 0.6, 'View Products', screen_color, 9)
draw_rounded_box(ax, 4, 15, 2.2, 0.6, 'Query Google\nSheets API', process_color, 8)
draw_arrow(ax, 4, 15.7, 4, 15.3)
draw_database(ax, 4, 14, 2, 0.6, 'Products Sheet', database_color)
draw_arrow(ax, 4, 14.7, 4, 14.3)
draw_rounded_box(ax, 4, 13.2, 2.2, 0.6, 'Display Product\nList', screen_color, 8)
draw_arrow(ax, 4, 13.7, 4, 13.5)
draw_diamond(ax, 4, 12.3, 2.2, 0.6, 'User Selects\nProduct?', decision_color, 8)
draw_arrow(ax, 4, 12.9, 4, 12.6)
draw_arrow(ax, 5.3, 12.3, 6.5, 12.3, 'YES')
draw_rounded_box(ax, 6.5, 11.3, 1.8, 0.6, 'Edit Product\nScreen', screen_color, 8)
draw_arrow(ax, 6.5, 11.9, 6.5, 11.6)
draw_rounded_box(ax, 6.5, 10.3, 1.8, 0.6, 'Modify Details', process_color, 8)
draw_arrow(ax, 6.5, 10.9, 6.5, 10.6)
draw_rounded_box(ax, 6.5, 9.3, 1.8, 0.6, 'Update Sheet\nRow', database_color, 8)
draw_arrow(ax, 6.5, 9.9, 6.5, 9.6)
draw_arrow(ax, 6.5, 9, 6.5, 8.5)
draw_arrow(ax, 6.5, 8.5, 10, 8.5)
draw_arrow(ax, 4, 12, 4, 11.5, 'NO')
draw_arrow(ax, 4, 11.5, 4, 8.5)
draw_arrow(ax, 4, 8.5, 10, 8.5)

# Branch 2: ADD PRODUCT (Left-Center)
draw_rounded_box(ax, 7.5, 16, 2.2, 0.6, 'Add Product', screen_color, 9)
draw_rounded_box(ax, 7.5, 15, 2.2, 0.6, 'Enter Product\nDetails', process_color, 8)
draw_arrow(ax, 7.5, 15.7, 7.5, 15.3)
draw_diamond(ax, 7.5, 14, 2.2, 0.7, 'Validate\nInputs?', decision_color, 8)
draw_arrow(ax, 7.5, 14.7, 7.5, 14.35)
draw_arrow(ax, 8.8, 14, 10, 14, 'INVALID')
draw_rounded_box(ax, 10, 13, 1.5, 0.5, 'Show Error', end_color, 7)
draw_arrow(ax, 10, 13.5, 10, 13.25)
draw_arrow(ax, 10, 12.75, 10, 12.3)
draw_arrow(ax, 10, 12.3, 7.5, 12.3)
draw_arrow(ax, 7.5, 12.3, 7.5, 14.7)
draw_rounded_box(ax, 7.5, 12.8, 2.2, 0.6, 'Append Row to\nProducts Sheet', database_color, 8)
draw_arrow(ax, 7.5, 13.65, 7.5, 13.1, 'VALID')
draw_database(ax, 7.5, 11.8, 2, 0.6, 'Products Sheet', database_color)
draw_arrow(ax, 7.5, 12.5, 7.5, 12.1)
draw_rounded_box(ax, 7.5, 11, 2.2, 0.6, 'Success Message', start_color, 8)
draw_arrow(ax, 7.5, 11.5, 7.5, 11.3)
draw_arrow(ax, 7.5, 10.7, 7.5, 8.5)
draw_arrow(ax, 7.5, 8.5, 10, 8.5)

# Branch 3: NEW TRANSACTION (Right-Center)
draw_rounded_box(ax, 12.5, 16, 2.2, 0.6, 'New Transaction', screen_color, 9)
draw_rounded_box(ax, 12.5, 15, 2.2, 0.6, 'Select Product', process_color, 8)
draw_arrow(ax, 12.5, 15.7, 12.5, 15.3)
draw_rounded_box(ax, 12.5, 14, 2.2, 0.6, 'Enter Quantity\nSold', process_color, 8)
draw_arrow(ax, 12.5, 14.7, 12.5, 14.3)
draw_diamond(ax, 12.5, 13, 2.2, 0.7, 'Stock\nAvailable?', decision_color, 8)
draw_arrow(ax, 12.5, 13.7, 12.5, 13.35)
draw_arrow(ax, 13.8, 13, 15, 13, 'NO')
draw_rounded_box(ax, 15, 12, 1.5, 0.5, 'Insufficient\nStock Error', end_color, 7)
draw_arrow(ax, 15, 12.5, 15, 12.25)
draw_arrow(ax, 15, 11.75, 15, 11.3)
draw_arrow(ax, 15, 11.3, 12.5, 11.3)
draw_arrow(ax, 12.5, 11.3, 12.5, 13.7)
draw_rounded_box(ax, 12.5, 11.8, 2.2, 0.6, 'Update Product\nQuantity', database_color, 8)
draw_arrow(ax, 12.5, 12.65, 12.5, 12.1, 'YES')
draw_rounded_box(ax, 12.5, 10.8, 2.2, 0.6, 'Add Transaction\nRow', database_color, 8)
draw_arrow(ax, 12.5, 11.5, 12.5, 11.1)
draw_database(ax, 12.5, 9.8, 2, 0.6, 'Sheets DB', database_color)
draw_arrow(ax, 12.5, 10.5, 12.5, 10.1)
draw_rounded_box(ax, 12.5, 9, 2.2, 0.6, 'Sale Complete', start_color, 8)
draw_arrow(ax, 12.5, 9.5, 12.5, 9.3)
draw_arrow(ax, 12.5, 8.7, 12.5, 8.5)
draw_arrow(ax, 12.5, 8.5, 10, 8.5)

# Branch 4: TRANSACTION HISTORY (Far Right)
draw_rounded_box(ax, 16, 16, 2.2, 0.6, 'Transaction\nHistory', screen_color, 9)
draw_rounded_box(ax, 16, 15, 2.2, 0.6, 'Query Sheets\nAPI', process_color, 8)
draw_arrow(ax, 16, 15.7, 16, 15.3)
draw_database(ax, 16, 14, 2, 0.6, 'Transactions\nSheet', database_color)
draw_arrow(ax, 16, 14.7, 16, 14.3)
draw_rounded_box(ax, 16, 13, 2.2, 0.6, 'Display\nTransaction List', screen_color, 8)
draw_arrow(ax, 16, 13.7, 16, 13.3)
draw_rounded_box(ax, 16, 12, 2.2, 0.6, 'Show: Product,\nQty, Amount, Date', process_color, 7)
draw_arrow(ax, 16, 12.7, 16, 12.3)
draw_arrow(ax, 16, 11.7, 16, 8.5)
draw_arrow(ax, 16, 8.5, 10, 8.5)

# Return to home
draw_arrow(ax, 10, 8.5, 10, 7.5)
draw_diamond(ax, 10, 7, 2.5, 0.7, 'Return to\nHome?', decision_color, 9)
draw_arrow(ax, 10, 7.35, 10, 7)
draw_arrow(ax, 10, 6.65, 10, 6.2, 'YES')
draw_arrow(ax, 10, 6.2, 10, 18.2)
draw_arrow(ax, 11.5, 7, 13, 7, 'NO')

# END
draw_rounded_box(ax, 13, 6, 1.5, 0.5, 'EXIT APP', end_color, 9, True)
draw_arrow(ax, 13, 6.5, 13, 6.25)

# Legend
legend_y = 4.5
ax.text(2, legend_y, 'LEGEND:', fontsize=11, weight='bold')
draw_rounded_box(ax, 2, legend_y - 0.6, 1.2, 0.4, 'Start/End', start_color, 8)
draw_rounded_box(ax, 2, legend_y - 1.2, 1.2, 0.4, 'Process', process_color, 8)
draw_diamond(ax, 2, legend_y - 1.8, 1.2, 0.4, 'Decision', decision_color, 8)
draw_database(ax, 2, legend_y - 2.4, 1.2, 0.4, 'Database', database_color)
draw_rounded_box(ax, 2, legend_y - 3, 1.2, 0.4, 'Screen', screen_color, 8)

# Stats box
stats_y = 4.5
ax.text(18, stats_y, 'DATABASE INFO:', fontsize=10, weight='bold')
ax.text(18, stats_y - 0.5, '• Google Sheets Backend', fontsize=8, ha='center')
ax.text(18, stats_y - 0.9, '• 851 Products', fontsize=8, ha='center')
ax.text(18, stats_y - 1.3, '• 2000+ Transactions', fontsize=8, ha='center')
ax.text(18, stats_y - 1.7, '• Real-time Sync', fontsize=8, ha='center')
ax.text(18, stats_y - 2.1, '• Service Account Auth', fontsize=8, ha='center')

# Footer
ax.text(10, 0.5, 'Pharmacy Inventory App | IB Computer Science IA | Google Sheets Integration',
        ha='center', fontsize=9, style='italic')

plt.tight_layout()
plt.savefig('pharmacy_flowchart_v1.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("Flowchart v1 generated successfully!")
plt.close()
