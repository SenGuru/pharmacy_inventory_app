import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, FancyArrowPatch

fig, ax = plt.subplots(figsize=(14, 10))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')

# Title
ax.text(7, 9.5, 'Pharmacy Inventory Management System', ha='center', fontsize=18, weight='bold')
ax.text(7, 9, 'Database Structure - UML Diagram', ha='center', fontsize=14, style='italic')
ax.text(7, 8.6, 'Google Sheets Backend', ha='center', fontsize=12, color='#666')

# Products Table
products_box = Rectangle((1, 4), 4.5, 3.8, facecolor='#E3F2FD', edgecolor='black', linewidth=3)
ax.add_patch(products_box)

# Header
products_header = Rectangle((1, 7.3), 4.5, 0.5, facecolor='#2196F3', edgecolor='black', linewidth=3)
ax.add_patch(products_header)
ax.text(3.25, 7.55, 'Products', ha='center', va='center', fontsize=14, weight='bold', color='white')

# Fields
y_pos = 7
fields = [
    ('name', 'TEXT', 'Product name'),
    ('quantity', 'INTEGER', 'Stock quantity'),
    ('price', 'REAL', 'Unit price'),
    ('category', 'TEXT', 'Product category'),
    ('last_updated', 'TEXT', 'Last modified timestamp')
]

for field, dtype, desc in fields:
    y_pos -= 0.6
    ax.text(1.2, y_pos, f'{field}', fontsize=10, weight='bold')
    ax.text(2.8, y_pos, f': {dtype}', fontsize=9, style='italic')

# Transactions Table
trans_box = Rectangle((8.5, 4), 4.5, 3.8, facecolor='#FFF3E0', edgecolor='black', linewidth=3)
ax.add_patch(trans_box)

# Header
trans_header = Rectangle((8.5, 7.3), 4.5, 0.5, facecolor='#FF9800', edgecolor='black', linewidth=3)
ax.add_patch(trans_header)
ax.text(10.75, 7.55, 'Transactions', ha='center', va='center', fontsize=14, weight='bold', color='white')

# Fields
y_pos = 7
trans_fields = [
    ('product_id', 'INTEGER', 'FK to Products'),
    ('quantity_sold', 'INTEGER', 'Amount sold'),
    ('total_amount', 'REAL', 'Total price'),
    ('transaction_date', 'TEXT', 'Transaction timestamp')
]

for field, dtype, desc in trans_fields:
    y_pos -= 0.6
    ax.text(8.7, y_pos, f'{field}', fontsize=10, weight='bold')
    ax.text(10.5, y_pos, f': {dtype}', fontsize=9, style='italic')

# Relationship arrow
arrow = FancyArrowPatch((5.5, 6), (8.5, 6),
                       arrowstyle='->', mutation_scale=30, linewidth=3,
                       color='#9C27B0')
ax.add_patch(arrow)
ax.text(7, 6.4, '1', fontsize=12, weight='bold')
ax.text(7, 5.6, '*', fontsize=16, weight='bold')
ax.text(7, 6.8, 'has many', fontsize=10, style='italic',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#9C27B0', linewidth=2))

# Statistics box
stats_box = Rectangle((1, 1.5), 5.5, 2, facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=3)
ax.add_patch(stats_box)
ax.text(3.75, 3.2, 'Database Statistics', ha='center', fontsize=12, weight='bold', color='#4CAF50')
ax.text(1.5, 2.7, 'Products Table:', fontsize=10, weight='bold')
ax.text(1.5, 2.3, '  - Total Records: 851', fontsize=9)
ax.text(1.5, 1.9, '  - Categories: Tablet, Syrup, Capsule, etc.', fontsize=9)

# Storage info
storage_box = Rectangle((7.5, 1.5), 5.5, 2, facecolor='#F3E5F5', edgecolor='#9C27B0', linewidth=3)
ax.add_patch(storage_box)
ax.text(10.25, 3.2, 'Storage Information', ha='center', fontsize=12, weight='bold', color='#9C27B0')
ax.text(8, 2.7, 'Backend: Google Sheets', fontsize=10, weight='bold')
ax.text(8, 2.3, '  - Spreadsheet ID: 1IWa3LaM...', fontsize=9)
ax.text(8, 1.9, '  - Authentication: Service Account', fontsize=9)

# Footer
ax.text(7, 0.8, 'Note: product_id in Transactions refers to row number in Products sheet',
        ha='center', fontsize=9, style='italic',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#FFF9C4', edgecolor='#FFC107', linewidth=2))
ax.text(7, 0.3, 'Data stored in cloud via Google Sheets API using gsheets package',
        ha='center', fontsize=8, style='italic')

plt.tight_layout()
plt.savefig('database_uml_v1.png', dpi=300, bbox_inches='tight', facecolor='white')
print("Database UML V1 created!")
plt.close()
