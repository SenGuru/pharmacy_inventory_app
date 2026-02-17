from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Title
title = doc.add_heading('CORRECTED SECTIONS - Criterion B', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph('Replace the corresponding sections in your original document with these corrected versions.')
doc.add_paragraph('_' * 80)

# ============================================================================
# SECTION 1: PRODUCT DEVELOPMENT PLAN
# ============================================================================
doc.add_heading('1. Product Development Plan', level=1)
doc.add_paragraph('Replace the entire table on page 9 with this content:')

# Create table
table1 = doc.add_table(rows=6, cols=2)
table1.style = 'Light Grid Accent 1'

# Header row
header_cells = table1.rows[0].cells
header_cells[0].text = 'Feature/Component'
header_cells[1].text = 'Timeline'

# Make header bold
for cell in header_cells:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True

# Row 1: Security/PIN
row1 = table1.rows[1].cells
row1[0].text = 'Security System / PIN Authentication'
row1[1].text = '1 week - Implement 4-digit PIN setup and lock screen using SharedPreferences for secure local storage. Include PIN validation, error handling, and PIN reset functionality.'

# Row 2: Google Sheets
row2 = table1.rows[2].cells
row2[0].text = 'Cloud Database Setup / Google Sheets Integration'
row2[1].text = '1 week - Set up Google Sheets API backend using gsheets package. Configure Service Account authentication, create Products and Transactions sheets with proper schema (851 products, 2000 transactions). Implement real-time synchronization.'

# Row 3: Main Functions
row3 = table1.rows[3].cells
row3[0].text = 'Main Functions (Add, View, Transaction, History)'
row3[1].text = '2 weeks - Core CRUD operations integrated with Google Sheets API. View Products screen displays all 851 items with search/filter. Add Product screen validates input and appends to sheet. Transaction Processing calculates totals and updates both sheets. Sales History retrieves transaction records with date filtering.'

# Row 4: UI Design
row4 = table1.rows[4].cells
row4[0].text = 'User Interface Design'
row4[1].text = '1 week - Material Design principles with custom color scheme. Home screen dashboard with 4 main action cards. Responsive layouts for all screens. Loading indicators for API calls. Error handling dialogs for network issues.'

# Row 5: Testing
row5 = table1.rows[5].cells
row5[0].text = 'Testing & Debugging'
row5[1].text = '1 week - Unit testing for Google Sheets API integration, PIN authentication logic, and business calculations. Integration testing for complete user flows. Performance testing with large dataset (851+ products). Bug fixes and optimization.'

doc.add_paragraph()
doc.add_paragraph('_' * 80)

# ============================================================================
# SECTION 2: ACTION TEST PLAN
# ============================================================================
doc.add_heading('2. Action Test Plan', level=1)
doc.add_paragraph('Add these NEW test cases at the TOP of your existing table (pages 9-10):')

# Create test table
table2 = doc.add_table(rows=8, cols=3)
table2.style = 'Light Grid Accent 1'

# Header row
test_header = table2.rows[0].cells
test_header[0].text = 'Test Case'
test_header[1].text = 'Expected Result'
test_header[2].text = 'Actual Result'

for cell in test_header:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True

# Test 1
t1 = table2.rows[1].cells
t1[0].text = 'Launch app for first time → Should display PIN Setup screen'
t1[1].text = 'PIN Setup screen appears with "Create a 4-digit PIN" title, numpad, and step 1/2 indicator'
t1[2].text = '[To be tested]'

# Test 2
t2 = table2.rows[2].cells
t2[0].text = 'Enter 4-digit PIN → Tap Continue → Re-enter same PIN → Confirm'
t2[1].text = 'PIN is saved to SharedPreferences, navigates to Home screen, shows success message'
t2[2].text = '[To be tested]'

# Test 3
t3 = table2.rows[3].cells
t3[0].text = 'Enter 4-digit PIN → Tap Continue → Re-enter DIFFERENT PIN'
t3[1].text = 'Error message "PINs do not match, please try again", returns to step 1'
t3[2].text = '[To be tested]'

# Test 4
t4 = table2.rows[4].cells
t4[0].text = 'Close and reopen app after PIN setup'
t4[1].text = 'PIN Lock screen appears with "Enter your PIN" title and numpad'
t4[2].text = '[To be tested]'

# Test 5
t5 = table2.rows[5].cells
t5[0].text = 'On PIN Lock screen → Enter correct 4-digit PIN'
t5[1].text = 'App unlocks and navigates to Home screen'
t5[2].text = '[To be tested]'

# Test 6
t6 = table2.rows[6].cells
t6[0].text = 'On PIN Lock screen → Enter incorrect PIN'
t6[1].text = 'Error message "Incorrect PIN, please try again" displays in red, input clears'
t6[2].text = '[To be tested]'

# Test 7
t7 = table2.rows[7].cells
t7[0].text = 'Check Google Sheets connectivity on app launch'
t7[1].text = 'App successfully connects to spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM, loads Products and Transactions sheets'
t7[2].text = '[To be tested]'

doc.add_paragraph()
doc.add_paragraph('THEN UPDATE your existing test cases by finding and replacing:')
doc.add_paragraph('• FIND: "pharmacy.db SQLite file" → REPLACE WITH: "Google Sheets cloud database"')
doc.add_paragraph('• FIND: "SQLite database" → REPLACE WITH: "Google Sheets Products sheet"')
doc.add_paragraph('• FIND: "SQLite transaction table" → REPLACE WITH: "Google Sheets Transactions sheet"')

doc.add_paragraph()
doc.add_paragraph('_' * 80)

# ============================================================================
# SECTION 3: INPUT DATA
# ============================================================================
doc.add_heading('3. Input Data Section', level=1)
doc.add_paragraph('Update these rows in your Input Data table (page 8):')

table3 = doc.add_table(rows=4, cols=2)
table3.style = 'Light Grid Accent 1'

# Header
input_header = table3.rows[0].cells
input_header[0].text = 'Data Type'
input_header[1].text = 'Source/Location'

for cell in input_header:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True

# Row 1
i1 = table3.rows[1].cells
i1[0].text = 'Product Information'
i1[1].text = 'Google Sheets cloud database - Products sheet (Spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM)'

# Row 2
i2 = table3.rows[2].cells
i2[0].text = 'Transaction Records'
i2[1].text = 'Google Sheets cloud database - Transactions sheet (Spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM)'

# Row 3
i3 = table3.rows[3].cells
i3[0].text = 'PIN Authentication'
i3[1].text = 'Local device storage - SharedPreferences (4-digit encrypted PIN)'

doc.add_paragraph()
doc.add_paragraph('_' * 80)

# ============================================================================
# SECTION 4: DATABASE SCHEMA
# ============================================================================
doc.add_heading('4. Database Schema (Add if needed)', level=1)

doc.add_heading('Products Sheet Schema:', level=2)
schema1 = doc.add_paragraph()
schema1.add_run('• Row Number (Implicit)').bold = True
schema1.add_run(' - INTEGER - Primary Key\n')
schema1.add_run('• name').bold = True
schema1.add_run(' - TEXT\n')
schema1.add_run('• quantity').bold = True
schema1.add_run(' - INTEGER\n')
schema1.add_run('• price').bold = True
schema1.add_run(' - REAL\n')
schema1.add_run('• category').bold = True
schema1.add_run(' - TEXT\n')
schema1.add_run('• last_updated').bold = True
schema1.add_run(' - TEXT (DATETIME format: YYYY-MM-DD HH:MM:SS)\n\n')
schema1.add_run('Total Records: 851 products\n')
schema1.add_run('Categories: Tablet, Syrup, Capsule, Injection')

doc.add_heading('Transactions Sheet Schema:', level=2)
schema2 = doc.add_paragraph()
schema2.add_run('• Row Number (Implicit)').bold = True
schema2.add_run(' - INTEGER - Primary Key\n')
schema2.add_run('• product_id').bold = True
schema2.add_run(' - INTEGER - Foreign Key (references Products row number)\n')
schema2.add_run('• quantity_sold').bold = True
schema2.add_run(' - INTEGER\n')
schema2.add_run('• total_amount').bold = True
schema2.add_run(' - REAL\n')
schema2.add_run('• transaction_date').bold = True
schema2.add_run(' - TEXT (DATETIME format: YYYY-MM-DD HH:MM:SS)\n\n')
schema2.add_run('Total Records: 2000 transactions\n')
schema2.add_run('Relationship: One-to-Many (1 Product can have many Transactions)')

doc.add_paragraph()
doc.add_paragraph('_' * 80)

# ============================================================================
# SECTION 5: ADDITIONAL REPLACEMENTS
# ============================================================================
doc.add_heading('5. Additional Find & Replace (Throughout Document)', level=1)

replacements = doc.add_paragraph()
replacements.add_run('Find and replace these terms throughout your entire document:\n\n').bold = True
replacements.add_run('• "SQLite database" → "Google Sheets API with gsheets package"\n')
replacements.add_run('• "pharmacy.db" → "Spreadsheet ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM"\n')
replacements.add_run('• "local SQLite storage" → "cloud-based Google Sheets storage"\n')

doc.add_paragraph()
doc.add_paragraph('_' * 80)

# ============================================================================
# NOTES
# ============================================================================
doc.add_heading('Implementation Notes:', level=1)

notes = doc.add_paragraph()
notes.add_run('✓ Keep ALL existing formatting (fonts, colors, table borders, spacing)\n').bold = True
notes.add_run('✓ Keep ALL existing images/screenshots\n').bold = True
notes.add_run('✓ Only replace the TEXT content as specified above\n').bold = True
notes.add_run('✓ Maintain same table column widths\n').bold = True
notes.add_run('✓ Keep same page layout and structure\n').bold = True

# Save document
output_path = 'C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\CORRECTED_Criterion_B_Sections.docx'
doc.save(output_path)

print("="*70)
print("WORD DOCUMENT CREATED SUCCESSFULLY!")
print("="*70)
print(f"\nFile saved at: {output_path}")
print("\nThis document contains:")
print("  ✓ Product Development Plan (corrected table)")
print("  ✓ Action Test Plan (7 new PIN/Google Sheets tests)")
print("  ✓ Input Data Section (updated locations)")
print("  ✓ Database Schema (Products & Transactions)")
print("  ✓ Find & Replace instructions")
print("\nYou can now:")
print("  1. Open this .docx file")
print("  2. Copy the corrected sections")
print("  3. Paste them into your original Criterion B document")
print("="*70)
