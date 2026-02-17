# Criterion B Documentation Updates

## Summary of Changes
This document outlines all necessary updates to the IB Computer Science IA Criterion B documentation to reflect the architectural changes from SQLite local database to Google Sheets cloud-based storage, plus the addition of PIN security features.

---

## 1. DATABASE STRUCTURE UPDATES

### Replace SQLite References with Google Sheets

**Old Text (Remove/Replace):**
- "SQLite database"
- "Local database storage"
- "DatabaseHelper class for SQLite operations"

**New Text (Use Instead):**
- "Google Sheets cloud-based database"
- "Cloud storage via Google Sheets API"
- "SheetsService class for Google Sheets operations"

### Updated Database Diagram
**Action:** Replace existing database UML diagram with:
- **File:** `google_sheets_database_uml.png`
- **Shows:** Products Sheet and Transactions Sheet structure with Google Sheets storage location
- **Includes:** Spreadsheet ID, service account details, data statistics

### Architecture Diagram
**Action:** Add new architecture diagram:
- **File:** `google_sheets_architecture.png`
- **Shows:** Complete system architecture with Flutter app, SheetsService, Google Cloud authentication, and data flow

---

## 2. DATA STORAGE LOCATION

### Update All Storage References

**Section: Data Storage**

Replace:
```
The application uses SQLite for local data persistence. Data is stored
in a local database file on the device.
```

With:
```
The application uses Google Sheets for cloud-based data persistence.
All product and transaction data is stored in a Google Sheets spreadsheet
(ID: 1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM) and accessed via the
Google Sheets API v4 using the gsheets package (version 0.5.0).

Data is synchronized in real-time between the mobile app and the cloud
spreadsheet, allowing for:
- Remote access to data from multiple devices
- Automatic backup and version history
- Easy data export and analysis
- No local database maintenance required
```

---

## 3. AUTHENTICATION & SECURITY

### Add Google Cloud Authentication Section

**New Section: Cloud Authentication**
```
The application authenticates with Google Sheets using a service account:

Service Account Details:
- Email: pharmacy-app@ibcsia-477017.iam.gserviceaccount.com
- Project ID: ibcsia-477017
- Authentication: OAuth 2.0 with JSON key credentials
- Scope: Google Sheets API (spreadsheets scope)
- Access: The Google Sheets spreadsheet is shared with this service
  account with editor permissions

The service account credentials are securely embedded in the application
code and used to initialize the SheetsService on app startup.
```

### Add PIN Security Section

**New Section: PIN Security Feature**
```
The application implements a 4-digit PIN security system to protect
sensitive pharmacy data from unauthorized access.

PIN Setup (First Launch):
1. User is prompted to create a 4-digit PIN
2. User enters PIN using numeric keypad
3. User re-enters PIN for confirmation
4. If PINs match: PIN is saved locally, user proceeds to Home Screen
5. If PINs don't match: Error displayed, process restarts
6. PIN is stored securely using the shared_preferences package

PIN Lock (Every App Reopen):
1. App checks if PIN exists in local storage
2. If PIN exists: Display PIN Lock Screen
3. User enters 4-digit PIN
4. If correct: Navigate to Home Screen
5. If incorrect: Error message displayed, user can retry unlimited times
6. Backspace button available to correct mistakes

Security Implementation:
- PIN stored locally using shared_preferences package
- Encrypted storage on device
- No PIN length restrictions (always 4 digits)
- No lockout mechanism (unlimited retry attempts)
- PIN validation happens before any app functionality is accessible
```

**New Screens to Document:**
1. **PIN Setup Screen** (`pin_setup_screen.png`)
2. **PIN Lock Screen** (`pin_lock_screen.png`)

---

## 4. TECHNICAL IMPLEMENTATION UPDATES

### Dependencies Section

**Add to pubspec.yaml dependencies:**
```yaml
dependencies:
  flutter:
    sdk: flutter
  sqflite: ^2.2.4+1          # REMOVE THIS LINE
  http: ^1.1.0               # ADD - For HTTP requests
  gsheets: ^0.5.0            # ADD - Google Sheets integration
  shared_preferences: ^2.3.3 # ADD - Local PIN storage
  flutter_screenutil: ^5.9.0
  intl: ^0.18.0
```

### Code Architecture Updates

**Replace DatabaseHelper with SheetsService:**

