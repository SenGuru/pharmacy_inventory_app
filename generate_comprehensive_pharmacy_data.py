from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime, timedelta
import random

# Create workbook
wb = Workbook()
wb.remove(wb.active)

# Products Sheet
ws_products = wb.create_sheet("Products")
ws_products.append(['name', 'quantity', 'price', 'category', 'last_updated'])

# Header styling
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF")
for cell in ws_products[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center')

# Comprehensive Indian Pharmacy Product List
products = [
    # TABLETS - Pain Relief & Fever
    ('Paracetamol 500mg', random.randint(800, 1200), 2.5, 'Tablet'),
    ('Paracetamol 650mg', random.randint(600, 900), 3.0, 'Tablet'),
    ('Dolo 650mg', random.randint(500, 800), 3.5, 'Tablet'),
    ('Crocin 500mg', random.randint(400, 700), 2.8, 'Tablet'),
    ('Crocin Advance', random.randint(300, 500), 4.2, 'Tablet'),
    ('Aspirin 75mg', random.randint(400, 600), 5.5, 'Tablet'),
    ('Ibuprofen 400mg', random.randint(300, 500), 8.0, 'Tablet'),
    ('Combiflam', random.randint(250, 450), 6.5, 'Tablet'),
    ('Brufen 400mg', random.randint(200, 400), 9.0, 'Tablet'),
    ('Disprin', random.randint(300, 500), 4.0, 'Tablet'),

    # TABLETS - Antibiotics
    ('Azithromycin 500mg', random.randint(150, 300), 25.0, 'Tablet'),
    ('Amoxicillin 500mg', random.randint(200, 400), 18.0, 'Tablet'),
    ('Ciprofloxacin 500mg', random.randint(180, 350), 22.0, 'Tablet'),
    ('Augmentin 625mg', random.randint(120, 250), 35.0, 'Tablet'),
    ('Cefixime 200mg', random.randint(100, 200), 28.0, 'Tablet'),
    ('Norflox TZ', random.randint(150, 280), 32.0, 'Tablet'),

    # TABLETS - Cold & Cough
    ('Cetirizine 10mg', random.randint(500, 800), 4.5, 'Tablet'),
    ('Allegra 120mg', random.randint(200, 400), 12.0, 'Tablet'),
    ('Montair LC', random.randint(180, 350), 15.0, 'Tablet'),
    ('Sinarest', random.randint(250, 450), 7.5, 'Tablet'),
    ('D-Cold Total', random.randint(200, 400), 8.0, 'Tablet'),
    ('Chericof', random.randint(150, 300), 10.0, 'Tablet'),

    # TABLETS - Diabetes
    ('Metformin 500mg', random.randint(400, 700), 6.0, 'Tablet'),
    ('Metformin 850mg', random.randint(300, 500), 8.5, 'Tablet'),
    ('Glimepiride 1mg', random.randint(200, 400), 12.0, 'Tablet'),
    ('Glimepiride 2mg', random.randint(180, 350), 15.0, 'Tablet'),
    ('Januvia 50mg', random.randint(80, 150), 85.0, 'Tablet'),
    ('Glycomet GP1', random.randint(150, 300), 18.0, 'Tablet'),

    # TABLETS - Blood Pressure
    ('Amlodipine 5mg', random.randint(280, 500), 9.0, 'Tablet'),
    ('Amlodipine 10mg', random.randint(200, 400), 12.0, 'Tablet'),
    ('Telmisartan 40mg', random.randint(180, 350), 15.0, 'Tablet'),
    ('Losartan 50mg', random.randint(220, 400), 12.0, 'Tablet'),
    ('Atenolol 50mg', random.randint(200, 380), 8.5, 'Tablet'),
    ('Telma 40', random.randint(150, 300), 16.0, 'Tablet'),

    # TABLETS - Gastric/Acidity
    ('Omeprazole 20mg', random.randint(350, 600), 7.5, 'Tablet'),
    ('Pantoprazole 40mg', random.randint(300, 550), 9.0, 'Tablet'),
    ('Ranitidine 150mg', random.randint(280, 500), 6.5, 'Tablet'),
    ('Pan 40', random.randint(250, 450), 10.0, 'Tablet'),
    ('Digene', random.randint(400, 700), 5.0, 'Tablet'),
    ('Gelusil', random.randint(350, 600), 4.5, 'Tablet'),
    ('ENO', random.randint(300, 500), 3.5, 'Tablet'),

    # TABLETS - Vitamins & Supplements
    ('Becosules Capsules', random.randint(200, 400), 15.0, 'Tablet'),
    ('Revital H', random.randint(150, 300), 22.0, 'Tablet'),
    ('Supradyn', random.randint(120, 250), 25.0, 'Tablet'),
    ('Neurobion Forte', random.randint(180, 350), 18.0, 'Tablet'),
    ('Shelcal 500', random.randint(200, 400), 12.0, 'Tablet'),
    ('Calcium Sandoz', random.randint(150, 300), 16.0, 'Tablet'),
    ('Vitamin D3 60K', random.randint(100, 200), 45.0, 'Tablet'),
    ('Zincovit', random.randint(180, 350), 14.0, 'Tablet'),
    ('Evion 400', random.randint(200, 400), 10.0, 'Tablet'),
    ('Iron tablets', random.randint(250, 450), 8.0, 'Tablet'),

    # TABLETS - Women's Health
    ('Meprate 10mg', random.randint(80, 150), 35.0, 'Tablet'),
    ('Primolut N', random.randint(70, 130), 42.0, 'Tablet'),
    ('Folic Acid 5mg', random.randint(200, 400), 6.0, 'Tablet'),
    ('Duphaston 10mg', random.randint(60, 120), 55.0, 'Tablet'),

    # TABLETS - Thyroid
    ('Thyronorm 25mcg', random.randint(150, 300), 18.0, 'Tablet'),
    ('Thyronorm 50mcg', random.randint(140, 280), 20.0, 'Tablet'),
    ('Thyronorm 75mcg', random.randint(130, 260), 22.0, 'Tablet'),
    ('Thyronorm 100mcg', random.randint(120, 250), 24.0, 'Tablet'),

    # TABLETS - Mental Health
    ('Alprazolam 0.5mg', random.randint(80, 150), 12.0, 'Tablet'),
    ('Clonazepam 0.5mg', random.randint(70, 140), 15.0, 'Tablet'),
    ('Escitalopram 10mg', random.randint(90, 180), 25.0, 'Tablet'),

    # SYRUPS
    ('Cough Syrup Benadryl', random.randint(80, 150), 85.0, 'Syrup'),
    ('Chericof Syrup', random.randint(60, 120), 95.0, 'Syrup'),
    ('Ascoril LS Syrup', random.randint(70, 130), 105.0, 'Syrup'),
    ('Ambrodil S Syrup', random.randint(50, 100), 88.0, 'Syrup'),
    ('Phensedyl Cough Syrup', random.randint(40, 90), 92.0, 'Syrup'),
    ('Zincovit Syrup', random.randint(60, 110), 125.0, 'Syrup'),
    ('Livogen Z Syrup', random.randint(50, 100), 115.0, 'Syrup'),
    ('Aptivate Syrup', random.randint(45, 95), 135.0, 'Syrup'),
    ('Cremaffin Syrup', random.randint(70, 130), 78.0, 'Syrup'),
    ('Digene Gel', random.randint(80, 150), 65.0, 'Syrup'),
    ('Mucolite Syrup', random.randint(50, 100), 98.0, 'Syrup'),

    # OINTMENTS & CREAMS
    ('Betnovate-N Cream', random.randint(100, 200), 95.0, 'Ointment'),
    ('Candid Cream', random.randint(80, 150), 75.0, 'Ointment'),
    ('Soframycin Cream', random.randint(90, 170), 68.0, 'Ointment'),
    ('Boroline Cream', random.randint(150, 280), 55.0, 'Ointment'),
    ('Moov Cream', random.randint(120, 230), 85.0, 'Ointment'),
    ('Volini Gel', random.randint(100, 200), 95.0, 'Ointment'),
    ('Iodex', random.randint(110, 210), 72.0, 'Ointment'),
    ('Vaseline Petroleum Jelly', random.randint(150, 280), 45.0, 'Ointment'),
    ('Moov Pain Relief Spray', random.randint(60, 120), 125.0, 'Ointment'),
    ('Thrombophob Gel', random.randint(70, 130), 85.0, 'Ointment'),

    # DROPS
    ('Otrivin Nasal Drops', random.randint(80, 150), 75.0, 'Drops'),
    ('Nasivion Nasal Drops', random.randint(70, 140), 68.0, 'Drops'),
    ('Refresh Tears Eye Drops', random.randint(90, 170), 85.0, 'Drops'),
    ('Moxicip Eye Drops', random.randint(60, 120), 95.0, 'Drops'),
    ('Ciplox D Eye Drops', random.randint(70, 130), 42.0, 'Drops'),

    # INJECTIONS
    ('Avil Injection', random.randint(30, 70), 15.0, 'Injection'),
    ('Dynapar AQ Injection', random.randint(40, 80), 25.0, 'Injection'),
    ('Pantop Injection', random.randint(35, 75), 35.0, 'Injection'),

    # FIRST AID
    ('Cotton Roll 500g', random.randint(50, 100), 85.0, 'First Aid'),
    ('Bandage Crepe 4inch', random.randint(80, 150), 45.0, 'First Aid'),
    ('Band-Aid 100 strips', random.randint(100, 200), 95.0, 'First Aid'),
    ('Dettol Antiseptic 500ml', random.randint(60, 120), 125.0, 'First Aid'),
    ('Savlon Antiseptic 500ml', random.randint(70, 130), 115.0, 'First Aid'),
    ('Betadine Solution 100ml', random.randint(80, 150), 95.0, 'First Aid'),
    ('Surgical Gloves Box', random.randint(40, 80), 185.0, 'First Aid'),
    ('Face Mask 50pcs', random.randint(100, 200), 125.0, 'First Aid'),
    ('Thermometer Digital', random.randint(50, 100), 155.0, 'First Aid'),
    ('BP Apparatus', random.randint(20, 50), 850.0, 'First Aid'),
    ('Glucose Monitor', random.randint(15, 40), 1250.0, 'First Aid'),
    ('Nebulizer Machine', random.randint(8, 20), 2500.0, 'First Aid'),
    ('Oximeter Pulse', random.randint(30, 70), 1150.0, 'First Aid'),
    ('Gauze Pad 100pcs', random.randint(60, 120), 75.0, 'First Aid'),
    ('Surgical Tape', random.randint(100, 200), 35.0, 'First Aid'),

    # BABY CARE
    ('Cerelac Stage 1', random.randint(50, 100), 185.0, 'Baby Care'),
    ('Cerelac Stage 2', random.randint(45, 95), 195.0, 'Baby Care'),
    ('Lactogen 1', random.randint(30, 70), 425.0, 'Baby Care'),
    ('Nan Pro 1', random.randint(25, 60), 485.0, 'Baby Care'),
    ('Johnson Baby Oil 200ml', random.randint(60, 120), 165.0, 'Baby Care'),
    ('Johnson Baby Powder 200g', random.randint(70, 130), 145.0, 'Baby Care'),
    ('Pampers Diapers Small 46pc', random.randint(40, 80), 575.0, 'Baby Care'),
    ('Himalaya Baby Cream', random.randint(80, 150), 95.0, 'Baby Care'),
    ('Gripe Water', random.randint(60, 110), 85.0, 'Baby Care'),
    ('Woodwards Gripe Water', random.randint(70, 130), 92.0, 'Baby Care'),

    # PERSONAL CARE
    ('Dettol Soap 125g', random.randint(150, 280), 42.0, 'Personal Care'),
    ('Pears Soap 125g', random.randint(140, 270), 55.0, 'Personal Care'),
    ('Vicks Vaporub 50ml', random.randint(100, 200), 125.0, 'Personal Care'),
    ('Vicks Inhaler', random.randint(120, 230), 45.0, 'Personal Care'),
    ('Dettol Handwash 200ml', random.randint(80, 150), 75.0, 'Personal Care'),
    ('Sanitizer 200ml', random.randint(100, 200), 85.0, 'Personal Care'),
    ('Himalaya Face Wash', random.randint(90, 170), 125.0, 'Personal Care'),
    ('Nivea Cream 100ml', random.randint(70, 130), 165.0, 'Personal Care'),
    ('Ponds Powder 100g', random.randint(60, 120), 95.0, 'Personal Care'),

    # HEALTH DRINKS
    ('Horlicks 500g', random.randint(40, 80), 285.0, 'Health Drink'),
    ('Bournvita 500g', random.randint(45, 85), 265.0, 'Health Drink'),
    ('Complan 500g', random.randint(35, 75), 385.0, 'Health Drink'),
    ('Boost 500g', random.randint(40, 80), 275.0, 'Health Drink'),
    ('Protinex 250g', random.randint(30, 65), 425.0, 'Health Drink'),
    ('Ensure 400g', random.randint(20, 50), 625.0, 'Health Drink'),

    # PROTEIN & FITNESS
    ('Whey Protein 1kg', random.randint(15, 35), 2500.0, 'Protein'),
    ('Creatine Monohydrate 250g', random.randint(20, 45), 850.0, 'Protein'),
    ('BCAA Powder 200g', random.randint(18, 40), 1150.0, 'Protein'),
    ('Mass Gainer 1kg', random.randint(12, 30), 1850.0, 'Protein'),

    # ADULT DIAPERS & PADS
    ('Friends Adult Diaper Medium 10pc', random.randint(30, 60), 385.0, 'Adult Care'),
    ('Friends Adult Diaper Large 10pc', random.randint(28, 58), 425.0, 'Adult Care'),
    ('Whisper Ultra Clean XL 30pc', random.randint(50, 100), 285.0, 'Adult Care'),
    ('Stayfree Secure XL 28pc', random.randint(55, 105), 265.0, 'Adult Care'),

    # CONDOMS
    ('Durex Condoms 10pc', random.randint(80, 150), 185.0, 'Adult Product'),
    ('Manforce Condoms 10pc', random.randint(100, 200), 125.0, 'Adult Product'),
    ('Kamasutra Condoms 10pc', random.randint(70, 140), 165.0, 'Adult Product'),

    # PREGNANCY TESTS
    ('Prega News Kit', random.randint(60, 120), 75.0, 'Pregnancy Test'),
    ('i-Can Pregnancy Test', random.randint(70, 130), 65.0, 'Pregnancy Test'),

    # AYURVEDIC & HERBAL
    ('Chyawanprash 500g', random.randint(40, 80), 285.0, 'Ayurvedic'),
    ('Dabur Honey 500g', random.randint(50, 100), 265.0, 'Ayurvedic'),
    ('Triphala Churna 100g', random.randint(60, 120), 95.0, 'Ayurvedic'),
    ('Ashwagandha Capsules', random.randint(50, 100), 385.0, 'Ayurvedic'),
    ('Patanjali Giloy Juice', random.randint(45, 90), 145.0, 'Ayurvedic'),
    ('Dabur Lal Tel 50ml', random.randint(70, 130), 125.0, 'Ayurvedic'),

    # HAIR CARE
    ('Parachute Coconut Oil 200ml', random.randint(80, 150), 95.0, 'Hair Care'),
    ('Indulekha Hair Oil 100ml', random.randint(50, 100), 385.0, 'Hair Care'),
    ('Kesh King Hair Oil 200ml', random.randint(45, 90), 265.0, 'Hair Care'),
    ('Clinic Plus Shampoo 175ml', random.randint(70, 130), 85.0, 'Hair Care'),

    # BEVERAGES & SNACKS
    ('Red Bull 250ml', random.randint(100, 200), 125.0, 'Beverage'),
    ('Monster Energy 500ml', random.randint(60, 120), 185.0, 'Beverage'),
    ('Glucon-D 500g', random.randint(50, 100), 165.0, 'Beverage'),
    ('ORS Powder 21g', random.randint(150, 280), 12.0, 'Beverage'),
    ('Electral Powder', random.randint(140, 270), 15.0, 'Beverage'),
    ('Cadbury Dairy Milk 13g', random.randint(200, 400), 25.0, 'Snack'),
    ('KitKat 12g', random.randint(180, 350), 20.0, 'Snack'),
    ('Perk 14g', random.randint(200, 400), 15.0, 'Snack'),
    ('Lays Chips 25g', random.randint(150, 300), 20.0, 'Snack'),
    ('Kurkure 25g', random.randint(140, 280), 20.0, 'Snack'),
    ('Bisleri Water 1L', random.randint(100, 200), 20.0, 'Beverage'),
    ('Frooti 200ml', random.randint(120, 230), 20.0, 'Beverage'),
    ('Maaza 200ml', random.randint(110, 220), 20.0, 'Beverage'),

    # CIGARETTES & TOBACCO
    ('Classic Mild Cigarette', random.randint(80, 150), 15.0, 'Tobacco'),
    ('Gold Flake Cigarette', random.randint(90, 170), 15.0, 'Tobacco'),
    ('Marlboro Cigarette', random.randint(70, 140), 18.0, 'Tobacco'),
    ('Bolo Pan Masala', random.randint(150, 280), 10.0, 'Tobacco'),
    ('Vimal Pan Masala', random.randint(140, 270), 10.0, 'Tobacco'),
]

# Add all products with timestamps
base_date = datetime.now() - timedelta(days=30)
for idx, (name, qty, price, category) in enumerate(products):
    timestamp = base_date + timedelta(hours=idx*2)
    ws_products.append([name, qty, price, category, timestamp.strftime('%Y-%m-%d %H:%M:%S')])

print(f"Generated {len(products)} products")

# Transactions Sheet
ws_trans = wb.create_sheet("Transactions")
ws_trans.append(['product_id', 'quantity_sold', 'total_amount', 'transaction_date'])

# Header styling
for cell in ws_trans[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center')

# Generate realistic transactions (last 30 days)
num_transactions = 200
for i in range(num_transactions):
    product_id = random.randint(1, len(products))
    product_price = products[product_id - 1][2]
    qty_sold = random.randint(1, 20)
    total = product_price * qty_sold

    # Random date in last 30 days
    days_ago = random.randint(0, 30)
    hour = random.randint(9, 20)
    minute = random.randint(0, 59)
    trans_date = datetime.now() - timedelta(days=days_ago, hours=(24-hour), minutes=(60-minute))

    ws_trans.append([product_id, qty_sold, round(total, 2), trans_date.strftime('%Y-%m-%d %H:%M:%S')])

print(f"Generated {num_transactions} transactions")

# Instructions Sheet
ws_inst = wb.create_sheet("Instructions")
ws_inst.append(['Instructions for Google Sheets Integration'])
ws_inst.append([''])
ws_inst.append(['1. This Excel file contains pharmacy inventory data'])
ws_inst.append(['2. Upload this to Google Sheets'])
ws_inst.append(['3. Share the Google Sheet with appropriate permissions'])
ws_inst.append(['4. Copy the Google Sheet ID from the URL'])
ws_inst.append(['5. Use the Sheet ID in your Flutter app configuration'])
ws_inst.append([''])
ws_inst.append(['Products Sheet Format:'])
ws_inst.append(['- name: Product name (TEXT)'])
ws_inst.append(['- quantity: Stock quantity (INTEGER)'])
ws_inst.append(['- price: Price in rupees (REAL)'])
ws_inst.append(['- category: Product category (TEXT)'])
ws_inst.append(['- last_updated: Last modification date (DATETIME)'])
ws_inst.append([''])
ws_inst.append(['Transactions Sheet Format:'])
ws_inst.append(['- product_id: Reference to product row number (INTEGER)'])
ws_inst.append(['- quantity_sold: Quantity sold (INTEGER)'])
ws_inst.append(['- total_amount: Total sale amount (REAL)'])
ws_inst.append(['- transaction_date: Sale date and time (DATETIME)'])

# Save
filename = 'pharmacy_inventory_comprehensive.xlsx'
wb.save(filename)
print(f"\nSaved comprehensive pharmacy data to: {filename}")
print(f"Total sheets: {len(wb.sheetnames)}")
print(f"Ready to upload to Google Sheets!")
