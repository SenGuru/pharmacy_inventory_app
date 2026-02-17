// sheets_service.dart - this handles all the google sheets stuff
// i switched from sqlite to google sheets bc its easier for the client to see data
// took forever to figure out how to connect lol

import 'package:gsheets/gsheets.dart';

class SheetsService {
  // spreadsheet id from the url
  static const _spreadsheetId = '1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM';

  // credentials json from google cloud - DO NOT SHARE
  static const _credentials = r'''
{
  "type": "service_account",
  "project_id": "ibcsia-477017",
  "private_key_id": "b733f745eb78f5c6d37ea1e546458799f1404622",
  "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQDXRhB9jBdwjOsh\nkVXd+9+0Yw+8oAjVG5w8dZVLN1sNdOq5mwRLi/zJtoPbNHgL2MjdWOfxqwju65+h\nXT0Y7YgthqtilXdBiBrRKG9necglZgBEy69aABDBas07bYehMhwjAHVETwbGWuzr\nUJEWT8w60xfDdw2yaxB0SjF5kCNaC0i6WOT2RzF7fJpUlo38mF1BRbA3FLwtNF1d\ncGdfXQvMw9Ye3R6mk8ISJ7xQyYfFT1VGcXl4IB/6RaaqejmgooFjtZ8xwg0nSciv\nzw+DSkqOc5bv5qH4janXRyy/S26//aoPCs0pqsJYo0fpDAD2y122LOes+E48eaED\n01L2ger3AgMBAAECggEATjtLldx5zjCf6GCBJH06pDrVxrYfz5ZLllsiyKVSxRam\nkJHpoyy5znIyA9DTCXccM/hxvgzqX60oI0OXhv4XXXgRw29O2fVEzZrUtXV3y0OA\nuH+O93WLoUaXU8/vmKB1wjCR7SOM8jur2q46M7IHJZ9+BM44n4yx+5jU1vkPJ9LD\nylUAZvLfVQGboXL9WaIwxeCGtuKduUOogPTnr1dNfdt6ydsRbccvm5WqCm9ZTf5e\niVPpaX0ybNOh0X8YaN+W/F1M2UXXHRgq/rPdcNlJotpb0hs/ACqAkDnT9vwxJGyg\n7bmaq5JqD5ZSrDJKBYoilMUeJPj7niJo3fOqEEvx2QKBgQD+fpHmTJZEvlP6tQnH\n9uyxjwu108pDYV9k9pheczpvyCiUC/i6AhwurT4AsM6FamaNoqQmZkZMnFvffZqw\npSt8z+FnbOn7+gQYL6THjqUG4M1yNchm1iAjvYHuVzYVfJ9FBptV6h4xzqGhYYVP\n24sOGmHvT4aVkRM2VOU/mDkcHwKBgQDYjBhQDF40NvW+DBiLARdVCcns+sgabu+t\npyp+PlOPvxgOWiMX71ekY/22s20mDyImyVvtSjjYrpELcfp9JIwJ7O2yGc5ntK7n\nU5i39jUCR+JiLxd8JPxsBYEzlaFFPf8sE4yjqn0NdlOY0awQL++JlWEHyeS0yxZe\nugngnNZWKQKBgQCCTyK7rll/J4lupMY2WowFur3/Q0ucxr4Gv3FzY0L3u6BzddHM\nxInTqKdHyUBl9f4+5ZlxhArY7XLpc7ICYwBqbzL2N0Fz4Se5jqOr/rEnXXI02a8c\nYOWiB0YBWSx7Qg13VZOyISeGz0vZi0qsgjioZv/gfnLmIJuaxUuBDZuodwKBgAUe\nQpDZyfw39FT6mjXm37NN2Oz1/HbLenTDR7jWJkl2fc4RCVVOfebPyjZgRUsp/mem\nSLryDyfn8Fux5PbCP2EYrYGRJJTE64FiM3Ddq+ES6+HgNRDlGuY+txAOEFK/pWFY\nUPGpXO1Nh6pMAmIbj/DTjAiQGAzB5BR3Fzas3lAJAoGBAM/o9Hmm2epiYNJNP4Wo\n7r3aWyqpar+hcx5jMnGsVPwas0zzm9CQx9MboCNiAchPUxerG/kU/vKNiK6mDAId\nneB2ItuevPFgHuCjeRG4IHmYN7iqb5w5dGBDLRSLrFI5177c7QE+68KawNnhCn3P\nJaf1ouBRhnVXkG199CkIS56M\n-----END PRIVATE KEY-----\n",
  "client_email": "pharmacy-app@ibcsia-477017.iam.gserviceaccount.com",
  "client_id": "116911935429219075722",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/pharmacy-app%40ibcsia-477017.iam.gserviceaccount.com",
  "universe_domain": "googleapis.com"
}
''';

