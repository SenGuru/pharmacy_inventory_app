// database_helper.dart
// this is a wrapper class that calls the sheets service
// originally used SQLite but switched to Google Sheets
// keeping this layer so i dont have to change all screens

export 'services/sheets_service.dart';

import 'services/sheets_service.dart';

class DatabaseHelper {
  // singleton pattern - only one instance
  static final DatabaseHelper instance = DatabaseHelper._init();
  DatabaseHelper._init();

  // these are for old sqlite compatibility
  Future<Database?> get database async => await SheetsService.instance.db;
  Future<Database?> get db async => await SheetsService.instance.db;

  // not used anymore but keeping just in case
  Future<Database> _initDB(String filepath) async {
    return Database();
  }

  // was for creating tables in sqlite
  Future _createDB(Database db, int version) async {
    // not needed for google sheets
  }

  // ============ PRODUCT OPERATIONS ============

  // add new product
  Future<int> insertProduct(Map<String, dynamic> product) async {
    print('DatabaseHelper: inserting product');
    var result = await SheetsService.instance.insertProduct(product);
    return result;
  }

  // get all products
  Future<List<Map<String, dynamic>>> getAllProducts() async {
    print('DatabaseHelper: getting all products');
    var products = await SheetsService.instance.getAllProducts();
    return products;
  }

  // same as above but different name (for compatibility)
  getAllProductsWithoutOrder() async {
    return await SheetsService.instance.getAllProductsWithoutOrder();
  }

  // update existing product
  Future<int> updateProduct(Map<String, dynamic> product) async {
    print('DatabaseHelper: updating product id ${product['id']}');
    var result = await SheetsService.instance.updateProduct(product);
    return result;
  }

  // delete product by id
  Future<int> deleteProduct(int id) async {
    print('DatabaseHelper: deleting product id $id');
    var result = await SheetsService.instance.deleteProduct(id);
    return result;
  }

  // delete by name (not really used)
  deleteProductByName(String name) {
    SheetsService.instance.deleteProductByName(name);
  }

  // ============ TRANSACTION OPERATIONS ============

  // add new transaction/sale
  Future<int> insertTransaction(Map<String, dynamic> transaction) async {
    print('DatabaseHelper: inserting transaction');
    var result = await SheetsService.instance.insertTransaction(transaction);
    return result;
  }

  // get all transactions
  Future<List<Map<String, dynamic>>> getAllTransactions() async {
    print('DatabaseHelper: getting all transactions');
    var transactions = await SheetsService.instance.getAllTransactions();
    return transactions;
  }

  // get count
  getTransactionCount() async {
    return await SheetsService.instance.getTransactionCount();
  }

  // ============ CLEANUP ============

  Future close() async {
    await SheetsService.instance.close();
  }

  closeDb() {
    SheetsService.instance.closeDb();
  }
}
