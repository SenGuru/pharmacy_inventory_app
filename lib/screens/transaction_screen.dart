// transaction_screen.dart - record a new sale

import 'package:flutter/material.dart';
import '../database_helper.dart';
import '../models/product.dart';
import '../models/transaction.dart';
import '../globals.dart';

class TransactionScreen extends StatefulWidget {
  TransactionScreen({Key? key}) : super(key: key);

  @override
  _TransactionScreenState createState() => _TransactionScreenState();
}

class _TransactionScreenState extends State<TransactionScreen> {
  List<Product> products = [];
  Product? selectedProduct;
  final quantityController = TextEditingController();
  double totalAmount = 0.0;
  DatabaseHelper db = DatabaseHelper.instance;
  bool _isProcessing = false;

  @override
  void initState() {
    super.initState();
    _loadProducts();
    totalRevenue = 0;
  }

  Future<void> _loadProducts() async {
    final data = await DatabaseHelper.instance.getAllProducts();
    setState(() {
      products = [];
      for(var i = 0; i < data.length; i++){
        products.add(Product.fromMap(data[i]));
      }
    });
  }

  void _calculateTotal() {
    if (selectedProduct != null) {
      if(quantityController.text.isNotEmpty) {
        int? qty = int.tryParse(quantityController.text);
        if(qty != null) {
          setState(() {
            totalAmount = qty * selectedProduct!.price;
          });
        } else {
          totalAmount = 0;
        }
      } else {
        setState(() {
          totalAmount = 0.0;
        });
      }
    }
  }

  void _processTransaction() async {
    setState(() {
      _isProcessing = true;
    });

    if (selectedProduct == null) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Please select a product')),
      );
      _isProcessing = false;
      setState(() {});
      return;
    }

    if (quantityController.text.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Please enter quantity')),
      );
      setState(() {
        _isProcessing = false;
      });
      return;
    }

    int qty = 0;
    try {
      qty = int.parse(quantityController.text);
    } catch(e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Invalid quantity')),
      );
      _isProcessing = false;
      setState(() {});
      return;
    }

    if (qty <= 0) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Enter valid quantity')),
      );
      _isProcessing = false;
      setState(() {});
      return;
    }

    // check if enough stock available
    if (qty > selectedProduct!.quantity) {
      showDialog(
        context: context,
        builder: (_) => AlertDialog(
          title: Text('Insufficient Stock'),
          content: Text('Only ${selectedProduct!.quantity} items available'),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(context),
              child: Text('OK'),
            ),
          ],
        ),
      );
      _isProcessing = false;
      setState(() {});
      return;
    }

    final transaction = TransactionModel(
      product_id: selectedProduct!.id!,
      quantitySold: qty,
      totalAmount: totalAmount,
      transaction_date: DateTime.now().toString(),
    );

    db.insertTransaction(transaction.toMap()).then((result) {
      if (result != -1) {
        totalRevenue += totalAmount;
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Transaction successful')),
        );
        Navigator.pop(context);
      } else {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Transaction failed')),
        );
      }
      _isProcessing = false;
      setState(() {});
    });
  }

  @override
  void dispose() {
    quantityController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('New Transaction'),
        backgroundColor: Colors.purple,
      ),
      body: _isProcessing
          ? Center(child: CircularProgressIndicator())
          : SingleChildScrollView(
              padding: EdgeInsets.all(16.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  DropdownButtonFormField<Product>(
                    value: selectedProduct,
                    decoration: InputDecoration(
                      labelText: 'Select Product',
                      border: OutlineInputBorder(),
                    ),
                    items: products.map((Product product) {
                      return DropdownMenuItem<Product>(
                        value: product,
                        child: Text('${product.name} (Stock: ${product.quantity})'),
                      );
                    }).toList(),
                    onChanged: (Product? newValue) {
                      setState(() {
                        selectedProduct = newValue;
                        _calculateTotal();
                      });
                    },
                  ),
                  SizedBox(height: 16),
                  selectedProduct != null
                      ? Card(
                          child: Padding(
                            padding: EdgeInsets.all(12.0),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text('Price per unit: ₹${selectedProduct!.price.toStringAsFixed(2)}'),
                                Text('Available stock: ${selectedProduct!.quantity}'),
                              ],
                            ),
                          ),
                        )
                      : Container(),
                  SizedBox(height: 16),
                  TextField(
                    controller: quantityController,
                    keyboardType: TextInputType.number,
                    decoration: InputDecoration(
                      labelText: 'Quantity',
                      border: OutlineInputBorder(),
                    ),
                    onChanged: (val) {
                      _calculateTotal();
                    },
                  ),
                  SizedBox(height: 16),
                  Card(
                    color: Colors.green.shade50,
                    child: Padding(
                      padding: EdgeInsets.all(16.0),
                      child: Text(
                        'Total Amount: ₹${totalAmount.toStringAsFixed(2)}',
                        style: TextStyle(
                          fontSize: 20,
                          fontWeight: FontWeight.bold,
                          color: Colors.green.shade800,
                        ),
                        textAlign: TextAlign.center,
                      ),
                    ),
                  ),
                  SizedBox(height: 24),
                  ElevatedButton(
                    onPressed: () {
                      _processTransaction();
                    },
                    child: Text('Complete Transaction'),
                    style: ElevatedButton.styleFrom(
                      minimumSize: Size(double.infinity, 50),
                      backgroundColor: Colors.green,
                    ),
                  ),
                ],
              ),
            ),
    );
  }
}
