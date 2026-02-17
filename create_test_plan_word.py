from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_colored_row(table, cells_data, bg_color=None):
    """Add a row with optional background color"""
    row = table.add_row()
    # Only use first 5 elements (exclude the color code)
    data_to_add = cells_data[:5] if len(cells_data) > 5 else cells_data

    for i, cell_data in enumerate(data_to_add):
        cell = row.cells[i]
        cell.text = str(cell_data)

        # Set background color if provided
        if bg_color:
            shading_elm = OxmlElement('w:shd')
            shading_elm.set(qn('w:fill'), bg_color)
            cell._element.get_or_add_tcPr().append(shading_elm)

        # Format text
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(10)
                run.font.name = 'Calibri'

    return row

def set_cell_border(cell, **kwargs):
    """Set cell borders"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        if edge in kwargs:
            edge_data = kwargs.get(edge)
            edge_el = OxmlElement(f'w:{edge}')
            edge_el.set(qn('w:val'), 'single')
            edge_el.set(qn('w:sz'), '4')
            edge_el.set(qn('w:color'), edge_data['color'])
            tcBorders.append(edge_el)
    tcPr.append(tcBorders)

# Create document
doc = Document()

# Set document title
title = doc.add_heading('IB Computer Science IA - Test Plan', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_heading('Pharmacy Inventory Management System', 1)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Add overview section
doc.add_paragraph()
overview = doc.add_paragraph()
overview.add_run('Application Name: ').bold = True
overview.add_run('Pharmacy Inventory Management App\n')
overview.add_run('Platform: ').bold = True
overview.add_run('Flutter Mobile Application (Android/iOS)\n')
overview.add_run('Database: ').bold = True
overview.add_run('SQLite Local Storage\n')
overview.add_run('Testing Period: ').bold = True
overview.add_run('[Insert Your Dates]\n')
overview.add_run('Tester: ').bold = True
overview.add_run('[Your Name]')

# Test Plan Overview
doc.add_heading('Test Plan Overview', 2)
doc.add_paragraph('This test plan encompasses comprehensive testing of all major features of the Pharmacy Inventory Management System. Tests are categorized into Normal, Boundary, and Erroneous data types to ensure robust validation and error handling.')

# SECTION 1: ADD PRODUCT FEATURE
doc.add_heading('SECTION 1: ADD PRODUCT FEATURE', 2)

table1 = doc.add_table(rows=1, cols=5)
table1.style = 'Light Grid Accent 1'
table1.autofit = False
table1.allow_autofit = False

# Header row
header_cells = table1.rows[0].cells
headers = ['Test ID', 'Test Type', 'Input Data', 'Expected Output', 'Success Criteria']
for i, header in enumerate(headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    # Blue background for header
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

# Test data for Section 1
tests_section1 = [
    ('T01', 'Normal', 'Name: "Paracetamol"\nQty: 100\nPrice: 5.50\nCategory: "Pain Relief"',
     'Product added successfully\nSuccess message displayed\nReturns to home screen',
     'Product appears in database\nAll fields saved correctly', 'd4edda'),
    ('T02', 'Boundary', 'Name: "A"\nQty: 1\nPrice: 0.01\nCategory: "Test"',
     'Product added with minimum values',
     'Accepts single character and minimum numeric values', 'fff3cd'),
    ('T03', 'Boundary', 'Name: 50 characters\nQty: 999999\nPrice: 999999.99',
     'Product added with maximum values',
     'Accepts large values without overflow', 'fff3cd'),
    ('T04', 'Erroneous', 'Name: "" (empty)\nQty: 100\nPrice: 5.50',
     'Error: "Product name is required"',
     'Form validation prevents submission', 'f8d7da'),
    ('T05', 'Erroneous', 'Name: "Aspirin"\nQty: -10\nPrice: 5.50',
     'Error: "Quantity must be positive"',
     'Negative numbers rejected', 'f8d7da'),
    ('T06', 'Erroneous', 'Name: "Aspirin"\nQty: 100\nPrice: -5.50',
     'Error: "Price must be positive"',
     'Negative price rejected', 'f8d7da'),
    ('T07', 'Erroneous', 'Name: "Aspirin"\nQty: "abc"\nPrice: 5.50',
     'Error: "Invalid quantity format"',
     'Non-numeric input rejected', 'f8d7da'),
    ('T08', 'Erroneous', 'Name: "Aspirin"\nQty: 100\nPrice: "xyz"',
     'Error: "Invalid price format"',
     'Non-numeric price rejected', 'f8d7da'),
]

for test_data in tests_section1:
    add_colored_row(table1, test_data, test_data[5])

# SECTION 2: VIEW/EDIT PRODUCT FEATURE
doc.add_page_break()
doc.add_heading('SECTION 2: VIEW/EDIT PRODUCT FEATURE', 2)

table2 = doc.add_table(rows=1, cols=5)
table2.style = 'Light Grid Accent 1'

# Header row
header_cells = table2.rows[0].cells
for i, header in enumerate(headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

tests_section2 = [
    ('T09', 'Normal', 'View products when 5+ exist',
     'Display list of all products with details',
     'All products visible, scrollable list', 'd4edda'),
    ('T10', 'Normal', 'Search: "Para"',
     'Display products matching "Paracetamol"',
     'Search filters list correctly', 'd4edda'),
    ('T11', 'Normal', 'Edit existing product\nChange Qty: 100→150',
     'Product updated\nTimestamp updated',
     'Database reflects new quantity', 'd4edda'),
    ('T12', 'Boundary', 'View products when 0 exist',
     'Display "No products found" message',
     'Empty state handled gracefully', 'fff3cd'),
    ('T13', 'Boundary', 'Search: "ZZZZZ" (no match)',
     'Display "No results found"',
     'Non-matching search handled', 'fff3cd'),
    ('T14', 'Normal', 'Delete product with ID 5',
     'Product removed from list\nConfirmation dialog shown',
     'Product deleted from database', 'd4edda'),
    ('T15', 'Erroneous', 'Edit product - set Qty to -20',
     'Error: "Quantity must be positive"',
     'Validation prevents negative values', 'f8d7da'),
    ('T16', 'Erroneous', 'Edit product - set name to empty',
     'Error: "Name cannot be empty"',
     'Cannot save empty name', 'f8d7da'),
]

for test_data in tests_section2:
    add_colored_row(table2, test_data, test_data[5])

# SECTION 3: TRANSACTION FEATURE
doc.add_page_break()
doc.add_heading('SECTION 3: TRANSACTION FEATURE', 2)

table3 = doc.add_table(rows=1, cols=5)
table3.style = 'Light Grid Accent 1'

# Header row
header_cells = table3.rows[0].cells
for i, header in enumerate(headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

tests_section3 = [
    ('T17', 'Normal', 'Product: "Aspirin" (stock: 100)\nQty Sold: 20',
     'Transaction created\nStock reduced to 80\nTotal amount calculated',
     'Database updated correctly\nTransaction recorded', 'd4edda'),
    ('T18', 'Normal', 'Product: "Paracetamol" (price: 5.50)\nQty: 10',
     'Total displayed: 55.00',
     'Correct calculation (5.50 × 10)', 'd4edda'),
    ('T19', 'Boundary', 'Product: "Aspirin" (stock: 100)\nQty Sold: 100',
     'Transaction successful\nStock reduced to 0',
     'Can sell entire stock', 'fff3cd'),
    ('T20', 'Boundary', 'Product: "Aspirin" (stock: 1)\nQty Sold: 1',
     'Transaction successful\nStock reduced to 0',
     'Minimum quantity transaction works', 'fff3cd'),
    ('T21', 'Erroneous', 'Product: "Aspirin" (stock: 50)\nQty Sold: 100',
     'Error: "Insufficient stock"\nTransaction rejected',
     'Prevents overselling', 'f8d7da'),
    ('T22', 'Erroneous', 'Product: Not selected\nQty Sold: 10',
     'Error: "Please select a product"',
     'Validates product selection', 'f8d7da'),
    ('T23', 'Erroneous', 'Product: "Aspirin"\nQty Sold: 0',
     'Error: "Quantity must be greater than 0"',
     'Zero quantity rejected', 'f8d7da'),
    ('T24', 'Erroneous', 'Product: "Aspirin"\nQty Sold: -5',
     'Error: "Invalid quantity"',
     'Negative quantity rejected', 'f8d7da'),
    ('T25', 'Erroneous', 'Product: "Aspirin"\nQty Sold: "abc"',
     'Error: "Please enter a valid number"',
     'Non-numeric input rejected', 'f8d7da'),
]

for test_data in tests_section3:
    add_colored_row(table3, test_data, test_data[5])

# SECTION 4: TRANSACTION HISTORY FEATURE
doc.add_page_break()
doc.add_heading('SECTION 4: TRANSACTION HISTORY FEATURE', 2)

table4 = doc.add_table(rows=1, cols=5)
table4.style = 'Light Grid Accent 1'

# Header row
header_cells = table4.rows[0].cells
for i, header in enumerate(headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

tests_section4 = [
    ('T26', 'Normal', 'View history with 10+ transactions',
     'Display list of all transactions with:\n- Product name\n- Quantity sold\n- Total amount\n- Date/time',
     'All transactions visible, sorted by date', 'd4edda'),
    ('T27', 'Normal', 'View transaction details\nTransaction ID: 5',
     'Display full transaction information',
     'All fields displayed correctly', 'd4edda'),
    ('T28', 'Boundary', 'View history when 0 transactions exist',
     'Display "No transactions found" message',
     'Empty state handled gracefully', 'fff3cd'),
    ('T29', 'Normal', 'Verify transaction after T17\n(Aspirin sale)',
     'Transaction appears in history\nShows: Aspirin, Qty: 20, Amount: [calculated]',
     'Transaction properly recorded and retrievable', 'd4edda'),
]

for test_data in tests_section4:
    add_colored_row(table4, test_data, test_data[5])

# SECTION 5: DATABASE & DATA PERSISTENCE
doc.add_page_break()
doc.add_heading('SECTION 5: DATABASE & DATA PERSISTENCE', 2)

table5 = doc.add_table(rows=1, cols=5)
table5.style = 'Light Grid Accent 1'

# Header row
header_cells = table5.rows[0].cells
for i, header in enumerate(headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

tests_section5 = [
    ('T30', 'Integration', 'Add 3 products\nClose app\nReopen app',
     'All 3 products still visible',
     'Data persists across sessions', 'd1ecf1'),
    ('T31', 'Integration', 'Complete transaction\nClose app\nReopen app',
     'Transaction appears in history',
     'Transaction data persists', 'd1ecf1'),
    ('T32', 'Integration', 'Edit product\nPerform transaction\nCheck stock',
     'Stock reflects both edit and transaction',
     'Multiple operations maintain data integrity', 'd1ecf1'),
    ('T33', 'System', 'Complete full workflow:\n1. Add product\n2. View product\n3. Transaction\n4. View history',
     'All operations successful\nData consistent across screens',
     'End-to-end workflow functions correctly', 'd1ecf1'),
]

for test_data in tests_section5:
    add_colored_row(table5, test_data, test_data[5])

# SECTION 6: UI/UX & NAVIGATION
doc.add_page_break()
doc.add_heading('SECTION 6: UI/UX & NAVIGATION', 2)

table6 = doc.add_table(rows=1, cols=5)
table6.style = 'Light Grid Accent 1'

# Header row
header_cells = table6.rows[0].cells
for i, header in enumerate(headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

tests_section6 = [
    ('T34', 'Usability', 'Navigate: Home → Add Product → Home',
     'Returns to home screen',
     'Navigation works correctly', 'e7e7ff'),
    ('T35', 'Usability', 'Navigate: Home → View Products → Edit → Back',
     'Returns to products list',
     'Back navigation maintains state', 'e7e7ff'),
    ('T36', 'Usability', 'Tap "Add Product" card on home',
     'Opens Add Product screen',
     'All 4 menu cards functional', 'e7e7ff'),
    ('T37', 'Responsive', 'Test on different screen sizes',
     'UI adapts properly\nNo overflow errors',
     'ScreenUtil working correctly', 'e7e7ff'),
]

for test_data in tests_section6:
    add_colored_row(table6, test_data, test_data[5])

# SECTION 7: ERROR HANDLING & EDGE CASES
doc.add_page_break()
doc.add_heading('SECTION 7: ERROR HANDLING & EDGE CASES', 2)

table7 = doc.add_table(rows=1, cols=5)
table7.style = 'Light Grid Accent 1'

# Header row
header_cells = table7.rows[0].cells
for i, header in enumerate(headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

tests_section7 = [
    ('T38', 'Edge Case', 'Add product with very long name (200 chars)',
     'Either accepts or shows character limit error',
     'Handles long inputs gracefully', 'ffe7d1'),
    ('T39', 'Edge Case', 'Add product with special characters: "Aspirin™ 500mg (Pack-12)"',
     'Product added with special chars preserved',
     'Special characters handled', 'ffe7d1'),
    ('T40', 'Edge Case', 'Rapid button presses (submit form 5x quickly)',
     'Only 1 product added\nNo duplicates',
     'Prevents duplicate submissions', 'ffe7d1'),
    ('T41', 'Error Handling', 'Database connection failure simulation',
     'Displays error message\nApp doesn\'t crash',
     'Graceful error handling', 'ffe7d1'),
]

for test_data in tests_section7:
    add_colored_row(table7, test_data, test_data[5])

# TEST EXECUTION SUMMARY
doc.add_page_break()
doc.add_heading('Test Execution Summary', 2)

summary_table = doc.add_table(rows=1, cols=5)
summary_table.style = 'Light Grid Accent 1'

# Header row
summary_headers = ['Test Category', 'Total Tests', 'Passed', 'Failed', 'Pass Rate (%)']
header_cells = summary_table.rows[0].cells
for i, header in enumerate(summary_headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

summary_data = [
    ('Add Product', '8', '-', '-', '-'),
    ('View/Edit Product', '8', '-', '-', '-'),
    ('Transaction', '9', '-', '-', '-'),
    ('Transaction History', '4', '-', '-', '-'),
    ('Database & Persistence', '4', '-', '-', '-'),
    ('UI/UX & Navigation', '4', '-', '-', '-'),
    ('Error Handling & Edge Cases', '4', '-', '-', '-'),
]

for data in summary_data:
    add_colored_row(summary_table, data)

# Total row
total_row = summary_table.add_row()
total_cells = ['TOTAL', '41', '-', '-', '-']
for i, cell_data in enumerate(total_cells):
    total_row.cells[i].text = cell_data
    for paragraph in total_row.cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    total_row.cells[i]._element.get_or_add_tcPr().append(shading_elm)

# TEST EXECUTION RECORD TEMPLATE
doc.add_page_break()
doc.add_heading('Test Execution Record Template', 2)
doc.add_paragraph('For each test executed, record the following information:')

record_table = doc.add_table(rows=1, cols=5)
record_table.style = 'Light Grid Accent 1'

# Header row
record_headers = ['Test ID', 'Date Tested', 'Actual Output', 'Status', 'Notes/Issues']
header_cells = record_table.rows[0].cells
for i, header in enumerate(record_headers):
    header_cells[i].text = header
    for paragraph in header_cells[i].paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(255, 255, 255)
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), '3498db')
    header_cells[i]._element.get_or_add_tcPr().append(shading_elm)

# Add sample rows
for i in range(1, 6):
    row = record_table.add_row()
    row.cells[0].text = f'T{i:02d}'

# TESTING METHODOLOGY
doc.add_page_break()
doc.add_heading('Testing Methodology', 2)

doc.add_heading('Test Data Categories:', 3)
p1 = doc.add_paragraph('', style='List Bullet')
p1.add_run('Normal Data: ').bold = True
p1.add_run('Valid, expected inputs that the system should handle successfully')

p2 = doc.add_paragraph('', style='List Bullet')
p2.add_run('Boundary Data: ').bold = True
p2.add_run('Edge cases including minimum and maximum values')

p3 = doc.add_paragraph('', style='List Bullet')
p3.add_run('Erroneous Data: ').bold = True
p3.add_run('Invalid inputs that should be rejected with appropriate error messages')

doc.add_heading('Testing Approach:', 3)
doc.add_paragraph('Unit Testing: Testing individual functions and methods', style='List Number')
doc.add_paragraph('Integration Testing: Testing how components work together', style='List Number')
doc.add_paragraph('System Testing: Testing the complete application workflow', style='List Number')
doc.add_paragraph('User Acceptance Testing: Validating user experience and usability', style='List Number')

doc.add_heading('Pass/Fail Criteria:', 3)
p4 = doc.add_paragraph('', style='List Bullet')
p4.add_run('Pass: ').bold = True
p4.add_run('Actual output matches expected output exactly')

p5 = doc.add_paragraph('', style='List Bullet')
p5.add_run('Fail: ').bold = True
p5.add_run('Any deviation from expected output, including crashes, incorrect data, or missing error messages')

# TEST COVERAGE SUMMARY
doc.add_heading('Test Coverage Summary', 2)
doc.add_paragraph('This test plan provides comprehensive coverage of:')
doc.add_paragraph('All CRUD operations (Create, Read, Update, Delete)', style='List Bullet')
doc.add_paragraph('Input validation and error handling', style='List Bullet')
doc.add_paragraph('Data persistence and database integrity', style='List Bullet')
doc.add_paragraph('User interface and navigation flows', style='List Bullet')
doc.add_paragraph('Edge cases and boundary conditions', style='List Bullet')
doc.add_paragraph('System integration and end-to-end workflows', style='List Bullet')

# Final note
doc.add_paragraph()
note = doc.add_paragraph()
note_run = note.add_run('Note: This test plan should be executed systematically, with all results documented in the Test Execution Record. Any failures should be investigated, fixed, and retested before final submission.')
note_run.italic = True

# Save the document
doc.save('C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\IB_CS_IA_Test_Plan.docx')
print("Word document created successfully!")
print("Location: C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\IB_CS_IA_Test_Plan.docx")
