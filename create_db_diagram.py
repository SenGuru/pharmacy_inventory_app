import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

fig, ax = plt.subplots(figsize=(14, 10))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')

# Title
ax.text(7, 9.5, 'Pharmacy Inventory Database - UML Diagram',
        fontsize=20, fontweight='bold', ha='center')
ax.text(7, 9.1, 'SQLite Database Schema',
        fontsize=12, ha='center', style='italic', color='gray')

# Products Table
products_x, products_y = 1.5, 4
products_width, products_height = 4, 3.5

# Table header
products_header = FancyBboxPatch((products_x, products_y + products_height - 0.5),
                                  products_width, 0.5,
                                  boxstyle="round,pad=0.05",
                                  edgecolor='black', facecolor='#4472C4', linewidth=2)
ax.add_patch(products_header)

ax.text(products_x + products_width/2, products_y + products_height - 0.25,
        'products', fontsize=14, fontweight='bold', ha='center', va='center', color='white')

# Table body
products_body = FancyBboxPatch((products_x, products_y),
                                products_width, products_height - 0.5,
                                boxstyle="round,pad=0.05",
                                edgecolor='black', facecolor='#D6E4F5', linewidth=2)
ax.add_patch(products_body)

# Table fields
fields_products = [
    ('🔑 id', 'INTEGER', 'PK, AUTOINCREMENT'),
    ('name', 'TEXT', 'NOT NULL'),
    ('quantity', 'INTEGER', 'NOT NULL'),
    ('price', 'REAL', 'NOT NULL'),
    ('category', 'TEXT', 'nullable'),
    ('last_updated', 'TEXT', 'nullable'),
]

y_offset = products_y + products_height - 0.8
for field, dtype, constraint in fields_products:
    ax.text(products_x + 0.15, y_offset, field, fontsize=10, fontweight='bold', va='center')
    ax.text(products_x + 1.5, y_offset, dtype, fontsize=9, va='center', style='italic')
    ax.text(products_x + 2.5, y_offset, constraint, fontsize=8, va='center', color='green')
    y_offset -= 0.45

# Transactions Table
trans_x, trans_y = 8.5, 4
trans_width, trans_height = 4.5, 3.5

# Table header
trans_header = FancyBboxPatch((trans_x, trans_y + trans_height - 0.5),
                               trans_width, 0.5,
                               boxstyle="round,pad=0.05",
                               edgecolor='black', facecolor='#70AD47', linewidth=2)
ax.add_patch(trans_header)

ax.text(trans_x + trans_width/2, trans_y + trans_height - 0.25,
        'transactions', fontsize=14, fontweight='bold', ha='center', va='center', color='white')

# Table body
trans_body = FancyBboxPatch((trans_x, trans_y),
                             trans_width, trans_height - 0.5,
                             boxstyle="round,pad=0.05",
                             edgecolor='black', facecolor='#E2EFD9', linewidth=2)
ax.add_patch(trans_body)

# Table fields
fields_transactions = [
    ('🔑 id', 'INTEGER', 'PK, AUTOINCREMENT'),
    ('🔗 product_id', 'INTEGER', 'FK → products.id'),
    ('quantity_sold', 'INTEGER', 'NOT NULL'),
    ('total_amount', 'REAL', 'NOT NULL'),
    ('transaction_date', 'TEXT', 'NOT NULL'),
]

y_offset = trans_y + trans_height - 0.8
for field, dtype, constraint in fields_transactions:
    ax.text(trans_x + 0.15, y_offset, field, fontsize=10, fontweight='bold', va='center')
    ax.text(trans_x + 1.8, y_offset, dtype, fontsize=9, va='center', style='italic')
    ax.text(trans_x + 2.8, y_offset, constraint, fontsize=8, va='center', color='blue')
    y_offset -= 0.45

# Relationship arrow
arrow = FancyArrowPatch((products_x + products_width, products_y + products_height/2 + 0.5),
                        (trans_x, trans_y + trans_height/2 + 0.5),
                        arrowstyle='-|>', mutation_scale=30, linewidth=2.5,
                        color='#C55A11', linestyle='-')
ax.add_patch(arrow)

ax.text(7, 6.2, '1 : 0..*', fontsize=11, ha='center', fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#C55A11', linewidth=2))

# Legend/Notes Box
notes_x, notes_y = 1.5, 0.5
notes_width, notes_height = 11, 2.8

notes_box = FancyBboxPatch((notes_x, notes_y), notes_width, notes_height,
                           boxstyle="round,pad=0.1",
                           edgecolor='black', facecolor='#FFF9E6', linewidth=2)
ax.add_patch(notes_box)

ax.text(notes_x + notes_width/2, notes_y + notes_height - 0.3,
        'Database Information & Business Rules',
        fontsize=12, fontweight='bold', ha='center')

notes_text = [
    '📁 Database File: pharmacy.db (SQLite)',
    '📍 Location: Device application directory',
    '🔢 Schema Version: 1',
    '',
    '⚙️ Business Rules:',
    '   • Products table stores all inventory items with pricing and stock levels',
    '   • Transactions table logs all sales and automatically decreases product quantity',
    '   • Stock validation: Cannot sell more quantity than available',
    '   • Foreign key constraint enforced: product_id references products(id)',
    '   • Timestamps stored as TEXT in ISO 8601 format',
]

y_pos = notes_y + notes_height - 0.6
for line in notes_text:
    ax.text(notes_x + 0.2, y_pos, line, fontsize=9, va='top', family='monospace')
    y_pos -= 0.22

# Legend
legend_elements = [
    mlines.Line2D([], [], color='none', marker='s', markersize=10,
                  markerfacecolor='#4472C4', label='Products Table'),
    mlines.Line2D([], [], color='none', marker='s', markersize=10,
                  markerfacecolor='#70AD47', label='Transactions Table'),
    mlines.Line2D([], [], color='#C55A11', marker='>', markersize=8,
                  label='One-to-Many Relationship', linewidth=2),
]

ax.legend(handles=legend_elements, loc='upper right', fontsize=9,
          frameon=True, fancybox=True, shadow=True)

plt.tight_layout()
plt.savefig('pharmacy_database_uml.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✓ Database UML diagram created successfully!")
print("  File: pharmacy_database_uml.png")
