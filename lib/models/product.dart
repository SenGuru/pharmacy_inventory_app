// product.dart - this is the product class
// stores all info about a product in inventory

class Product {
  int? id;              // unique identifier (row number in sheets)
  String name;          // product name
  int quantity;         // how many in stock
  double price;         // price per unit in dollars
  String? category;     // category like "Medicine", "Vitamins" etc
  String? last_updated; // when it was last modified

  // constructor
  Product({
    this.id,
    required this.name,
    required this.quantity,
    required this.price,
    this.category,
    this.last_updated,
  });

  // convert to map for storing in database
  // this is needed because sqflite/sheets uses maps
  Map<String, dynamic> toMap() {
    var map = <String, dynamic>{};
    map['id'] = id;
    map['name'] = name;
    map['quantity'] = quantity;
    map['price'] = price;
    map['category'] = category ?? '';
    map['last_updated'] = last_updated ?? DateTime.now().toString();
    return map;
  }

  // create product object from map (from database)
  // factory constructor - learned this from flutter docs
  factory Product.fromMap(Map<String, dynamic> map) {
    Product p = Product(
      id: map['id'],
      name: map['name'],
      quantity: map['quantity'],
      price: map['price'].toDouble(),
      category: map['category'],
      last_updated: map['last_updated'],
    );
    return p;
  }

  // helper method to check if stock is low
  bool isLowStock() {
    if (quantity <= 10) {
      return true;
    } else {
      return false;
    }
  }

  // helper to get formatted price string
  String getPriceString() {
    return '\$${price.toStringAsFixed(2)}';
  }
}
