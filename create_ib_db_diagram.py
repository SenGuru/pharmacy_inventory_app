import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

fig, ax = plt.subplots(figsize=(14, 10))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')

# Title
ax.text(7, 9.5, 'Pharmacy Inventory Database Schema',
        fontsize=20, fontweight='bold', ha='center')
ax.text(7, 9.1, 'Entity Relationship Diagram',
        fontsize=12, ha='center', style='italic', color='gray')

# Products Table
products_x, products_y = 1.5, 4.5
products_width, products_height = 4.5, 3.2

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
    ('id', 'INTEGER', 'Primary Key'),
    ('name', 'TEXT', 'NOT NULL'),
    ('quantity', 'INTEGER', 'NOT NULL'),
    ('price', 'REAL', 'NOT NULL'),
    ('category', 'TEXT', ''),
    ('last_updated', 'TEXT', ''),
]

y_offset = products_y + products_height - 0.8
for field, dtype, constraint in fields_products:
    ax.text(products_x + 0.15, y_offset, field, fontsize=11, fontweight='bold', va='center')
    ax.text(products_x + 1.5, y_offset, dtype, fontsize=10, va='center', style='italic', color='#1F4E78')
    if constraint:
        ax.text(products_x + 2.7, y_offset, constraint, fontsize=9, va='center', color='#C55A11')
    y_offset -= 0.42

# Transactions Table
trans_x, trans_y = 8, 4.5
trans_width, trans_height = 5, 3.2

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
    ('id', 'INTEGER', 'Primary Key'),
    ('product_id', 'INTEGER', 'Foreign Key'),
    ('quantity_sold', 'INTEGER', 'NOT NULL'),
    ('total_amount', 'REAL', 'NOT NULL'),
    ('transaction_date', 'TEXT', 'NOT NULL'),
]

y_offset = trans_y + trans_height - 0.8
for field, dtype, constraint in fields_transactions:
    ax.text(trans_x + 0.15, y_offset, field, fontsize=11, fontweight='bold', va='center')
    ax.text(trans_x + 2.0, y_offset, dtype, fontsize=10, va='center', style='italic', color='#1F4E78')
    if constraint:
        ax.text(trans_x + 3.3, y_offset, constraint, fontsize=9, va='center', color='#C55A11')
    y_offset -= 0.42

# Relationship arrow
arrow = FancyArrowPatch((products_x + products_width, products_y + products_height/2),
                        (trans_x, trans_y + trans_height/2),
                        arrowstyle='-|>', mutation_scale=30, linewidth=3,
                        color='#C55A11', linestyle='-')
ax.add_patch(arrow)

# Relationship label
ax.text(6.75, 6.5, 'One product can have', fontsize=10, ha='center', fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='#C55A11', linewidth=2))
ax.text(6.75, 6.1, 'many transactions', fontsize=10, ha='center', fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='#C55A11', linewidth=2))

# Business Rules Box
notes_x, notes_y = 1.5, 0.5
notes_width, notes_height = 11, 3

notes_box = FancyBboxPatch((notes_x, notes_y), notes_width, notes_height,
                           boxstyle="round,pad=0.1",
                           edgecolor='black', facecolor='#FFF9E6', linewidth=2)
ax.add_patch(notes_box)

ax.text(notes_x + notes_width/2, notes_y + notes_height - 0.35,
        'Database Business Rules',
        fontsize=13, fontweight='bold', ha='center')

notes_text = [
    'Entity Descriptions:',
    '  * products table: Stores all pharmacy inventory items including name, stock quantity,',
    '    price, and category information',
    '  * transactions table: Records all sales transactions with quantity sold and total amount',
    '',
    'Relationships:',
    '  * One-to-Many: One product can appear in zero or multiple transactions',
    '  * Foreign Key Constraint: product_id in transactions references id in products',
    '',
    'Data Integrity Rules:',
    '  * Primary keys automatically increment to ensure unique identification',
    '  * Transactions automatically decrease product quantity when inserted',
    '  * Stock validation prevents selling more quantity than available',
    '  * All timestamps stored in ISO 8601 text format',
]

y_pos = notes_y + notes_height - 0.65
for line in notes_text:
    ax.text(notes_x + 0.2, y_pos, line, fontsize=9, va='top', family='monospace')
    y_pos -= 0.19

# Legend
legend_elements = [
    mlines.Line2D([], [], color='none', marker='s', markersize=10,
                  markerfacecolor='#4472C4', label='products (Entity)'),
    mlines.Line2D([], [], color='none', marker='s', markersize=10,
                  markerfacecolor='#70AD47', label='transactions (Entity)'),
    mlines.Line2D([], [], color='#C55A11', marker='>', markersize=8,
                  label='One-to-Many Relationship', linewidth=2.5),
]

ax.legend(handles=legend_elements, loc='upper right', fontsize=10,
          frameon=True, fancybox=True, shadow=True)

plt.tight_layout()
plt.savefig('pharmacy_database_uml_ib.png', dpi=300, bbox_inches='tight', facecolor='white')
print("Database UML diagram created successfully!")
print("File: pharmacy_database_uml_ib.png")