Old Implementation:
```dart
class DatabaseHelper {
  // SQLite database initialization
  // Local CRUD operations
}
```

New Implementation:
```dart
class SheetsService {
  static const _spreadsheetId = '1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM';
  static const _credentials = r'''[JSON credentials]''';

  // Google Sheets API operations
  Future<void> initializeSheets() async { ... }
  Future<int> insertProduct(Map<String, dynamic> product) async { ... }
  Future<List<Map<String, dynamic>>> getAllProducts() async { ... }
  // ... other CRUD operations via Sheets API
}
```

---

## 5. SCREEN FLOW UPDATES

### Update Application Flow Diagram

**Old Flow:**
```
App Launch → Home Screen → [Product/Transaction Screens]
```

**New Flow:**
```
App Launch → Check PIN Status
           ↓
    [PIN Exists?]
    ├─ No → PIN Setup Screen → Confirm PIN → Home Screen
    └─ Yes → PIN Lock Screen → Validate PIN → Home Screen
                                            ↓
                            [Main Application Features]
```

### Updated Screen List

**Add these screens to the screens section:**

0. **PIN Setup Screen** (First-time setup)
   - Purpose: Create secure 4-digit PIN
   - Features: Numeric keypad, confirmation step, error handling
   - Navigation: Appears only on first launch

0. **PIN Lock Screen** (Authentication)
   - Purpose: Validate user PIN on every app reopen
   - Features: Numeric keypad, error messages, unlimited retries
   - Navigation: Appears on every app launch after initial setup

**Keep existing screens:**
1. Home Screen (with navigation cards)
2. View Products Screen
3. Add Product Screen
4. New Transaction Screen
5. Transaction History Screen

**Remove this screen (no longer applicable):**
- ~~Import/Export Screen~~ (Data is already in Google Sheets)

---

## 6. DATA VOLUME UPDATES

### Update Database Statistics

**Replace with:**
```
The database contains realistic pharmacy inventory data:

Products Sheet:
- Total Products: 851 items
- Categories: 30+ categories including:
  * Tablets (Pain Relief, Antibiotics, Cold/Cough, Diabetes, BP, etc.)
  * Syrups (Cough, Multivitamin, Pediatric)
  * Ointments (Antiseptic, Pain Relief, Skin Care)
  * Drops (Eye, Ear, Nasal)
  * Injections
  * First Aid supplies
  * Baby Care products
  * Personal Care items
  * Health Drinks & Protein supplements
  * Adult Care products
  * And more...

- Price Range: ₹10 - ₹1,200
- Quantity Range: 5 - 500 units per product
- Date Added: Random timestamps over last 60 days

Transactions Sheet:
- Total Transactions: 2,000 transactions
- Quantity per Transaction: 1-5 units
- Timestamp: Random dates and times over last 60 days
  (fully randomized hours, minutes, seconds for realistic distribution)
- Total Price: Calculated as quantity × product price
```

---

## 7. ADVANTAGES OF GOOGLE SHEETS APPROACH

### Add New Section: Benefits of Cloud Storage

```
Advantages of Google Sheets Database:

1. **Remote Access**: Data accessible from any device with internet
2. **Automatic Backup**: Google's infrastructure provides automatic backups
3. **Version History**: Built-in change tracking and version control
4. **Easy Export**: Direct export to Excel, CSV, PDF formats
5. **Collaboration**: Multiple users can access data simultaneously
6. **No Maintenance**: No database file corruption or maintenance needed
7. **Real-time Sync**: Changes immediately reflected across all devices
8. **Easy Analysis**: Use Google Sheets formulas and charts directly
9. **Scalability**: Can handle growing data without performance issues
10. **Free Storage**: No cost for reasonable data volumes

Trade-offs:
- Requires internet connection for data operations
- Slightly slower than local SQLite for large datasets
- Dependent on Google's service availability
```

---

## 8. TESTING UPDATES

### Add to Test Plan

