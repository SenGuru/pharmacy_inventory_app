import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch

fig, ax = plt.subplots(figsize=(16, 11))
ax.set_xlim(0, 16)
ax.set_ylim(0, 11)
ax.axis('off')

# Title
ax.text(8, 10.5, 'Pharmacy Inventory Management System', ha='center', fontsize=20, weight='bold')
ax.text(8, 10, 'Entity Relationship Diagram (ERD)', ha='center', fontsize=15, style='italic')
ax.text(8, 9.5, 'Google Sheets Cloud Database', ha='center', fontsize=13, color='#666')

# Products Table
products_box = Rectangle((1, 4.5), 5.5, 4.5, facecolor='#E3F2FD', edgecolor='black', linewidth=3.5)
ax.add_patch(products_box)

# Header
products_header = Rectangle((1, 8.5), 5.5, 0.5, facecolor='#2196F3', edgecolor='black', linewidth=3.5)
ax.add_patch(products_header)
ax.text(3.75, 8.75, 'Products', ha='center', va='center', fontsize=16, weight='bold', color='white')

# Divider line
ax.plot([1, 6.5], [8.5, 8.5], 'k-', linewidth=3)

# Fields with PK notation
y_pos = 8.2
fields = [
    ('Row Number (Implicit)', 'INTEGER', 'PK', ''),
    ('name', 'TEXT', '', 'Product name'),
    ('quantity', 'INTEGER', '', 'Stock count'),
    ('price', 'REAL', '', 'Unit price (₹)'),
    ('category', 'TEXT', '', 'Type (Tablet/Syrup/etc)'),
    ('last_updated', 'TEXT (DATETIME)', '', 'Last modification timestamp')
]

for field, dtype, key, desc in fields:
    y_pos -= 0.65
    # Field name
    ax.text(1.2, y_pos, f'{field}', fontsize=10, weight='bold' if key == 'PK' else 'normal')
    # Data type
    ax.text(3.2, y_pos, f': {dtype}', fontsize=9, style='italic', color='#666')
    # Key indicator
    if key:
        ax.text(6.2, y_pos, key, fontsize=8, weight='bold', color='#4CAF50',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='#E8F5E9', edgecolor='#4CAF50'))

# Transactions Table
trans_box = Rectangle((9.5, 4.5), 5.5, 4.5, facecolor='#FFF3E0', edgecolor='black', linewidth=3.5)
ax.add_patch(trans_box)

# Header
trans_header = Rectangle((9.5, 8.5), 5.5, 0.5, facecolor='#FF9800', edgecolor='black', linewidth=3.5)
ax.add_patch(trans_header)
ax.text(12.25, 8.75, 'Transactions', ha='center', va='center', fontsize=16, weight='bold', color='white')

# Divider line
ax.plot([9.5, 15], [8.5, 8.5], 'k-', linewidth=3)

# Fields with FK notation
y_pos = 8.2
trans_fields = [
    ('Row Number (Implicit)', 'INTEGER', 'PK', ''),
    ('product_id', 'INTEGER', 'FK', 'References Products row'),
    ('quantity_sold', 'INTEGER', '', 'Amount sold in transaction'),
    ('total_amount', 'REAL', '', 'Total sale price (₹)'),
    ('transaction_date', 'TEXT (DATETIME)', '', 'Sale timestamp')
]

for field, dtype, key, desc in trans_fields:
    y_pos -= 0.65
    # Field name
    if key == 'FK':
        # Draw underline manually for FK
        ax.text(9.7, y_pos, f'{field}', fontsize=10, weight='bold', style='italic')
        ax.plot([9.7, 10.8], [y_pos-0.08, y_pos-0.08], 'k-', linewidth=1.5)
    else:
        ax.text(9.7, y_pos, f'{field}', fontsize=10, weight='bold' if key == 'PK' else 'normal')
    # Data type
    ax.text(11.7, y_pos, f': {dtype}', fontsize=9, style='italic', color='#666')
    # Key indicator
    if key:
        color = '#4CAF50' if key == 'PK' else '#9C27B0'
        bg_color = '#E8F5E9' if key == 'PK' else '#F3E5F5'
        ax.text(14.7, y_pos, key, fontsize=8, weight='bold', color=color,
                bbox=dict(boxstyle='round,pad=0.2', facecolor=bg_color, edgecolor=color))

# Relationship arrow with better styling
arrow = FancyArrowPatch((6.5, 7), (9.5, 7),
                       arrowstyle='->', mutation_scale=35, linewidth=4,
                       color='#9C27B0')
ax.add_patch(arrow)

# Cardinality notation
ax.text(6.7, 7.3, '1', fontsize=14, weight='bold', color='#9C27B0')
ax.text(9.1, 7.3, '*', fontsize=18, weight='bold', color='#9C27B0')
ax.text(8, 7.5, 'has many', fontsize=11, style='italic', weight='bold',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='#9C27B0', linewidth=2.5))

# Statistics box
stats_box = Rectangle((1, 1.8), 6.5, 2.3, facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=3)
ax.add_patch(stats_box)
ax.text(4.25, 3.8, 'Database Statistics', ha='center', fontsize=13, weight='bold', color='#4CAF50')
ax.text(1.5, 3.3, 'Products Table:', fontsize=11, weight='bold')
ax.text(1.5, 2.9, '  • Total Records: 851 products', fontsize=10)
ax.text(1.5, 2.5, '  • Categories: Tablet, Syrup, Capsule, Injection', fontsize=10)
ax.text(1.5, 2.1, 'Transactions Table:', fontsize=11, weight='bold')
ax.text(1.5, 1.7, '  • Total Records: 2000 sales transactions', fontsize=10)

# Storage info
storage_box = Rectangle((8.5, 1.8), 6.5, 2.3, facecolor='#F3E5F5', edgecolor='#9C27B0', linewidth=3)
ax.add_patch(storage_box)
ax.text(11.75, 3.8, 'Cloud Storage Information', ha='center', fontsize=13, weight='bold', color='#9C27B0')
ax.text(9, 3.3, 'Backend: Google Sheets API', fontsize=11, weight='bold')
ax.text(9, 2.9, '  • Package: gsheets (Python)', fontsize=10)
ax.text(9, 2.5, '  • Authentication: Service Account', fontsize=10)
ax.text(9, 2.1, '  • Spreadsheet ID: 1IWa3LaM7Iryfv6...', fontsize=10)

# Legend box
legend_box = Rectangle((1, 0.3), 6.5, 1.2, facecolor='#FFF9C4', edgecolor='#FFC107', linewidth=2.5)
ax.add_patch(legend_box)
ax.text(4.25, 1.2, 'Key:', ha='center', fontsize=11, weight='bold')
ax.text(1.5, 0.85, 'PK = Primary Key', fontsize=9, weight='bold')
ax.text(1.5, 0.55, 'FK = Foreign Key (underlined)', fontsize=9, weight='bold')
ax.text(4.5, 0.85, '1:* = One-to-Many Relationship', fontsize=9, weight='bold')
ax.text(4.5, 0.55, '₹ = Indian Rupee currency', fontsize=9, weight='bold')

plt.tight_layout()
plt.savefig('database_uml_v2.png', dpi=300, bbox_inches='tight', facecolor='white')
print("Database UML V2 created!")
plt.close()
