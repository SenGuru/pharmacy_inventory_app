import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

def create_sheets_uml_diagram():
    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Title
    ax.text(6, 9.5, 'Database Structure - Google Sheets',
            fontsize=18, fontweight='bold', ha='center')
    ax.text(6, 9.1, 'Entity Relationship Diagram',
            fontsize=12, ha='center', style='italic', color='gray')

    # Products Table/Sheet
    products_box = FancyBboxPatch((0.5, 4.5), 4.5, 4,
                                  boxstyle="round,pad=0.05",
                                  edgecolor='#2196F3', facecolor='#E3F2FD', linewidth=3)
    ax.add_patch(products_box)

    # Products header
    products_header = FancyBboxPatch((0.5, 8), 4.5, 0.5,
                                     boxstyle="round,pad=0.02",
                                     edgecolor='#2196F3', facecolor='#2196F3', linewidth=2)
    ax.add_patch(products_header)
    ax.text(2.75, 8.25, 'Products Sheet', fontsize=14, fontweight='bold',
            ha='center', va='center', color='white')

    # Products fields
    fields = [
        ('id', 'INTEGER', 'Primary Key, Auto-increment'),
        ('name', 'TEXT', 'Product name (e.g., "Paracetamol 500mg")'),
        ('category', 'TEXT', 'Product category (e.g., "Tablets-Pain Relief")'),
        ('price', 'REAL', 'Price in rupees (e.g., 25.50)'),
        ('quantity', 'INTEGER', 'Stock quantity (e.g., 150)'),
        ('date_added', 'TEXT', 'Timestamp of product creation')
    ]

    y_pos = 7.6
    for field_name, field_type, description in fields:
        # Field name (bold)
        if field_name == 'id':
            ax.text(0.7, y_pos, f'{field_name}', fontsize=9, fontweight='bold',
                   family='monospace', color='#D32F2F')
            ax.text(1.2, y_pos, '[PK]', fontsize=7, color='#D32F2F', fontweight='bold')
        else:
            ax.text(0.7, y_pos, f'{field_name}', fontsize=9, fontweight='bold',
                   family='monospace')

        # Field type
        ax.text(2, y_pos, f'{field_type}', fontsize=8, style='italic',
               color='#1976D2', family='monospace')

        # Description
        ax.text(3.3, y_pos, f'{description}', fontsize=7, color='gray')

        y_pos -= 0.5

    # Transactions Table/Sheet
    transactions_box = FancyBboxPatch((6.5, 5), 5, 3.5,
                                      boxstyle="round,pad=0.05",
                                      edgecolor='#FF5722', facecolor='#FBE9E7', linewidth=3)
    ax.add_patch(transactions_box)

    # Transactions header
    transactions_header = FancyBboxPatch((6.5, 8), 5, 0.5,
                                         boxstyle="round,pad=0.02",
                                         edgecolor='#FF5722', facecolor='#FF5722', linewidth=2)
    ax.add_patch(transactions_header)
    ax.text(9, 8.25, 'Transactions Sheet', fontsize=14, fontweight='bold',
            ha='center', va='center', color='white')

    # Transactions fields
    trans_fields = [
        ('id', 'INTEGER', 'Primary Key, Auto-increment'),
        ('product_id', 'INTEGER', 'Foreign Key -> Products.id'),
        ('quantity', 'INTEGER', 'Quantity sold (e.g., 2)'),
        ('total_price', 'REAL', 'Total sale price (quantity * price)'),
        ('timestamp', 'TEXT', 'Date & time of transaction')
    ]

    y_pos = 7.6
    for field_name, field_type, description in trans_fields:
        # Field name (bold)
        if field_name == 'id':
            ax.text(6.7, y_pos, f'{field_name}', fontsize=9, fontweight='bold',
                   family='monospace', color='#D32F2F')
            ax.text(7.2, y_pos, '[PK]', fontsize=7, color='#D32F2F', fontweight='bold')
        elif field_name == 'product_id':
            ax.text(6.7, y_pos, f'{field_name}', fontsize=9, fontweight='bold',
                   family='monospace', color='#FF9800')
            ax.text(7.9, y_pos, '[FK]', fontsize=7, color='#FF9800', fontweight='bold')
        else:
            ax.text(6.7, y_pos, f'{field_name}', fontsize=9, fontweight='bold',
                   family='monospace')

        # Field type
        ax.text(8.3, y_pos, f'{field_type}', fontsize=8, style='italic',
               color='#D84315', family='monospace')

        # Description (wrap text for foreign key)
        if 'Foreign Key' in description:
            ax.text(9.8, y_pos, description, fontsize=7, color='gray')
        else:
            ax.text(9.8, y_pos, f'{description}', fontsize=7, color='gray')

        y_pos -= 0.5

    # Relationship arrow
    arrow = FancyArrowPatch((5, 6.5), (6.5, 6.5),
                           arrowstyle='->', mutation_scale=30,
                           linewidth=3, color='#FF9800')
    ax.add_patch(arrow)

    # Relationship label
    relationship_box = FancyBboxPatch((5.2, 6.2), 1.1, 0.5,
                                      boxstyle="round,pad=0.05",
                                      edgecolor='#FF9800', facecolor='white', linewidth=2)
    ax.add_patch(relationship_box)
    ax.text(5.75, 6.55, '1', fontsize=12, fontweight='bold', ha='center', color='#FF9800')
    ax.text(5.75, 6.3, 'Many', fontsize=9, ha='center', color='#FF9800')

    # Relationship description
    ax.text(5.75, 7, 'One product can have', fontsize=8, ha='center', color='#FF9800')
    ax.text(5.75, 6.75, 'many transactions', fontsize=8, ha='center', color='#FF9800')

    # Storage Location Info Box
    storage_box = FancyBboxPatch((0.5, 2.5), 11, 1.5,
                                 boxstyle="round,pad=0.1",
                                 edgecolor='#4CAF50', facecolor='#E8F5E9', linewidth=2)
    ax.add_patch(storage_box)
    ax.text(6, 3.8, 'Data Storage Location', fontsize=12, fontweight='bold', ha='center')

    storage_info = [
        'Platform: Google Sheets (Cloud-based)',
        'Spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM',
        'Access: Service account (pharmacy-app@ibcsia-477017.iam.gserviceaccount.com)',
        'API: Google Sheets API v4 via gsheets package (version 0.5.0)',
        'Authentication: OAuth 2.0 with JSON service account credentials'
    ]

    y_pos = 3.45
    for info in storage_info:
        if ':' in info:
            parts = info.split(':', 1)
            ax.text(0.7, y_pos, parts[0] + ':', fontsize=8, fontweight='bold')
            ax.text(0.7 + len(parts[0])*0.08, y_pos, parts[1], fontsize=8)
        else:
            ax.text(0.7, y_pos, info, fontsize=8)
        y_pos -= 0.25

    # Key Legend
    legend_box = FancyBboxPatch((0.5, 0.3), 5, 1.7,
                                boxstyle="round,pad=0.1",
                                edgecolor='gray', facecolor='#FAFAFA', linewidth=2)
    ax.add_patch(legend_box)
    ax.text(3, 1.85, 'Key', fontsize=11, fontweight='bold', ha='center')

    legend_items = [
        ('[PK] Primary Key', '#D32F2F', 'Unique identifier for each row'),
        ('[FK] Foreign Key', '#FF9800', 'References Primary Key in another sheet'),
        ('INTEGER', '#1976D2', 'Whole numbers (e.g., 1, 2, 100)'),
        ('TEXT', '#1976D2', 'String values (e.g., "Aspirin")'),
        ('REAL', '#1976D2', 'Decimal numbers (e.g., 25.50)')
    ]

    y_pos = 1.55
    for label, color, description in legend_items:
        ax.text(0.7, y_pos, label, fontsize=8, fontweight='bold', color=color)
        ax.text(2.2, y_pos, '-', fontsize=8)
        ax.text(2.4, y_pos, description, fontsize=8, color='gray')
        y_pos -= 0.25

    # Data Statistics Box
    stats_box = FancyBboxPatch((6, 0.3), 5.5, 1.7,
                               boxstyle="round,pad=0.1",
                               edgecolor='#9C27B0', facecolor='#F3E5F5', linewidth=2)
    ax.add_patch(stats_box)
    ax.text(8.75, 1.85, 'Current Database Statistics', fontsize=11, fontweight='bold', ha='center')

    stats = [
        'Total Products: 851 items',
        'Product Categories: 30+ categories',
        'Total Transactions: 2,000 transactions',
        'Date Range: Last 60 days (random timestamps)',
        'Storage: Cloud-based, real-time sync'
    ]

    y_pos = 1.55
    for stat in stats:
        ax.text(6.3, y_pos, stat, fontsize=8)
        y_pos -= 0.25

    plt.tight_layout()
    plt.savefig('google_sheets_database_uml.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: google_sheets_database_uml.png")
    plt.close()

if __name__ == '__main__':
    print("Generating Google Sheets database UML diagram...")
    create_sheets_uml_diagram()
    print("\nUML diagram generated successfully!")
