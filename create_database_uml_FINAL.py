import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch

fig, ax = plt.subplots(figsize=(17, 12))
ax.set_xlim(0, 17)
ax.set_ylim(0, 12)
ax.axis('off')

# Title
ax.text(8.5, 11.5, 'Pharmacy Inventory Management System', ha='center', fontsize=21, weight='bold')
ax.text(8.5, 11, 'Entity Relationship Diagram (ERD)', ha='center', fontsize=16, style='italic')
ax.text(8.5, 10.5, 'Google Sheets Cloud Database', ha='center', fontsize=14, color='#555')

# Products Table
products_box = Rectangle((0.8, 4.8), 6, 5.2, facecolor='#E3F2FD', edgecolor='black', linewidth=4)
ax.add_patch(products_box)

# Header
products_header = Rectangle((0.8, 9.5), 6, 0.5, facecolor='#1976D2', edgecolor='black', linewidth=4)
ax.add_patch(products_header)
ax.text(3.8, 9.75, 'Products', ha='center', va='center', fontsize=17, weight='bold', color='white')

# Divider line
ax.plot([0.8, 6.8], [9.5, 9.5], 'k-', linewidth=3.5)

# Fields
y_pos = 9.15
fields = [
    ('Row Number (Implicit)', 'INTEGER', 'PK'),
    ('name', 'TEXT', ''),
    ('quantity', 'INTEGER', ''),
    ('price', 'REAL', ''),
    ('category', 'TEXT', ''),
    ('last_updated', 'TEXT (DATETIME)', '')
]

for i, (field, dtype, key) in enumerate(fields):
    y_pos -= 0.7
    # Field name
    ax.text(1.1, y_pos, f'{field}', fontsize=11, weight='bold' if key == 'PK' else 'normal')
    # Data type
    ax.text(3.5, y_pos, f': {dtype}', fontsize=10, style='italic', color='#555')
    # Key indicator
    if key:
        ax.text(6.5, y_pos, key, fontsize=9, weight='bold', color='white',
                bbox=dict(boxstyle='round,pad=0.25', facecolor='#4CAF50', edgecolor='black', linewidth=2))
    # Add light separator line
    if i < len(fields) - 1:
        ax.plot([1, 6.6], [y_pos-0.35, y_pos-0.35], 'k-', linewidth=0.3, alpha=0.3)

# Sample data box
sample_prod = Rectangle((0.8, 3.4), 6, 1.2, facecolor='#F0F0F0', edgecolor='#1976D2', linewidth=2.5)
ax.add_patch(sample_prod)
ax.text(3.8, 4.35, 'Example Record:', ha='center', fontsize=10, weight='bold', style='italic')
ax.text(1.1, 3.95, 'Paracetamol 500mg | Qty: 1044 | ₹2.50', fontsize=9, family='monospace')
ax.text(1.1, 3.65, 'Category: Tablet | Updated: 2025-09-25', fontsize=9, family='monospace')

# Transactions Table
trans_box = Rectangle((10.2, 4.8), 6, 5.2, facecolor='#FFF3E0', edgecolor='black', linewidth=4)
ax.add_patch(trans_box)

# Header
trans_header = Rectangle((10.2, 9.5), 6, 0.5, facecolor='#F57C00', edgecolor='black', linewidth=4)
ax.add_patch(trans_header)
ax.text(13.2, 9.75, 'Transactions', ha='center', va='center', fontsize=17, weight='bold', color='white')

# Divider line
ax.plot([10.2, 16.2], [9.5, 9.5], 'k-', linewidth=3.5)

# Fields
y_pos = 9.15
trans_fields = [
    ('Row Number (Implicit)', 'INTEGER', 'PK'),
    ('product_id', 'INTEGER', 'FK'),
    ('quantity_sold', 'INTEGER', ''),
    ('total_amount', 'REAL', ''),
    ('transaction_date', 'TEXT (DATETIME)', '')
]

for i, (field, dtype, key) in enumerate(trans_fields):
    y_pos -= 0.7
    # Field name with underline for FK
    if key == 'FK':
        ax.text(10.5, y_pos, f'{field}', fontsize=11, weight='bold', style='italic')
        ax.plot([10.5, 11.8], [y_pos-0.1, y_pos-0.1], 'k-', linewidth=2)
    else:
        ax.text(10.5, y_pos, f'{field}', fontsize=11, weight='bold' if key == 'PK' else 'normal')
    # Data type
    ax.text(12.9, y_pos, f': {dtype}', fontsize=10, style='italic', color='#555')
    # Key indicator
    if key:
        color = '#4CAF50' if key == 'PK' else '#9C27B0'
        ax.text(16, y_pos, key, fontsize=9, weight='bold', color='white',
                bbox=dict(boxstyle='round,pad=0.25', facecolor=color, edgecolor='black', linewidth=2))
    # Add light separator line
    if i < len(trans_fields) - 1:
        ax.plot([10.4, 16], [y_pos-0.35, y_pos-0.35], 'k-', linewidth=0.3, alpha=0.3)

