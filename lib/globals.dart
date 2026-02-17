// globals.dart - global variables used across the app
// easier than passing everything around lol

import 'models/product.dart';

// cached products list - updated when products change
List<Product> globalProductsList = [];

// user info - hardcoded for now, might add login later
String currentUser = "Rajesh";
bool isLoggedIn = true;

// shopping cart count - not really using this yet
int cartCount = 0;

// total revenue tracker - updated from transactions
double totalRevenue = 0.0;

// temp variables for debugging and stuff
var temp;
var temp2;
var lastSelectedProduct;

// app settings
int lowStockThreshold = 10; // products with qty <= this are "low stock"
String currencySymbol = '\$';

// helper function to format currency
String formatCurrency(double amount) {
  return '$currencySymbol${amount.toStringAsFixed(2)}';
}

// helper to format date
String formatDate(String dateStr) {
  // just return date part without time
  if (dateStr.contains(' ')) {
    return dateStr.split(' ')[0];
  }
  return dateStr;
}
