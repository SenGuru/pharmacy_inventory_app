// edit_product_screen.dart - form to edit existing products

import 'package:flutter/material.dart';
import '../database_helper.dart';
import '../models/product.dart';

class EditProductScreen extends StatefulWidget {
  final Product product;

  EditProductScreen({required this.product});

  @override
  _EditProductScreenState createState() => _EditProductScreenState();
}

class _EditProductScreenState extends State<EditProductScreen> {
  final _formKey = GlobalKey<FormState>();
  late TextEditingController name_controller;
  late TextEditingController qty_controller;
  late TextEditingController price_controller;
  late TextEditingController cat_controller;

  @override
  void initState() {
    super.initState();
    name_controller = TextEditingController(text: widget.product.name);
    qty_controller = TextEditingController(text: widget.product.quantity.toString());
    price_controller = TextEditingController(text: widget.product.price.toString());
    cat_controller = TextEditingController(text: widget.product.category ?? '');
  }

  void _updateProduct() async {
    if (_formKey.currentState!.validate()) {
      final updatedProduct = Product(
        id: widget.product.id,
        name: name_controller.text,
        quantity: int.parse(qty_controller.text),
        price: double.parse(price_controller.text),
        category: cat_controller.text.isEmpty ? null : cat_controller.text,
        last_updated: DateTime.now().toString(),
      );

      await DatabaseHelper.instance.updateProduct(updatedProduct.toMap());

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Product updated')),
      );

      Navigator.pop(context);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Edit Product'),
        backgroundColor: Colors.blue,
      ),
      body: Padding(
        padding: EdgeInsets.all(16.0),
        child: Form(
          key: _formKey,
          child: Column(
            children: [
              TextFormField(
                controller: name_controller,
                decoration: InputDecoration(
                  labelText: 'Product Name',
                  border: OutlineInputBorder(),
                ),
                validator: (val) {
                  if (val == null || val.isEmpty) {
                    return 'Enter product name';
                  }
                  return null;
                },
              ),
              SizedBox(height: 16),
              TextFormField(
                controller: cat_controller,
                decoration: InputDecoration(
                  labelText: 'Category',
                  border: OutlineInputBorder(),
                ),
              ),
              SizedBox(height: 16),
              TextFormField(
                controller: qty_controller,
                keyboardType: TextInputType.number,
                decoration: InputDecoration(
                  labelText: 'Quantity',
                  border: OutlineInputBorder(),
                ),
                validator: (val) {
                  if (val == null || val.isEmpty) {
                    return 'Enter quantity';
                  }
                  var temp = int.tryParse(val);
                  if (temp == null || temp < 0) {
                    return 'Invalid quantity';
                  }
                  return null;
                },
              ),
              SizedBox(height: 16),
              TextFormField(
                controller: price_controller,
                keyboardType: TextInputType.numberWithOptions(decimal: true),
                decoration: InputDecoration(
                  labelText: 'Price',
                  border: OutlineInputBorder(),
                ),
                validator: (val) {
                  if (val == null || val.isEmpty) {
                    return 'Enter price';
                  }
                  var temp = double.tryParse(val);
                  if (temp == null || temp < 0) {
                    return 'Invalid price';
                  }
                  return null;
                },
              ),
              SizedBox(height: 24),
              ElevatedButton(
                onPressed: _updateProduct,
                child: Text('Update Product'),
                style: ElevatedButton.styleFrom(
                  minimumSize: Size(double.infinity, 50),
                  backgroundColor: Colors.green,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
