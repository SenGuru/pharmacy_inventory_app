from openpyxl import load_workbook

# Read the existing Excel file
wb = load_workbook('pharmacy_inventory_data.xlsx')

print("=== SHEET NAMES ===")
print(wb.sheetnames)

# Products sheet
if 'Products' in wb.sheetnames:
    ws_products = wb['Products']
    print("\n=== PRODUCTS SHEET ===")
    print(f"Max row: {ws_products.max_row}")
    print(f"Max column: {ws_products.max_column}")

    # Print headers
    headers = [cell.value for cell in ws_products[1]]
    print(f"Headers: {headers}")

    # Print first 10 rows
    print("\nFirst 10 products:")
    for row in range(1, min(11, ws_products.max_row + 1)):
        row_data = [cell.value for cell in ws_products[row]]
        print(f"Row {row}: {row_data}")

# Transactions sheet
if 'Transactions' in wb.sheetnames:
    ws_trans = wb['Transactions']
    print("\n\n=== TRANSACTIONS SHEET ===")
    print(f"Max row: {ws_trans.max_row}")
    print(f"Max column: {ws_trans.max_column}")

    # Print headers
    headers = [cell.value for cell in ws_trans[1]]
    print(f"Headers: {headers}")

    # Print first 10 rows
    print("\nFirst 10 transactions:")
    for row in range(1, min(11, ws_trans.max_row + 1)):
        row_data = [cell.value for cell in ws_trans[row]]
        print(f"Row {row}: {row_data}")
