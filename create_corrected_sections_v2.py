from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# ============================================================================
# SECTION 1: INPUT DATA (Page 8)
# ============================================================================
doc.add_heading('Input Data', level=2)
doc.add_paragraph('Replace the table on page 8 with this:')

table1 = doc.add_table(rows=4, cols=2)
table1.style = 'Medium Shading 1 Accent 1'

# Header row
header = table1.rows[0].cells
header[0].text = 'Data'
header[1].text = 'Comment / Example / Location'

# Row 1: Data 1 Add Product
r1_col1 = table1.rows[1].cells[0]
r1_col2 = table1.rows[1].cells[1]

r1_col1.text = 'Data 1 Add Product\n\nUser enters product name, category, quantity, price.'

r1_col2.text = '''Comment: All fields required except category. If duplicate name or invalid values, error shown.

Example: Name: Paracetamol, Category: Pain Relief, Qty: 150, Price: Rs 25.50

Location: Google Sheets cloud database - Products sheet (Spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM)'''

# Row 2: Data 2 Process Transaction
r2_col1 = table1.rows[2].cells[0]
r2_col2 = table1.rows[2].cells[1]

r2_col1.text = 'Data 2 Process Transaction\n\nUser selects product from dropdown and enters quantity to sell.'

r2_col2.text = '''Comment: System validates stock availability. If quantity > stock, error dialog shown.

Example: Product: Paracetamol, Qty: 10 → Total: Rs 255.00. Inventory reduced to 140.

Location: INSERT into Google Sheets Transactions sheet, UPDATE Products sheet via API'''

# Row 3: Data 3 Search Products
r3_col1 = table1.rows[3].cells[0]
r3_col2 = table1.rows[3].cells[1]

r3_col1.text = 'Data 3 Search Products\n\nUser types search query to filter products.'

r3_col2.text = '''Comment: Realtime filtering by name or category. Case sensitivity doesnt matter.

Example: Input "pain" → Shows all products with "pain" in name/category

Location: LIKE query on Google Sheets data, results displayed dynamically'''

doc.add_paragraph()
doc.add_paragraph('_' * 80)

# ============================================================================
# SECTION 2: PRODUCT DEVELOPMENT PLAN (Page 9)
# ============================================================================
doc.add_heading('Product Development Plan', level=2)
doc.add_paragraph('Replace the table on page 9 with this:')

table2 = doc.add_table(rows=4, cols=2)
table2.style = 'Medium Shading 1 Accent 1'

# Header row
header2 = table2.rows[0].cells
header2[0].text = 'Function'
header2[1].text = 'Comments'

# Row 1: The main functions
t2r1_col1 = table2.rows[1].cells[0]
t2r1_col2 = table2.rows[1].cells[1]

t2r1_col1.text = '''The main functions

1.Security System / PIN Authentication

2.Cloud Database Setup / Google Sheets Integration

2 weeks'''

t2r1_col2.text = '''1. Implement 4-digit PIN setup and lock screen using SharedPreferences for secure local storage. Include PIN validation, error handling, and authentication on app launch.

2. Set up Google Sheets API backend using gsheets package. Configure Service Account authentication, create Products and Transactions sheets (851 products, 2000 transactions). Implement real-time synchronization.

3. View/Add/Edit/Delete products with validation integrated with Google Sheets API.

4. Process sales by selecting product and quantity. System validates stock and updates inventory automatically in cloud database.'''

# Row 2: Additional functions
t2r2_col1 = table2.rows[2].cells[0]
t2r2_col2 = table2.rows[2].cells[1]

t2r2_col1.text = '''Additional functions

1. Search
2. Transaction History

1 week'''

t2r2_col2.text = '''1. Search products by name or category with realtime filtering.

2. Display all past transactions in chronological order with product details from Google Sheets.'''

# Row 3: Testing & Deployment
t2r3_col1 = table2.rows[3].cells[0]
t2r3_col2 = table2.rows[3].cells[1]

t2r3_col1.text = '''Testing & Deployment

1 week'''

t2r3_col2.text = '''Test all functionality: PIN authentication, add/edit/delete products, process transactions, search, Google Sheets API integration, data persistence. Fix bugs and deploy to Android device.'''

doc.add_paragraph()
doc.add_paragraph('_' * 80)

# ============================================================================
# SECTION 3: ACTION TEST PLAN (Pages 9-10)
# ============================================================================
doc.add_heading('Action Test Plan', level=2)
doc.add_paragraph('ADD these new rows at the TOP of the table on pages 9-10:')

table3 = doc.add_table(rows=8, cols=2)
table3.style = 'Medium Shading 1 Accent 1'

