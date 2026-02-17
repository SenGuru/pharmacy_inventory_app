from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime, timedelta
import random

# Create a new workbook
wb = Workbook()

# Remove default sheet
if 'Sheet' in wb.sheetnames:
    wb.remove(wb['Sheet'])

# ==================== PRODUCTS SHEET ====================
ws_products = wb.create_sheet('Products', 0)

# Headers (no ID column - auto-generated on import)
products_headers = ['name', 'quantity', 'price', 'category', 'last_updated']
ws_products.append(products_headers)

# Style headers
header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
header_font = Font(bold=True, color='FFFFFF', size=12)
for cell in ws_products[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center')

# Sample products data - realistic Indian pharmacy products
products_data = [
    # Tablets
    ['Paracetamol 500mg', 850, 2.50, 'Tablet', '2025-10-10 08:00:00'],
    ['Paracetamol 650mg', 600, 3.00, 'Tablet', '2025-10-10 08:00:00'],
    ['Aspirin 75mg', 450, 5.50, 'Tablet', '2025-10-10 08:00:00'],
    ['Ibuprofen 400mg', 320, 8.00, 'Tablet', '2025-10-10 08:00:00'],
    ['Cetirizine 10mg', 500, 4.50, 'Tablet', '2025-10-10 08:00:00'],
    ['Metformin 500mg', 400, 6.00, 'Tablet', '2025-10-10 08:00:00'],
    ['Amlodipine 5mg', 280, 9.00, 'Tablet', '2025-10-10 08:00:00'],
    ['Omeprazole 20mg', 350, 7.50, 'Tablet', '2025-10-10 08:00:00'],
    ['Losartan 50mg', 220, 12.00, 'Tablet', '2025-10-10 08:00:00'],
    ['Atorvastatin 10mg', 180, 15.00, 'Tablet', '2025-10-10 08:00:00'],
    ['Vitamin D3 60000 IU', 200, 28.00, 'Tablet', '2025-10-10 08:00:00'],
    ['Vitamin C 1000mg', 650, 8.50, 'Tablet', '2025-10-10 08:00:00'],
    ['Calcium + Vitamin D', 300, 18.00, 'Tablet', '2025-10-10 08:00:00'],

    # Capsules
    ['Amoxicillin 500mg', 250, 12.00, 'Capsule', '2025-10-10 08:00:00'],
    ['Azithromycin 500mg', 180, 25.00, 'Capsule', '2025-10-10 08:00:00'],
    ['Pantoprazole 40mg', 320, 11.50, 'Capsule', '2025-10-10 08:00:00'],
    ['Vitamin E 400 IU', 200, 15.00, 'Capsule', '2025-10-10 08:00:00'],
    ['Omega-3 Fatty Acid', 150, 32.00, 'Capsule', '2025-10-10 08:00:00'],

    # Syrups
    ['Cough Syrup 100ml', 120, 95.00, 'Syrup', '2025-10-10 08:00:00'],
    ['Paracetamol Syrup 60ml', 180, 45.00, 'Syrup', '2025-10-10 08:00:00'],
    ['Multivitamin Syrup 200ml', 90, 125.00, 'Syrup', '2025-10-10 08:00:00'],
    ['Antacid Syrup 200ml', 100, 88.00, 'Syrup', '2025-10-10 08:00:00'],

    # Injections
    ['Insulin Injection 10ml', 45, 380.00, 'Injection', '2025-10-10 08:00:00'],
    ['Vitamin B12 Injection 1ml', 150, 28.00, 'Injection', '2025-10-10 08:00:00'],
    ['Diclofenac Injection 3ml', 80, 15.00, 'Injection', '2025-10-10 08:00:00'],

    # Ointments & Creams
    ['Antiseptic Cream 30g', 200, 65.00, 'Ointment', '2025-10-10 08:00:00'],
    ['Betnovate-N Cream 20g', 150, 98.00, 'Ointment', '2025-10-10 08:00:00'],
    ['Pain Relief Gel 30g', 180, 85.00, 'Ointment', '2025-10-10 08:00:00'],
    ['Antifungal Cream 15g', 120, 75.00, 'Ointment', '2025-10-10 08:00:00'],

    # Supplies
    ['Bandage Roll 5cm x 4m', 300, 18.00, 'Supplies', '2025-10-10 08:00:00'],
    ['Gauze Pads (Pack of 10)', 250, 35.00, 'Supplies', '2025-10-10 08:00:00'],
    ['Cotton Balls 100g', 400, 28.00, 'Supplies', '2025-10-10 08:00:00'],
    ['Surgical Mask (Pack of 10)', 500, 45.00, 'Supplies', '2025-10-10 08:00:00'],
    ['Hand Sanitizer 500ml', 200, 120.00, 'Supplies', '2025-10-10 08:00:00'],
    ['Alcohol Swabs (Pack of 100)', 180, 85.00, 'Supplies', '2025-10-10 08:00:00'],

    # Equipment
    ['Digital Thermometer', 60, 185.00, 'Equipment', '2025-10-10 08:00:00'],
    ['Blood Pressure Monitor', 25, 1850.00, 'Equipment', '2025-10-10 08:00:00'],
    ['Glucometer with Strips', 40, 950.00, 'Equipment', '2025-10-10 08:00:00'],
    ['Pulse Oximeter', 35, 1200.00, 'Equipment', '2025-10-10 08:00:00'],
    ['Nebulizer Machine', 15, 2800.00, 'Equipment', '2025-10-10 08:00:00'],
]

# Add products data
for row in products_data:
    ws_products.append(row)

# Format columns (A=name, B=quantity, C=price, D=category, E=last_updated)
ws_products.column_dimensions['A'].width = 35
ws_products.column_dimensions['B'].width = 12
ws_products.column_dimensions['C'].width = 12
ws_products.column_dimensions['D'].width = 15
ws_products.column_dimensions['E'].width = 22

# Center align numeric columns
for row in range(2, len(products_data) + 2):
    ws_products[f'B{row}'].alignment = Alignment(horizontal='center')
    ws_products[f'C{row}'].alignment = Alignment(horizontal='right')
    ws_products[f'D{row}'].alignment = Alignment(horizontal='center')

# Add borders
thin_border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

for row in ws_products.iter_rows(min_row=1, max_row=len(products_data) + 1, min_col=1, max_col=5):
    for cell in row:
        cell.border = thin_border

# ==================== TRANSACTIONS SHEET ====================
ws_transactions = wb.create_sheet('Transactions', 1)

# Headers (no ID column - auto-generated on import)
transactions_headers = ['product_id', 'quantity_sold', 'total_amount', 'transaction_date']
ws_transactions.append(transactions_headers)

# Style headers
for cell in ws_transactions[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center')

# Generate realistic transactions (last 15 days)
transactions_data = []
base_date = datetime(2025, 10, 1, 9, 0, 0)

# Define transaction patterns (product_id references will be 1-40 after import)
transaction_patterns = [
    # (product_index in products_data list, average_qty_range, frequency_weight)
    (0, (5, 30), 10),   # Paracetamol 500mg - very common
    (1, (5, 20), 8),    # Paracetamol 650mg
    (4, (3, 15), 7),    # Cetirizine - common
    (13, (2, 10), 6),   # Amoxicillin
    (18, (1, 5), 5),    # Cough syrup
    (11, (10, 40), 8),  # Vitamin C
    (3, (3, 15), 5),    # Ibuprofen
    (25, (2, 10), 6),   # Antiseptic cream
    (29, (5, 20), 7),   # Bandage rolls
    (31, (3, 15), 6),   # Cotton balls
    (7, (2, 12), 5),    # Omeprazole
    (19, (1, 5), 4),    # Paracetamol syrup
    (32, (10, 50), 8),  # Surgical masks
    (36, (1, 3), 3),    # Digital thermometer
    (26, (1, 8), 4),    # Betnovate cream
    (12, (2, 10), 5),   # Calcium + Vit D
    (15, (2, 8), 4),    # Pantoprazole
    (33, (2, 10), 5),   # Hand sanitizer
    (5, (2, 10), 4),    # Metformin
    (21, (1, 4), 3),    # Antacid syrup
]

# Generate ~60 transactions over 15 days
for day in range(15):
    num_transactions = random.randint(3, 6)  # 3-6 transactions per day
    for _ in range(num_transactions):
        # Select product based on weighted probability
        pattern = random.choices(transaction_patterns, weights=[p[2] for p in transaction_patterns])[0]
        product_idx = pattern[0]
        qty_min, qty_max = pattern[1]

        product = products_data[product_idx]
        product_id = product_idx + 1  # Will be 1-based after import
        quantity_sold = random.randint(qty_min, qty_max)
        price = product[2]  # Price is at index 2 now (name, quantity, price, category, last_updated)
        total_amount = round(quantity_sold * price, 2)

        # Random time during business hours (9 AM - 8 PM)
        hour = random.randint(9, 20)
        minute = random.randint(0, 59)
        trans_date = base_date + timedelta(days=day, hours=hour-9, minutes=minute)

        transactions_data.append([
            product_id,
            quantity_sold,
            total_amount,
            trans_date.strftime('%Y-%m-%d %H:%M:%S'),
        ])

# Sort by date (transaction_date is now at index 3)
transactions_data.sort(key=lambda x: x[3])

# Add transactions data
for row in transactions_data:
    ws_transactions.append(row)

# Format columns (A=product_id, B=quantity_sold, C=total_amount, D=transaction_date)
ws_transactions.column_dimensions['A'].width = 12
ws_transactions.column_dimensions['B'].width = 15
ws_transactions.column_dimensions['C'].width = 15
ws_transactions.column_dimensions['D'].width = 22

# Center align and format
for row in range(2, len(transactions_data) + 2):
    ws_transactions[f'A{row}'].alignment = Alignment(horizontal='center')
    ws_transactions[f'B{row}'].alignment = Alignment(horizontal='center')
    ws_transactions[f'C{row}'].alignment = Alignment(horizontal='right')
    ws_transactions[f'D{row}'].alignment = Alignment(horizontal='center')

# Add borders
for row in ws_transactions.iter_rows(min_row=1, max_row=len(transactions_data) + 1, min_col=1, max_col=4):
    for cell in row:
        cell.border = thin_border

# ==================== INSTRUCTIONS SHEET ====================
ws_instructions = wb.create_sheet('Instructions', 2)

instructions = [
    ['PHARMACY INVENTORY DATA - IMPORT INSTRUCTIONS'],
    [''],
    ['This Excel file contains sample pharmacy data ready for import.'],
    [''],
    ['SHEETS INCLUDED:'],
    ['1. Products - Contains 40 sample pharmacy products'],
    ['2. Transactions - Contains ~60 sample transactions from Oct 1-15, 2025'],
    ['3. Instructions - This sheet'],
    [''],
    ['HOW TO USE:'],
    [''],
    ['FOR GOOGLE SHEETS:'],
    ['- Upload this file to Google Drive'],
    ['- Open with Google Sheets'],
    ['- Use the "Products" and "Transactions" sheets for import'],
    [''],
    ['IMPORT NOTES:'],
    ['- No ID column - IDs will auto-generate on import'],
    ['- If importing to a fresh database, import Products FIRST, then Transactions'],
    ['- The product_id in Transactions must match existing product ids (will be 1-40 for this data)'],
    ['- All records are imported as NEW entries (no updates)'],
    [''],
    ['DATA VALIDATION:'],
    ['- Products: name (required), quantity (≥0), price (>0)'],
    ['- Transactions: product_id (must exist), quantity_sold (>0), total_amount (>0)'],
    ['- All dates are in format: YYYY-MM-DD HH:MM:SS'],
    [''],
    ['CATEGORIES INCLUDED:'],
    ['- Tablet, Capsule, Syrup, Injection, Ointment, Supplies, Equipment'],
    [''],
    ['TRANSACTIONS SUMMARY:'],
    [f'- Total Transactions: {len(transactions_data)}'],
    [f'- Date Range: {transactions_data[0][3]} to {transactions_data[-1][3]}'],
    [f'- Total Revenue: Rs.{sum([t[2] for t in transactions_data]):.2f}'],
    [''],
    ['NOTE: This is sample data for testing. Adjust quantities and prices as needed.'],
]

for row in instructions:
    ws_instructions.append(row)

# Style instructions
ws_instructions['A1'].font = Font(bold=True, size=14, color='4472C4')
ws_instructions.column_dimensions['A'].width = 80

for row_idx in [5, 10, 12, 18, 24, 29]:
    ws_instructions[f'A{row_idx}'].font = Font(bold=True, size=11)

# Save the workbook
filename = 'pharmacy_inventory_data.xlsx'
wb.save(filename)
print(f'Excel file created successfully: {filename}')
print(f'Total Products: {len(products_data)}')
print(f'Total Transactions: {len(transactions_data)}')
print(f'Total Revenue in sample data: Rs.{sum([t[2] for t in transactions_data]):.2f}')
print('\nFile is ready to be imported to Google Sheets!')
