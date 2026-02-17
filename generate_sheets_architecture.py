import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import matplotlib.lines as mlines

def create_sheets_architecture_diagram():
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Title
    ax.text(7, 9.5, 'Google Sheets Database Architecture',
            fontsize=18, fontweight='bold', ha='center')

    # Flutter App Box
    app_box = FancyBboxPatch((0.5, 6), 3, 2.5,
                             boxstyle="round,pad=0.1",
                             edgecolor='#2196F3', facecolor='#E3F2FD', linewidth=3)
    ax.add_patch(app_box)
    ax.text(2, 8.2, 'Flutter Mobile App', fontsize=12, fontweight='bold', ha='center')
    ax.text(2, 7.8, 'Pharmacy Inventory', fontsize=10, ha='center', style='italic')

    # App components
    components = [
        'Pin Setup/Lock Screens',
        'Home Screen',
        'Product Management',
        'Transaction Processing',
        'History & Reports'
    ]
    y_start = 7.3
    for i, comp in enumerate(components):
        ax.text(2, y_start - i*0.3, f'- {comp}', fontsize=8, ha='center')

    # Sheets Service Box
    service_box = FancyBboxPatch((4.5, 6), 3, 2.5,
                                 boxstyle="round,pad=0.1",
                                 edgecolor='#4CAF50', facecolor='#E8F5E9', linewidth=3)
    ax.add_patch(service_box)
    ax.text(6, 8.2, 'SheetsService', fontsize=12, fontweight='bold', ha='center')
    ax.text(6, 7.8, 'API Integration Layer', fontsize=9, ha='center', style='italic')

    # Service methods
    methods = [
        'initializeSheets()',
        'insertProduct()',
        'updateProduct()',
        'deleteProduct()',
        'getAllProducts()',
        'insertTransaction()',
        'getAllTransactions()'
    ]
    y_start = 7.4
    for i, method in enumerate(methods):
        ax.text(6, y_start - i*0.25, method, fontsize=7, ha='center', family='monospace')

    # Arrow from App to Service
    arrow1 = FancyArrowPatch((3.5, 7.2), (4.5, 7.2),
                            arrowstyle='->', mutation_scale=30,
                            linewidth=2, color='#FF9800')
    ax.add_patch(arrow1)
    ax.text(4, 7.5, 'API Calls', fontsize=8, ha='center', color='#FF9800', fontweight='bold')

    # Google Cloud Box
    cloud_box = FancyBboxPatch((8.5, 6), 3, 2.5,
                               boxstyle="round,pad=0.1",
                               edgecolor='#FF9800', facecolor='#FFF3E0', linewidth=3)
    ax.add_patch(cloud_box)
    ax.text(10, 8.2, 'Google Cloud', fontsize=12, fontweight='bold', ha='center')
    ax.text(10, 7.8, 'Authentication', fontsize=9, ha='center', style='italic')

    # Cloud components
    ax.text(10, 7.4, 'Service Account:', fontsize=8, ha='center', fontweight='bold')
    ax.text(10, 7.1, 'pharmacy-app@', fontsize=7, ha='center', family='monospace')
    ax.text(10, 6.85, 'ibcsia-477017', fontsize=7, ha='center', family='monospace')
    ax.text(10, 6.5, 'Credentials: JSON Key', fontsize=7, ha='center')
    ax.text(10, 6.25, 'Scope: Spreadsheets', fontsize=7, ha='center')

    # Arrow from Service to Cloud
    arrow2 = FancyArrowPatch((7.5, 7.2), (8.5, 7.2),
                            arrowstyle='<->', mutation_scale=30,
                            linewidth=2, color='#9C27B0')
    ax.add_patch(arrow2)
    ax.text(8, 7.5, 'OAuth 2.0', fontsize=8, ha='center', color='#9C27B0', fontweight='bold')

    # Google Sheets Database Box
    sheets_box = FancyBboxPatch((1, 2.5), 5, 3,
                                boxstyle="round,pad=0.15",
                                edgecolor='#0F9D58', facecolor='#D5F5E3', linewidth=3)
    ax.add_patch(sheets_box)
    ax.text(3.5, 5.2, 'Google Sheets Database', fontsize=13, fontweight='bold', ha='center')
    ax.text(3.5, 4.9, 'Spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM',
            fontsize=6, ha='center', family='monospace')

    # Products Sheet
    prod_sheet = FancyBboxPatch((1.3, 3.5), 2, 1.2,
                                boxstyle="round,pad=0.05",
                                edgecolor='#2196F3', facecolor='white', linewidth=2)
    ax.add_patch(prod_sheet)
    ax.text(2.3, 4.5, 'Products Sheet', fontsize=9, fontweight='bold', ha='center')
    ax.text(2.3, 4.2, 'Columns:', fontsize=7, ha='center', style='italic')
    product_cols = ['id', 'name', 'category', 'price', 'quantity', 'date_added']
    for i, col in enumerate(product_cols):
        ax.text(2.3, 3.95 - i*0.12, col, fontsize=6, ha='center', family='monospace')

    # Transactions Sheet
    trans_sheet = FancyBboxPatch((3.7, 3.5), 2, 1.2,
                                 boxstyle="round,pad=0.05",
                                 edgecolor='#FF5722', facecolor='white', linewidth=2)
    ax.add_patch(trans_sheet)
    ax.text(4.7, 4.5, 'Transactions Sheet', fontsize=9, fontweight='bold', ha='center')
    ax.text(4.7, 4.2, 'Columns:', fontsize=7, ha='center', style='italic')
    trans_cols = ['id', 'product_id', 'quantity', 'total_price', 'timestamp']
    for i, col in enumerate(trans_cols):
        ax.text(4.7, 3.95 - i*0.15, col, fontsize=6, ha='center', family='monospace')

    # Arrow from Cloud to Sheets
    arrow3 = FancyArrowPatch((10, 6), (3.5, 5.5),
                            arrowstyle='<->', mutation_scale=30,
                            linewidth=2.5, color='#0F9D58',
                            connectionstyle="arc3,rad=.3")
    ax.add_patch(arrow3)
    ax.text(7, 5.5, 'Sheets API v4', fontsize=9, ha='center',
            color='#0F9D58', fontweight='bold')

    # Local Storage Box
    local_box = FancyBboxPatch((8, 2.5), 5, 1.5,
                               boxstyle="round,pad=0.1",
                               edgecolor='#9C27B0', facecolor='#F3E5F5', linewidth=2)
    ax.add_patch(local_box)
    ax.text(10.5, 3.8, 'Local Storage', fontsize=11, fontweight='bold', ha='center')
    ax.text(10.5, 3.5, 'shared_preferences package', fontsize=8, ha='center', style='italic')
    ax.text(10.5, 3.2, 'Stores:', fontsize=8, ha='center')
    ax.text(10.5, 2.95, '- User PIN (4-digit)', fontsize=7, ha='center')
    ax.text(10.5, 2.75, '- App preferences', fontsize=7, ha='center')

    # Arrow from App to Local Storage
    arrow4 = FancyArrowPatch((2, 6), (10.5, 4),
                            arrowstyle='<->', mutation_scale=25,
                            linewidth=2, color='#9C27B0',
                            connectionstyle="arc3,rad=-.3")
    ax.add_patch(arrow4)
    ax.text(6.5, 4.5, 'PIN Storage', fontsize=8, ha='center',
            color='#9C27B0', fontweight='bold')

    # Data Flow Legend
    legend_box = FancyBboxPatch((0.5, 0.2), 6, 1.8,
                                boxstyle="round,pad=0.1",
                                edgecolor='gray', facecolor='#FAFAFA', linewidth=2)
    ax.add_patch(legend_box)
    ax.text(3.5, 1.85, 'Data Flow & Features', fontsize=10, fontweight='bold', ha='center')

    features = [
        '1. First Launch: User creates 4-digit PIN (stored locally)',
        '2. App Reopen: PIN validation required to unlock',
        '3. All product/transaction data stored in Google Sheets',
        '4. Real-time sync: Read/Write operations via Sheets API',
        '5. 851 products, 2000 transactions with random timestamps',
        '6. No local SQLite database - fully cloud-based'
    ]
    y_pos = 1.6
    for feature in features:
        ax.text(0.7, y_pos, feature, fontsize=7, va='top')
        y_pos -= 0.22

    # Security Note
    security_box = FancyBboxPatch((7, 0.2), 6.5, 1.8,
                                  boxstyle="round,pad=0.1",
                                  edgecolor='#F44336', facecolor='#FFEBEE', linewidth=2)
    ax.add_patch(security_box)
    ax.text(10.25, 1.85, 'Security & Authentication', fontsize=10, fontweight='bold', ha='center')

    security_items = [
        'Google Cloud Security:',
        '  - Service account with restricted access',
        '  - OAuth 2.0 token-based authentication',
        '  - Spreadsheet shared only with service account',
        '',
        'Local Security:',
        '  - 4-digit PIN required on every app launch',
        '  - PIN stored using shared_preferences (encrypted)',
        '  - Unlimited retry attempts with error feedback'
    ]
    y_pos = 1.65
    for item in security_items:
        if item.startswith('  '):
            ax.text(7.3, y_pos, item, fontsize=6.5, va='top', family='sans-serif')
        else:
            ax.text(7.2, y_pos, item, fontsize=7, va='top', fontweight='bold' if item.endswith(':') else 'normal')
        y_pos -= 0.18

    plt.tight_layout()
    plt.savefig('google_sheets_architecture.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: google_sheets_architecture.png")
    plt.close()

if __name__ == '__main__':
    print("Generating Google Sheets architecture diagram...")
    create_sheets_architecture_diagram()
    print("\nDiagram generated successfully!")
