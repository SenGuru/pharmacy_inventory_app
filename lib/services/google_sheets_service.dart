import 'package:gsheets/gsheets.dart';

class GoogleSheetsService {
  static const _spreadsheetId = '1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM';

  // Since your sheet is public with editor access, we use a simple credentials approach
  // For public sheets, gsheets package can work without OAuth
  static const _credentials = r'''
  {
    "type": "service_account",
    "project_id": "pharmacy-inventory",
    "private_key_id": "dummy",
    "private_key": "-----BEGIN PRIVATE KEY-----\nDUMMY\n-----END PRIVATE KEY-----\n",
    "client_email": "dummy@pharmacy-inventory.iam.gserviceaccount.com",
    "client_id": "dummy",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/dummy"
  }
  ''';

  static GoogleSheetsService? _instance;
  static GSheets? _gsheets;
  static Spreadsheet? _spreadsheet;
  static Worksheet? _productsSheet;
  static Worksheet? _transactionsSheet;

  bool _isInitialized = false;

  GoogleSheetsService._();

  static GoogleSheetsService get instance {
    _instance ??= GoogleSheetsService._();
    return _instance!;
  }

  Future<bool> init() async {
    if (_isInitialized) return true;

    try {
      _gsheets = GSheets(_credentials);
      _spreadsheet = await _gsheets!.spreadsheet(_spreadsheetId);

      // Get sheets by title
      _productsSheet = _spreadsheet!.worksheetByTitle('Products');
      _transactionsSheet = _spreadsheet!.worksheetByTitle('Transactions');

      if (_productsSheet == null || _transactionsSheet == null) {
        print('Error: Could not find Products or Transactions sheet');
        return false;
      }

      _isInitialized = true;
      print('Google Sheets initialized successfully');
      return true;
    } catch (e) {
      print('Error initializing Google Sheets: $e');
      return false;
    }
  }

  // Products operations
  Future<List<Map<String, dynamic>>> getAllProducts() async {
    try {
      if (!_isInitialized) await init();

      var rows = await _productsSheet!.values.allRows();
      if (rows.isEmpty) return [];

      // Skip header row
      var dataRows = rows.skip(1).toList();
      List<Map<String, dynamic>> products = [];

      for (int i = 0; i < dataRows.length; i++) {
        var row = dataRows[i];
        if (row.isEmpty || (row.length >= 1 && row[0].isEmpty)) continue;

        products.add({
          'id': i + 1, // Row number (1-based, excluding header)
          'name': row.length > 0 ? row[0] : '',
          'quantity': row.length > 1 ? int.tryParse(row[1].toString()) ?? 0 : 0,
          'price': row.length > 2 ? double.tryParse(row[2].toString()) ?? 0.0 : 0.0,
          'category': row.length > 3 ? row[3] : '',
          'last_updated': row.length > 4 ? row[4] : DateTime.now().toString(),
        });
      }

      return products;
    } catch (e) {
      print('Error getting all products: $e');
      return [];
    }
  }

  Future<int> insertProduct(Map<String, dynamic> product) async {
    try {
      if (!_isInitialized) await init();

      var row = [
        product['name'] ?? '',
        product['quantity']?.toString() ?? '0',
        product['price']?.toString() ?? '0.0',
        product['category'] ?? '',
        product['last_updated'] ?? DateTime.now().toString(),
      ];

      await _productsSheet!.values.appendRow(row);

      // Return the new row number
      var allRows = await _productsSheet!.values.allRows();
      return allRows.length - 1; // Subtract 1 for header
    } catch (e) {
      print('Error inserting product: $e');
      return -1;
    }
  }

  Future<int> updateProduct(Map<String, dynamic> product) async {
    try {
      if (!_isInitialized) await init();

      int productId = product['id'];
      int rowIndex = productId + 1; // +1 because row 1 is header

      var row = [
        product['name'] ?? '',
        product['quantity']?.toString() ?? '0',
        product['price']?.toString() ?? '0.0',
        product['category'] ?? '',
        DateTime.now().toString(),
      ];

      await _productsSheet!.values.insertRow(rowIndex, row);
      return 1;
    } catch (e) {
      print('Error updating product: $e');
      return 0;
    }
  }

  Future<int> deleteProduct(int id) async {
    try {
      if (!_isInitialized) await init();

      int rowIndex = id + 1; // +1 because row 1 is header
      await _productsSheet!.deleteRow(rowIndex);
      return 1;
    } catch (e) {
      print('Error deleting product: $e');
      return 0;
    }
  }

  // Transactions operations
  Future<List<Map<String, dynamic>>> getAllTransactions() async {
    try {
      if (!_isInitialized) await init();

      var rows = await _transactionsSheet!.values.allRows();
      if (rows.isEmpty) return [];

      // Skip header row
      var dataRows = rows.skip(1).toList();
      List<Map<String, dynamic>> transactions = [];

      // Get products to join product names
      var products = await getAllProducts();
      var productsMap = {for (var p in products) p['id']: p};

      for (int i = 0; i < dataRows.length; i++) {
        var row = dataRows[i];
        if (row.isEmpty || (row.length >= 1 && row[0].isEmpty)) continue;

        int productId = int.tryParse(row[0].toString()) ?? 0;
        var productName = productsMap[productId]?['name'] ?? 'Unknown';

        transactions.add({
          'id': i + 1,
          'product_id': productId,
          'quantity_sold': row.length > 1 ? int.tryParse(row[1].toString()) ?? 0 : 0,
          'total_amount': row.length > 2 ? double.tryParse(row[2].toString()) ?? 0.0 : 0.0,
          'transaction_date': row.length > 3 ? row[3] : DateTime.now().toString(),
          'product_name': productName,
        });
      }

      // Sort by date descending
      transactions.sort((a, b) => b['transaction_date'].compareTo(a['transaction_date']));

      return transactions;
    } catch (e) {
      print('Error getting all transactions: $e');
      return [];
    }
  }

  Future<int> insertTransaction(Map<String, dynamic> transaction) async {
    try {
      if (!_isInitialized) await init();

      int productId = transaction['product_id'];
      int quantitySold = transaction['quantity_sold'];

      // Get current product
      var products = await getAllProducts();
      var product = products.firstWhere(
        (p) => p['id'] == productId,
        orElse: () => {},
      );

      if (product.isEmpty) {
        print('Product not found');
        return -1;
      }

      int currentQty = product['quantity'];
      if (currentQty < quantitySold) {
        print('Insufficient stock');
        return -1;
      }

      // Update product quantity
      product['quantity'] = currentQty - quantitySold;
      product['last_updated'] = DateTime.now().toString();
      await updateProduct(product);

      // Add transaction
      var row = [
        transaction['product_id']?.toString() ?? '',
        transaction['quantity_sold']?.toString() ?? '0',
        transaction['total_amount']?.toString() ?? '0.0',
        transaction['transaction_date'] ?? DateTime.now().toString(),
      ];

      await _transactionsSheet!.values.appendRow(row);

      return 1;
    } catch (e) {
      print('Error inserting transaction: $e');
      return -1;
    }
  }

  Future<int> getTransactionCount() async {
    try {
      if (!_isInitialized) await init();
      var rows = await _transactionsSheet!.values.allRows();
      return rows.length - 1; // Subtract header
    } catch (e) {
      print('Error getting transaction count: $e');
      return 0;
    }
  }
}
