// transaction.dart - transaction model class
// represents a sale/transaction in the system
// linked to product by product_id (foreign key)

class TransactionModel {
  int? id;                  // transaction id
  int product_id;           // which product was sold (foreign key)
  int quantitySold;         // how many units sold
  double totalAmount;       // total price (qty * unit price)
  String transaction_date;  // when the sale happened
  String? productName;      // product name (joined from products table)

  // constructor with required and optional params
  TransactionModel({
    this.id,
    required this.product_id,
    required this.quantitySold,
    required this.totalAmount,
    required this.transaction_date,
    this.productName,
  });

  // convert to map for database
  Map<String, dynamic> toMap() {
    Map<String, dynamic> data = {};
    data['id'] = id;
    data['product_id'] = product_id;
    data['quantity_sold'] = quantitySold;
    data['total_amount'] = totalAmount;
    data['transaction_date'] = transaction_date;
    // note: productName not stored, its joined when reading
    return data;
  }

  // create from database map
  factory TransactionModel.fromMap(Map<String, dynamic> map) {
    return TransactionModel(
      id: map['id'],
      product_id: map['product_id'],
      quantitySold: map['quantity_sold'],
      totalAmount: map['total_amount'].toDouble(),
      transaction_date: map['transaction_date'],
      productName: map['product_name'], // this comes from join
    );
  }

  // get formatted amount string
  String getAmountString() {
    return '\$${totalAmount.toStringAsFixed(2)}';
  }

  // get just the date part (no time)
  String getDateOnly() {
    String dateStr = transaction_date.split(' ')[0];
    return dateStr;
  }
}
