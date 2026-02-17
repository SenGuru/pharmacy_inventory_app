import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch

fig, ax = plt.subplots(figsize=(16, 12))
ax.set_xlim(0, 16)
ax.set_ylim(0, 12)
ax.axis('off')

# Title
ax.text(8, 11.5, 'Pharmacy Inventory Management System', ha='center', fontsize=20, weight='bold')
ax.text(8, 11, 'Entity Relationship Diagram (ERD)', ha='center', fontsize=15, style='italic')
ax.text(8, 10.5, 'Google Sheets Cloud Database', ha='center', fontsize=13, color='#666')

# Products Table - TALLER to fit all fields
products_box = Rectangle((1, 4.8), 5.5, 5.2, facecolor='#E3F2FD', edgecolor='black', linewidth=3.5)
ax.add_patch(products_box)

# Header
products_header = Rectangle((1, 9.5), 5.5, 0.5, facecolor='#2196F3', edgecolor='black', linewidth=3.5)
ax.add_patch(products_header)
ax.text(3.75, 9.75, 'Products', ha='center', va='center', fontsize=16, weight='bold', color='white')

# Divider line
ax.plot([1, 6.5], [9.5, 9.5], 'k-', linewidth=3)

# Fields with PK notation
y_pos = 9.2
fields = [
    ('Row Number (Implicit)', 'INTEGER', 'PK', 'Auto-generated'),
    ('name', 'TEXT', '', 'Product name'),
    ('quantity', 'INTEGER', '', 'Stock count'),
    ('price', 'REAL', '', 'Unit price (₹)'),
    ('category', 'TEXT', '', 'Type'),
    ('last_updated', 'TEXT (DATETIME)', '', 'Last modified')
]

for field, dtype, key, desc in fields:
    y_pos -= 0.7
    # Field name
    ax.text(1.2, y_pos, f'{field}', fontsize=10, weight='bold' if key == 'PK' else 'normal')
    # Data type
    ax.text(3.2, y_pos, f': {dtype}', fontsize=9, style='italic', color='#666')
    # Key indicator
    if key:
        ax.text(6.2, y_pos, key, fontsize=8, weight='bold', color='#4CAF50',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='#E8F5E9', edgecolor='#4CAF50'))

# Sample data box for Products
sample_prod = Rectangle((1, 3.5), 5.5, 1.1, facecolor='#F5F5F5', edgecolor='#2196F3', linewidth=2)
ax.add_patch(sample_prod)
ax.text(3.75, 4.3, 'Sample Record:', ha='center', fontsize=9, weight='bold', style='italic')
ax.text(1.3, 3.95, 'Paracetamol 500mg | 1044 | ₹2.50 | Tablet', fontsize=8, family='monospace')
ax.text(1.3, 3.65, '2025-09-25 18:47:12', fontsize=8, family='monospace')

# Transactions Table - TALLER
trans_box = Rectangle((9.5, 4.8), 5.5, 5.2, facecolor='#FFF3E0', edgecolor='black', linewidth=3.5)
ax.add_patch(trans_box)

# Header
trans_header = Rectangle((9.5, 9.5), 5.5, 0.5, facecolor='#FF9800', edgecolor='black', linewidth=3.5)
ax.add_patch(trans_header)
ax.text(12.25, 9.75, 'Transactions', ha='center', va='center', fontsize=16, weight='bold', color='white')

# Divider line
ax.plot([9.5, 15], [9.5, 9.5], 'k-', linewidth=3)

# Fields with FK notation
y_pos = 9.2
trans_fields = [
    ('Row Number (Implicit)', 'INTEGER', 'PK', 'Auto-generated'),
    ('product_id', 'INTEGER', 'FK', 'Refs Products row'),
    ('quantity_sold', 'INTEGER', '', 'Amount sold'),
    ('total_amount', 'REAL', '', 'Total price (₹)'),
    ('transaction_date', 'TEXT (DATETIME)', '', 'Sale timestamp')
]

