// add_product_screen.dart - form for adding new products
// validates input before saving to database

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import '../database_helper.dart';
import '../models/product.dart';

class AddProductScreen extends StatefulWidget {
  @override
  _AddProductScreenState createState() => _AddProductScreenState();
}

class _AddProductScreenState extends State<AddProductScreen> {
  final _formKey = GlobalKey<FormState>();

  // text controllers for form fields
  var nameController = TextEditingController();
  var quantityController = TextEditingController();
  var priceController = TextEditingController();
  var categoryController = TextEditingController();

  bool isSaving = false; // to prevent double save

  // save product to database
  void _saveProduct() async {
    // validate form first
    if (_formKey.currentState!.validate() == false) {
      print('form validation failed');
      return;
    }

    // prevent double tap
    if (isSaving) return;
    isSaving = true;

    print('saving product...');

    // get values from controllers
    String name = nameController.text;
    int quantity = int.parse(quantityController.text);
    double price = double.parse(priceController.text);
    String category = categoryController.text;

    // create product object
    Product newProduct = Product(
      name: name,
      quantity: quantity,
      price: price,
      category: category.isEmpty ? null : category,
      last_updated: DateTime.now().toString(),
    );

    // save to database
    var result = await DatabaseHelper.instance.insertProduct(newProduct.toMap());
    print('insert result: $result');

    if (result > 0) {
      // success
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Product added successfully!')),
      );
      Navigator.pop(context); // go back
    } else {
      // failed
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Failed to add product')),
      );
      isSaving = false;
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Add Product', style: TextStyle(fontSize: 20.sp)),
        backgroundColor: Colors.orange,
      ),
      body: SingleChildScrollView(
        child: Padding(
          padding: EdgeInsets.all(16.w),
          child: Form(
            key: _formKey,
            child: Column(
              children: [
                // product name field
                TextFormField(
                  controller: nameController,
                  style: TextStyle(fontSize: 16.sp),
                  decoration: InputDecoration(
                    labelText: 'Product Name',
                    labelStyle: TextStyle(fontSize: 14.sp),
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.inventory),
                  ),
                  validator: (value) {
                    if (value == null || value.isEmpty || value == '') {
                      return 'Please enter product name';
                    }
                    return null;
                  },
                ),
                SizedBox(height: 16.h),

                // category field (optional)
                TextFormField(
                  controller: categoryController,
                  style: TextStyle(fontSize: 16.sp),
                  decoration: InputDecoration(
                    labelText: 'Category (optional)',
                    labelStyle: TextStyle(fontSize: 14.sp),
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.category),
                  ),
                  // no validator - optional field
                ),
                SizedBox(height: 16.h),

                // quantity field
                TextFormField(
                  controller: quantityController,
                  keyboardType: TextInputType.number,
                  style: TextStyle(fontSize: 16.sp),
                  decoration: InputDecoration(
                    labelText: 'Quantity',
                    labelStyle: TextStyle(fontSize: 14.sp),
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.numbers),
                  ),
                  validator: (value) {
                    if (value == null || value.isEmpty) {
                      return 'Please enter quantity';
                    }
                    // check if valid number
                    int? qty = int.tryParse(value);
                    if (qty == null) {
                      return 'Enter a valid number';
                    }
                    if (qty < 0) {
                      return 'Quantity cannot be negative';
                    }
                    return null;
                  },
                ),
                SizedBox(height: 16.h),

                // price field
                TextFormField(
                  controller: priceController,
                  keyboardType: TextInputType.numberWithOptions(decimal: true),
                  style: TextStyle(fontSize: 16.sp),
                  decoration: InputDecoration(
                    labelText: 'Price (\$)',
                    labelStyle: TextStyle(fontSize: 14.sp),
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.attach_money),
                  ),
                  validator: (value) {
                    if (value == null || value.isEmpty) {
                      return 'Please enter price';
                    }
                    double? price = double.tryParse(value);
                    if (price == null) {
                      return 'Enter a valid price';
                    }
                    if (price < 0) {
                      return 'Price cannot be negative';
                    }
                    return null;
                  },
                ),
                SizedBox(height: 32.h),

                // save button
                ElevatedButton(
                  onPressed: isSaving ? null : _saveProduct,
                  style: ElevatedButton.styleFrom(
                    minimumSize: Size(double.infinity, 50.h),
                    backgroundColor: Colors.green,
                  ),
                  child: isSaving
                    ? CircularProgressIndicator(color: Colors.white)
                    : Text('Save Product', style: TextStyle(fontSize: 16.sp, color: Colors.white)),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