# Header row
header3 = table3.rows[0].cells
header3[0].text = 'Action Test'
header3[1].text = 'Method of Testing and Result'

# Test 1
t3r1 = table3.rows[1].cells
t3r1[0].text = 'Launch app for first time'
t3r1[1].text = 'PIN Setup screen displays with "Create a 4-digit PIN" title, numpad, and step 1/2 indicator.'

# Test 2
t3r2 = table3.rows[2].cells
t3r2[0].text = 'Enter 4-digit PIN and confirm with matching PIN'
t3r2[1].text = 'PIN is saved to SharedPreferences. App navigates to Home screen. Success confirmation shown.'

# Test 3
t3r3 = table3.rows[3].cells
t3r3[0].text = 'Enter 4-digit PIN and confirm with different PIN'
t3r3[1].text = 'Error message "PINs do not match, please try again" displays. Returns to step 1.'

# Test 4
t3r4 = table3.rows[4].cells
t3r4[0].text = 'Close and reopen app after PIN setup'
t3r4[1].text = 'PIN Lock screen appears with "Enter your PIN" title and numpad.'

# Test 5
t3r5 = table3.rows[5].cells
t3r5[0].text = 'Enter correct PIN on lock screen'
t3r5[1].text = 'App unlocks and navigates to Home screen.'

# Test 6
t3r6 = table3.rows[6].cells
t3r6[0].text = 'Enter incorrect PIN on lock screen'
t3r6[1].text = 'Error message "Incorrect PIN, please try again" displays in red. Input clears.'

# Test 7
t3r7 = table3.rows[7].cells
t3r7[0].text = 'Check Google Sheets connectivity on app launch'
t3r7[1].text = 'App successfully connects to Spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM. Products and Transactions sheets load.'

doc.add_paragraph()
doc.add_paragraph('THEN UPDATE these existing rows by replacing text:')
doc.add_paragraph()

table4 = doc.add_table(rows=9, cols=2)
table4.style = 'Medium Shading 1 Accent 1'

# Header row
header4 = table4.rows[0].cells
header4[0].text = 'Action Test'
header4[1].text = 'Method of Testing and Result'

# Updated test 1
t4r1 = table4.rows[1].cells
t4r1[0].text = 'Run the program and check if it works'
t4r1[1].text = 'Launch app. PIN authentication screen displays first. After entering PIN, Home screen displays with 4 navigation cards.'

# Updated test 2
t4r2 = table4.rows[2].cells
t4r2[0].text = 'Check software functions for adding and editing product'
t4r2[1].text = 'Add product with all fields. Data saved to Google Sheets. Edit button opens form with preexisting data. Update works correctly in cloud database.'

# Updated test 3
t4r3 = table4.rows[3].cells
t4r3[0].text = 'Check delete product function'
t4r3[1].text = 'Click delete icon. Confirmation dialog appears. Delete removes product from Google Sheets database.'

# Updated test 4
t4r4 = table4.rows[4].cells
t4r4[0].text = 'Check how changes are saved in database'
t4r4[1].text = 'Add/edit product. Data is stored in Google Sheets cloud database (Spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM). Verify by reopening app or checking spreadsheet directly.'

# Updated test 5
t4r5 = table4.rows[5].cells
t4r5[0].text = 'Any product should have possibility to be deleted'
t4r5[1].text = 'All products have delete button. Deleted data removed from Google Sheets database.'

# Updated test 6
t4r6 = table4.rows[6].cells
t4r6[0].text = 'Correct functionality of search'
t4r6[1].text = 'Type in search bar. Products filter by name and category in realtime from Google Sheets data.'

# Updated test 7
t4r7 = table4.rows[7].cells
t4r7[0].text = 'Check transaction with valid data'
t4r7[1].text = 'Select product, enter quantity. Total calculates. Transaction saves to Google Sheets Transactions sheet. Inventory updates in Products sheet.'

# Updated test 8
t4r8 = table4.rows[8].cells
t4r8[0].text = 'Test data persistence'
t4r8[1].text = 'Close and reopen app (enter PIN). All products and transactions still present from Google Sheets cloud storage.'

# Save document
output_path = 'C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\CORRECTED_Criterion_B_FINAL.docx'
doc.save(output_path)

print("="*70)
print("CORRECTED WORD DOCUMENT CREATED!")
print("="*70)
print(f"\nFile: {output_path}")
print("\nSections included:")
print("  1. Input Data (Page 8) - Updated for Google Sheets")
print("  2. Product Development Plan (Page 9) - Added PIN & Google Sheets")
print("  3. Action Test Plan (Pages 9-10) - 7 new tests + updated existing")
print("\nCopy these sections into your original document.")
print("="*70)
