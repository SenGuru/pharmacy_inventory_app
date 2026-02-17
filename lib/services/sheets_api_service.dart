import 'dart:convert';
import 'package:http/http.dart' as http;

class SheetsApiService {
  static const String spreadsheetId = '1IWa3LaM7Iryfv6h379DGvwyhWD67NWh63jrp1y4qRAM';
  static const String apiKey = 'AIzaSyDummy'; // We'll use public access without API key first

  static SheetsApiService? _instance;
  static SheetsApiService get instance {
    _instance ??= SheetsApiService._();
    return _instance!;
  }

  SheetsApiService._();

  // Base URL for Google Sheets API v4
  String get baseUrl => 'https://sheets.googleapis.com/v4/spreadsheets/$spreadsheetId';

  // Get all products from Products sheet
  Future<List<Map<String, dynamic>>> getAllProducts() async {
    try {
      final url = Uri.parse('$baseUrl/values/Products!A2:F?majorDimension=ROWS');
      final response = await http.get(url);

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        final rows = data['values'] as List?;

        if (rows == null || rows.isEmpty) return [];

        List<Map<String, dynamic>> products = [];
        for (int i = 0; i < rows.length; i++) {
          var row = rows[i] as List;
          if (row.isEmpty) continue;

          products.add({
            'id': i + 1,
            'name': row.length > 0 ? row[0] : '',
            'quantity': row.length > 1 ? int.tryParse(row[1].toString()) ?? 0 : 0,
            'price': row.length > 2 ? double.tryParse(row[2].toString()) ?? 0.0 : 0.0,
            'category': row.length > 3 ? row[3] : '',
            'last_updated': row.length > 4 ? row[4] : DateTime.now().toString(),
          });
        }

        return products;
      } else {
        print('Error: ${response.statusCode} - ${response.body}');
        return [];
      }
    } catch (e) {
      print('Error getting products: $e');
      return [];
    }
  }

  // Get all transactions from Transactions sheet
  Future<List<Map<String, dynamic>>> getAllTransactions() async {
    try {
      final url = Uri.parse('$baseUrl/values/Transactions!A2:D?majorDimension=ROWS');
      final response = await http.get(url);

      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        final rows = data['values'] as List?;

        if (rows == null || rows.isEmpty) return [];

        // Get products to join names
        var products = await getAllProducts();
        var productsMap = {for (var p in products) p['id']: p};

        List<Map<String, dynamic>> transactions = [];
        for (int i = 0; i < rows.length; i++) {
          var row = rows[i] as List;
          if (row.isEmpty) continue;

          int productId = int.tryParse(row[0].toString()) ?? 0;
          var productName = productsMap[productId]?['name'] ?? 'Unknown Product';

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
        transactions.sort((a, b) =>
          b['transaction_date'].toString().compareTo(a['transaction_date'].toString())
        );

        return transactions;
      } else {
        print('Error: ${response.statusCode} - ${response.body}');
        return [];
      }
    } catch (e) {
      print('Error getting transactions: $e');
      return [];
    }
  }

  // Insert product - NOTE: Google Sheets API v4 needs write permissions
  // For now, this is a placeholder. We'll handle writes differently
  Future<int> insertProduct(Map<String, dynamic> product) async {
    print('Insert product not yet implemented for read-only API');
    return -1;
  }

  Future<int> updateProduct(Map<String, dynamic> product) async {
    print('Update product not yet implemented for read-only API');
    return 0;
  }

  Future<int> deleteProduct(int id) async {
    print('Delete product not yet implemented for read-only API');
    return 0;
  }

  Future<int> insertTransaction(Map<String, dynamic> transaction) async {
    print('Insert transaction not yet implemented for read-only API');
    return -1;
  }

  Future<int> getTransactionCount() async {
    var transactions = await getAllTransactions();
    return transactions.length;
  }
}