# Sample data box
sample_trans = Rectangle((10.2, 3.4), 6, 1.2, facecolor='#F0F0F0', edgecolor='#F57C00', linewidth=2.5)
ax.add_patch(sample_trans)
ax.text(13.2, 4.35, 'Example Record:', ha='center', fontsize=10, weight='bold', style='italic')
ax.text(10.5, 3.95, 'Product ID: 113 | Sold: 10 units', fontsize=9, family='monospace')
ax.text(10.5, 3.65, 'Total: ₹120.00 | Date: 2025-10-27 10:50', fontsize=9, family='monospace')

# Relationship arrow
arrow = FancyArrowPatch((6.8, 7.5), (10.2, 7.5),
                       arrowstyle='->', mutation_scale=38, linewidth=4.5,
                       color='#9C27B0')
ax.add_patch(arrow)

# Cardinality
ax.text(7, 7.85, '1', fontsize=15, weight='bold', color='#9C27B0')
ax.text(9.8, 7.85, '*', fontsize=20, weight='bold', color='#9C27B0')
ax.text(8.5, 8.15, 'has many', fontsize=12, style='italic', weight='bold',
        bbox=dict(boxstyle='round,pad=0.45', facecolor='white', edgecolor='#9C27B0', linewidth=3))

# Statistics box
stats_box = Rectangle((0.8, 1.5), 7, 1.7, facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=3.5)
ax.add_patch(stats_box)
ax.text(4.3, 3, 'Database Statistics', ha='center', fontsize=14, weight='bold', color='#2E7D32')
ax.text(1.3, 2.5, '• Products Table: 851 records', fontsize=10, weight='bold')
ax.text(1.3, 2.15, '  Categories: Tablet, Syrup, Capsule, Injection', fontsize=9)
ax.text(1.3, 1.75, '• Transactions Table: 2000 sale records', fontsize=10, weight='bold')

# Storage info
storage_box = Rectangle((9.2, 1.5), 7, 1.7, facecolor='#F3E5F5', edgecolor='#9C27B0', linewidth=3.5)
ax.add_patch(storage_box)
ax.text(12.7, 3, 'Cloud Storage Implementation', ha='center', fontsize=14, weight='bold', color='#6A1B9A')
ax.text(9.7, 2.5, '• Backend: Google Sheets API', fontsize=10, weight='bold')
ax.text(9.7, 2.15, '  Package: gsheets (Python/Dart integration)', fontsize=9)
ax.text(9.7, 1.75, '• Authentication: Service Account (secure)', fontsize=10)

# Legend box
legend_box = Rectangle((0.8, 0.25), 15.4, 1, facecolor='#FFF9C4', edgecolor='#F57F17', linewidth=3)
ax.add_patch(legend_box)
ax.text(8.5, 1, 'Legend & Key Notes:', ha='center', fontsize=13, weight='bold')
ax.text(1.3, 0.65, 'PK = Primary Key (implicit row ID in Sheets)', fontsize=9, weight='bold')
ax.text(1.3, 0.4, 'FK = Foreign Key (underlined, references PK)', fontsize=9, weight='bold')
ax.text(7, 0.65, '1:* = One-to-Many Relationship', fontsize=9, weight='bold')
ax.text(7, 0.4, 'Each Product can have multiple Transactions', fontsize=9)
ax.text(12.3, 0.65, '₹ = Indian Rupee currency', fontsize=9, weight='bold')
ax.text(12.3, 0.4, 'Timestamps: YYYY-MM-DD HH:MM:SS format', fontsize=9)

plt.tight_layout()
plt.savefig('database_uml_FINAL.png', dpi=300, bbox_inches='tight', facecolor='white')
print("\n" + "="*70)
print("DATABASE UML DIAGRAM COMPLETED!")
print("="*70)
print("\nFile: database_uml_FINAL.png")
print("\nFeatures:")
print("  - Complete ERD with 2 entities")
print("  - Primary Keys (PK) and Foreign Keys (FK) clearly marked")
print("  - Sample data for both tables")
print("  - Database statistics (851 products, 2000 transactions)")
print("  - Cloud storage implementation details")
print("  - Professional IB Criterion B style")
print("  - Complete legend with all notation explained")
plt.close()