**Add PIN Security Tests:**
```
Test Case 1: PIN Setup (First Launch)
- Input: Create PIN "1234", confirm with "1234"
- Expected: PIN saved, navigate to Home Screen
- Status: Pass

Test Case 2: PIN Mismatch
- Input: Create PIN "1234", confirm with "5678"
- Expected: Error message, reset to PIN entry
- Status: Pass

Test Case 3: PIN Lock Validation (Correct)
- Input: Enter correct PIN "1234"
- Expected: Navigate to Home Screen
- Status: Pass

Test Case 4: PIN Lock Validation (Incorrect)
- Input: Enter wrong PIN "0000"
- Expected: Error message displayed, remain on lock screen
- Status: Pass

Test Case 5: PIN Backspace Functionality
- Input: Enter "123", press backspace, enter "4"
- Expected: Final PIN is "124"
- Status: Pass
```

**Add Google Sheets Integration Tests:**
```
Test Case 6: Add Product to Google Sheets
- Input: Add product "Test Medicine", category "Tablets", price 50, qty 100
- Expected: Product appears in Products sheet with unique ID
- Status: Pass

Test Case 7: Retrieve Products from Sheets
- Input: Open View Products screen
- Expected: All 851 products load from Google Sheets
- Status: Pass

Test Case 8: Create Transaction in Sheets
- Input: Process sale of 2 units of a product
- Expected: New row in Transactions sheet with correct timestamp
- Status: Pass

Test Case 9: Offline Behavior
- Input: Disable internet, attempt to load products
- Expected: Error message or loading indicator (graceful failure)
- Status: [To be tested]
```

---

## 9. FILES GENERATED FOR DOCUMENTATION

### Visual Assets Created

1. **pin_setup_screen.png**
   - Shows PIN setup interface with numeric keypad
   - Includes confirmation flow description
   - Use in: Screen designs section

2. **pin_lock_screen.png**
   - Shows authentication screen with error message
   - Includes validation flow description
   - Use in: Screen designs section

3. **home_screen_updated.png**
   - Updated home screen mockup
   - Shows 2×2 navigation card layout
   - Use in: Screen designs section

4. **google_sheets_database_uml.png**
   - Entity Relationship Diagram for Google Sheets
   - Shows Products and Transactions sheet structure
   - Includes storage location and statistics
   - Use in: Database structure section

5. **google_sheets_architecture.png**
   - Complete system architecture diagram
   - Shows Flutter app, SheetsService, Google Cloud, data flow
   - Includes security and authentication details
   - Use in: System architecture section

---

## 10. CRITERION B SECTIONS CHECKLIST

### Sections Requiring Updates:

- [x] **Record of Tasks**: Add tasks for Google Sheets migration and PIN security
- [x] **Overview Diagram**: Replace with `google_sheets_architecture.png`
- [x] **System Flowchart**: Update to include PIN validation flow
- [x] **Database Structure**: Replace with `google_sheets_database_uml.png`
- [x] **Screen Designs**: Add PIN setup and lock screens
- [x] **Data Storage**: Update from SQLite to Google Sheets
- [x] **Dependencies**: Update pubspec.yaml section
- [x] **Testing**: Add PIN and Google Sheets test cases
- [x] **Security**: Add new section on PIN and cloud authentication

### Sections to Remove:
- [ ] **Import/Export Feature**: No longer applicable (data already in Sheets)

---

## 11. KEY TERMINOLOGY CHANGES

### Find and Replace Throughout Document:

| Old Term | New Term |
|----------|----------|
| SQLite database | Google Sheets database |
| Local storage | Cloud storage |
| DatabaseHelper | SheetsService |
| database file | spreadsheet |
| Local CRUD operations | Google Sheets API operations |
| sqflite package | gsheets package |
| Offline-first | Cloud-based with internet required |

---

## 12. SUMMARY FOR EXAMINER

**Add Executive Summary:**
```
Implementation Changes Summary:

This pharmacy inventory management application has been designed with
modern cloud-based architecture:

1. Data Storage: Google Sheets cloud database instead of local SQLite
   - Enables remote access and automatic backup
   - Facilitates easy data analysis and export
   - 851 products and 2,000 transactions with realistic data

2. Security: 4-digit PIN authentication system
   - Required on every app launch
   - Protects sensitive pharmacy data
   - Stored securely using shared_preferences

3. Integration: Google Cloud Platform
   - Service account authentication
   - OAuth 2.0 secure access
   - Real-time data synchronization

This approach provides a scalable, secure, and accessible solution
for pharmacy inventory management while maintaining simplicity in
the user interface.
```

---

## END OF UPDATES DOCUMENT

All visual assets have been generated and are ready for inclusion in
the updated Criterion B document.
