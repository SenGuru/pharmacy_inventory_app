import openpyxl

# Load the Excel file
wb = openpyxl.load_workbook('C:/Users/gsent/Desktop/flutterprojects/pharmacy_inventory_app/pharmacy_inventory_MASSIVE.xlsx')

print("Sheet names:", wb.sheetnames)
print("\n" + "="*60)

for sheet_name in wb.sheetnames:
    sheet = wb[sheet_name]
    print(f"\nSheet: {sheet_name}")
    print("-" * 60)

    # Get headers (first row)
    headers = []
    for cell in sheet[1]:
        if cell.value:
            headers.append(cell.value)

    print(f"Columns ({len(headers)}):")
    for i, header in enumerate(headers, 1):
        print(f"  {i}. {header}")

    # Count rows
    row_count = sheet.max_row - 1  # Subtract header row
    print(f"\nTotal rows: {row_count}")

    # Show sample data from first data row
    if sheet.max_row > 1:
        print("\nSample data (row 2):")
        for i, header in enumerate(headers, 1):
            cell_value = sheet.cell(row=2, column=i).value
            print(f"  {header}: {cell_value}")

print("\n" + "="*60)