  // singleton stuff - only one instance
  static SheetsService? _instance;
  static SheetsService get instance {
    if (_instance == null) {
      _instance = SheetsService._();
    }
    return _instance!;
  }
  SheetsService._();

  // google sheets variables
  GSheets? _gsheets;
  Spreadsheet? _spreadsheet;
  Worksheet? _productsSheet;
  Worksheet? _transactionsSheet;

  bool _initialized = false;
  var temp; // temp variable for debugging

  // initialize connection to google sheets
  Future<bool> init() async {
    if (_initialized == true) {
      return true; // already connected
    }

    try {
      print('Connecting to Google Sheets...');
      _gsheets = GSheets(_credentials);
      _spreadsheet = await _gsheets!.spreadsheet(_spreadsheetId);

      // get the worksheets
      _productsSheet = _spreadsheet!.worksheetByTitle('Products');
      _transactionsSheet = _spreadsheet!.worksheetByTitle('Transactions');

      // check if sheets exist
      if (_productsSheet == null) {
        print('ERROR: Products sheet not found!');
        return false;
      }
      if (_transactionsSheet == null) {
        print('ERROR: Transactions sheet not found!');
        return false;
      }

      _initialized = true;
      print('Connected to Google Sheets successfully!');
      return true;
    } catch (e) {
      print('ERROR connecting to sheets: $e');
      return false;
    }
  }

  // get all products from sheet
  Future<List<Map<String, dynamic>>> getAllProducts() async {
    try {
      // make sure we're connected first
      if (_initialized == false) {
        bool ok = await init();
        if (ok == false) {
          return []; // return empty if cant connect
        }
      }

      // get all rows from sheet
      var allRows = await _productsSheet!.values.allRows();
      print('got ${allRows.length} rows from products sheet');

      // check if empty or just header
      if (allRows.isEmpty) {
        return [];
      }
      if (allRows.length == 1) {
        return []; // only header row
      }

      // skip header row and process data
      List<Map<String, dynamic>> products = [];
      for (int i = 1; i < allRows.length; i++) {
        var row = allRows[i];

        // skip empty rows
        if (row.isEmpty) continue;
        if (row[0].toString().isEmpty || row[0].toString() == '') continue;

        // create product map
        var product = {
          'id': i, // row number is the id (1-indexed after header)
          'name': row.length > 0 ? row[0].toString() : '',
          'quantity': row.length > 1 ? int.tryParse(row[1].toString()) ?? 0 : 0,
          'price': row.length > 2 ? double.tryParse(row[2].toString()) ?? 0.0 : 0.0,
          'category': row.length > 3 ? row[3].toString() : '',
          'last_updated': row.length > 4 ? row[4].toString() : DateTime.now().toString(),
        };

        products.add(product);
      }

      return products;
    } catch (e) {
      print('ERROR getting products: $e');
      return [];
    }
  }

  // add new product to sheet
  Future<int> insertProduct(Map<String, dynamic> product) async {
    try {
      if (_initialized == false) {
        bool ok = await init();
        if (!ok) return -1;
      }

      // create row data array
      var rowData = [
        product['name']?.toString() ?? '',
        product['quantity']?.toString() ?? '0',
        product['price']?.toString() ?? '0.0',
        product['category']?.toString() ?? '',
        product['last_updated']?.toString() ?? DateTime.now().toString(),
      ];

      print('Adding product: ${rowData}');

      // append to sheet
      bool success = await _productsSheet!.values.appendRow(rowData);

      if (success) {
        // get the new id (row count - 1 for header)
        var rows = await _productsSheet!.values.allRows();
        int newId = rows.length - 1;
        print('Product added with id: $newId');
        return newId;
      } else {
        print('Failed to add product');
        return -1;
      }
    } catch (e) {
      print('ERROR inserting product: $e');
      return -1;
    }
  }

  // update existing product
  Future<int> updateProduct(Map<String, dynamic> product) async {
    try {
      if (_initialized == false) {
        bool ok = await init();
        if (!ok) return 0;
      }

      int id = product['id'];
      int rowNum = id + 1; // +1 because of header row

      print('Updating product at row $rowNum');

      // create updated row
      var rowData = [
        product['name']?.toString() ?? '',
        product['quantity']?.toString() ?? '0',
        product['price']?.toString() ?? '0.0',
        product['category']?.toString() ?? '',
        DateTime.now().toString(), // update timestamp
      ];

      // insert at specific row (replaces existing)
      bool success = await _productsSheet!.values.insertRow(rowNum, rowData);

      if (success) {
        print('Product updated successfully');
        return 1;
      } else {
        print('Failed to update product');
        return 0;
      }
    } catch (e) {
      print('ERROR updating product: $e');
      return 0;
    }
  }

  // delete product by id
  Future<int> deleteProduct(int id) async {
    try {
      if (_initialized == false) {
        bool ok = await init();
        if (!ok) return 0;
      }

      int rowNum = id + 1; // +1 for header
      print('Deleting product at row $rowNum');

      bool success = await _productsSheet!.deleteRow(rowNum);

      if (success) {
        print('Product deleted');
        return 1;
      } else {
        print('Failed to delete');
        return 0;
      }
    } catch (e) {
      print('ERROR deleting product: $e');
      return 0;
    }
  }