for field, dtype, key, desc in trans_fields:
    y_pos -= 0.7
    # Field name
    if key == 'FK':
        # Draw underline manually for FK
        ax.text(9.7, y_pos, f'{field}', fontsize=10, weight='bold', style='italic')
        ax.plot([9.7, 10.9], [y_pos-0.08, y_pos-0.08], 'k-', linewidth=1.5)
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

# Sample data box for Transactions
sample_trans = Rectangle((9.5, 3.5), 5.5, 1.1, facecolor='#F5F5F5', edgecolor='#FF9800', linewidth=2)
ax.add_patch(sample_trans)
ax.text(12.25, 4.3, 'Sample Record:', ha='center', fontsize=9, weight='bold', style='italic')
ax.text(9.7, 3.95, 'Product #113 | Qty: 10 | ₹120.00', fontsize=8, family='monospace')
ax.text(9.7, 3.65, '2025-10-27 10:50:10', fontsize=8, family='monospace')

# Relationship arrow with better styling
arrow = FancyArrowPatch((6.5, 7.5), (9.5, 7.5),
                       arrowstyle='->', mutation_scale=35, linewidth=4,
                       color='#9C27B0')
ax.add_patch(arrow)

# Cardinality notation
ax.text(6.7, 7.8, '1', fontsize=14, weight='bold', color='#9C27B0')
ax.text(9.1, 7.8, '*', fontsize=18, weight='bold', color='#9C27B0')
ax.text(8, 8.1, 'has many', fontsize=11, style='italic', weight='bold',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='#9C27B0', linewidth=2.5))

# Statistics box
stats_box = Rectangle((1, 1.6), 6.5, 1.6, facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=3)
ax.add_patch(stats_box)
ax.text(4.25, 3, 'Database Statistics', ha='center', fontsize=13, weight='bold', color='#4CAF50')
ax.text(1.5, 2.5, 'Products Table: 851 records', fontsize=10, weight='bold')
ax.text(1.5, 2.1, '  • Categories: Tablet, Syrup, Capsule, Injection', fontsize=9)
ax.text(1.5, 1.75, 'Transactions Table: 2000 records', fontsize=10, weight='bold')

# Storage info
storage_box = Rectangle((8.5, 1.6), 6.5, 1.6, facecolor='#F3E5F5', edgecolor='#9C27B0', linewidth=3)
ax.add_patch(storage_box)
ax.text(11.75, 3, 'Cloud Storage Details', ha='center', fontsize=13, weight='bold', color='#9C27B0')
ax.text(9, 2.5, 'Google Sheets API (gsheets package)', fontsize=10, weight='bold')
ax.text(9, 2.1, '  • Service Account Authentication', fontsize=9)
ax.text(9, 1.75, '  • Real-time synchronization', fontsize=9)

# Legend box
legend_box = Rectangle((1, 0.3), 14, 1.1, facecolor='#FFF9C4', edgecolor='#FFC107', linewidth=2.5)
ax.add_patch(legend_box)
ax.text(8, 1.15, 'Legend & Notes:', ha='center', fontsize=12, weight='bold')
ax.text(1.5, 0.8, 'PK = Primary Key (Row Number)', fontsize=9, weight='bold')
ax.text(1.5, 0.5, 'FK = Foreign Key (underlined)', fontsize=9, weight='bold')
ax.text(6, 0.8, '1:* = One-to-Many Relationship', fontsize=9, weight='bold')
ax.text(6, 0.5, 'Row numbers are implicit in Google Sheets', fontsize=9)
ax.text(11, 0.8, '₹ = Indian Rupee', fontsize=9, weight='bold')
ax.text(11, 0.5, 'All timestamps in YYYY-MM-DD HH:MM:SS', fontsize=9)

plt.tight_layout()
plt.savefig('database_uml_v3.png', dpi=300, bbox_inches='tight', facecolor='white')
print("Database UML V3 created!")
plt.close()