  // get all transactions
  Future<List<Map<String, dynamic>>> getAllTransactions() async {
    try {
      if (_initialized == false) {
        bool ok = await init();
        if (!ok) return [];
      }

      var allRows = await _transactionsSheet!.values.allRows();
      print('got ${allRows.length} rows from transactions sheet');

      if (allRows.isEmpty || allRows.length == 1) {
        return [];
      }

      // get products to lookup names
      var products = await getAllProducts();
      // create map for quick lookup
      Map<int, Map<String, dynamic>> productsById = {};
      for (var p in products) {
        productsById[p['id']] = p;
      }

      List<Map<String, dynamic>> transactions = [];

      for (int i = 1; i < allRows.length; i++) {
        var row = allRows[i];

        if (row.isEmpty) continue;
        if (row[0].toString().isEmpty) continue;

        int productId = int.tryParse(row[0].toString()) ?? 0;

        // lookup product name
        String productName = 'Unknown Product';
        if (productsById.containsKey(productId)) {
          productName = productsById[productId]!['name'] ?? 'Unknown';
        }

        var transaction = {
          'id': i,
          'product_id': productId,
          'quantity_sold': row.length > 1 ? int.tryParse(row[1].toString()) ?? 0 : 0,
          'total_amount': row.length > 2 ? double.tryParse(row[2].toString()) ?? 0.0 : 0.0,
          'transaction_date': row.length > 3 ? row[3].toString() : DateTime.now().toString(),
          'product_name': productName,
        };

        transactions.add(transaction);
      }

      // sort by date newest first
      transactions.sort((a, b) {
        String dateA = a['transaction_date'].toString();
        String dateB = b['transaction_date'].toString();
        return dateB.compareTo(dateA);
      });

      return transactions;
    } catch (e) {
      print('ERROR getting transactions: $e');
      return [];
    }
  }

  // insert new transaction (sale)
  Future<int> insertTransaction(Map<String, dynamic> transaction) async {
    try {
      if (_initialized == false) {
        bool ok = await init();
        if (!ok) return -1;
      }

      int productId = transaction['product_id'];
      int qtySold = transaction['quantity_sold'];

      print('Processing sale: product $productId, qty $qtySold');

      // first check if we have enough stock
      var products = await getAllProducts();
      Map<String, dynamic>? product;

      // find the product
      for (int i = 0; i < products.length; i++) {
        if (products[i]['id'] == productId) {
          product = products[i];
          break;
        }
      }

      if (product == null) {
        print('ERROR: Product not found');
        return -1;
      }

      int currentStock = product['quantity'] ?? 0;
      if (currentStock < qtySold) {
        print('ERROR: Not enough stock. Have $currentStock, need $qtySold');
        return -1;
      }

      // update the product stock
      int newStock = currentStock - qtySold;
      product['quantity'] = newStock;
      product['last_updated'] = DateTime.now().toString();

      int updateResult = await updateProduct(product);
      if (updateResult == 0) {
        print('ERROR: Failed to update stock');
        return -1;
      }

      print('Stock updated: $currentStock -> $newStock');

      // now add the transaction
      var rowData = [
        transaction['product_id'].toString(),
        transaction['quantity_sold'].toString(),
        transaction['total_amount'].toString(),
        transaction['transaction_date']?.toString() ?? DateTime.now().toString(),
      ];

      bool success = await _transactionsSheet!.values.appendRow(rowData);

      if (success) {
        print('Transaction recorded successfully');
        return 1;
      } else {
        print('ERROR: Failed to record transaction');
        return -1;
      }
    } catch (e) {
      print('ERROR inserting transaction: $e');
      return -1;
    }
  }

  // get transaction count
  Future<int> getTransactionCount() async {
    try {
      if (_initialized == false) {
        bool ok = await init();
        if (!ok) return 0;
      }

      var rows = await _transactionsSheet!.values.allRows();
      int count = rows.length - 1; // minus header
      if (count < 0) count = 0;
      return count;
    } catch (e) {
      print('ERROR getting transaction count: $e');
      return 0;
    }
  }

  // these are for compatibility with old sqlite code
  // TODO: remove these later maybe
  Future<Database?> get database async => null;
  Future<Database?> get db async => null;

  getAllProductsWithoutOrder() async {
    return await getAllProducts();
  }

  deleteProductByName(String name) async {
    var products = await getAllProducts();
    for (var p in products) {
      if (p['name'] == name) {
        await deleteProduct(p['id']);
        break;
      }
    }
  }

  Future close() async {
    // nothing to close for sheets
  }

  closeDb() {
    // nothing to do
  }
}

// dummy class for compatibility
class Database {}
