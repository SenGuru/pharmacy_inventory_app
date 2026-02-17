// products_list_screen.dart - shows all products
// has search, edit and delete functionality

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import '../database_helper.dart';
import '../models/product.dart';
import 'edit_product_screen.dart';
import '../globals.dart';

class ProductsListScreen extends StatefulWidget {
  @override
  _ProductsListScreenState createState() => _ProductsListScreenState();
}

class _ProductsListScreenState extends State<ProductsListScreen> {
  List<Product> products = [];
  List<Product> filteredProducts = [];
  TextEditingController searchController = TextEditingController();
  var dbHelper = DatabaseHelper.instance;
  bool loading = false;
  var data; // stores raw data from db
  var temp; // temp variable

  @override
  void initState() {
    super.initState();
    loading = true;
    _loadProducts();
  }

  // load all products from database
  Future<void> _loadProducts() async {
    print('loading products...');
    data = await dbHelper.getAllProducts();
    print('got ${data.length} products');

    setState(() {
      // convert map data to Product objects
      products = [];
      for (int i = 0; i < data.length; i++) {
        Product p = Product.fromMap(data[i]);
        products.add(p);
      }
      filteredProducts = products;
      globalProductsList = products; // update global list
      loading = false;
    });
  }

  // reload products (called from refresh button)
  loadProductsAgain() {
    print('reloading products...');
    dbHelper.getAllProducts().then((value) {
      products = [];
      for (var item in value) {
        products.add(Product.fromMap(item));
      }
      setState(() {
        filteredProducts = products;
      });
    });
  }

  // search/filter products by name or category
  void _searchProducts(String query) {
    print('searching for: $query');
    setState(() {
      if (query.isEmpty || query == '') {
        // show all products if search is empty
        filteredProducts = products;
      } else {
        // filter products that match query
        List<Product> tempList = [];
        for (int i = 0; i < products.length; i++) {
          var product = products[i];
          // check if name contains query
          bool nameMatch = product.name.toLowerCase().contains(query.toLowerCase());
          // check if category contains query
          bool catMatch = false;
          if (product.category != null && product.category!.isNotEmpty) {
            catMatch = product.category!.toLowerCase().contains(query.toLowerCase());
          }
          // add to list if either matches
          if (nameMatch == true || catMatch == true) {
            tempList.add(product);
          }
        }
        filteredProducts = tempList;
      }
    });
  }

  // delete product from database
  void _deleteProduct(int id) async {
    print('deleting product id: $id');
    var result = await dbHelper.deleteProduct(id);
    if (result > 0) {
      print('delete successful');
      _loadProducts(); // refresh list
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Product deleted successfully')),
      );
    } else {
      print('delete failed!');
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Failed to delete product')),
      );
    }
  }

  // show confirmation dialog before delete
  deleteProductConfirm(Product product) {
    showDialog(
      context: context,
      builder: (BuildContext ctx) {
        return AlertDialog(
          title: Text('Delete Product'),
          content: Text('Are you sure you want to delete "${product.name}"?'),
          actions: [
            TextButton(
              child: Text('Cancel'),
              onPressed: () {
                Navigator.pop(ctx);
              },
            ),
            TextButton(
              child: Text('Delete', style: TextStyle(color: Colors.red)),
              onPressed: () {
                Navigator.pop(ctx);
                _deleteProduct(product.id!);
              },
            ),
          ],
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Products', style: TextStyle(fontSize: 20.sp)),
        backgroundColor: Colors.green,
        actions: [
          IconButton(
            icon: Icon(Icons.refresh),
            onPressed: () {
              loadProductsAgain();
            },
          ),
        ],
      ),
      body: loading == true
          ? Center(child: CircularProgressIndicator())
          : Column(
              children: [
                // search bar
                Padding(
                  padding: EdgeInsets.all(8.0),
                  child: TextField(
                    controller: searchController,
                    style: TextStyle(fontSize: 16.sp),
                    decoration: InputDecoration(
                      labelText: 'Search products',
                      labelStyle: TextStyle(fontSize: 14.sp),
                      border: OutlineInputBorder(),
                      prefixIcon: Icon(Icons.search),
                    ),
                    onChanged: (value) {
                      _searchProducts(value);
                    },
                  ),
                ),
                // product list
                Expanded(
                  child: filteredProducts.length == 0
                      ? Center(child: Text('No products found', style: TextStyle(fontSize: 18.sp)))
                      : ListView.builder(
                          itemCount: filteredProducts.length,
                          itemBuilder: (context, index) {
                            var product = filteredProducts[index];
                            lastSelectedProduct = product; // track last selected

                            return Card(
                              margin: EdgeInsets.symmetric(horizontal: 8.w, vertical: 4.h),
                              child: ListTile(
                                title: Text(
                                  product.name,
                                  style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16.sp),
                                ),
                                subtitle: Column(
                                  crossAxisAlignment: CrossAxisAlignment.start,
                                  children: [
                                    Text('Category: ${product.category ?? "N/A"}', style: TextStyle(fontSize: 14.sp)),
                                    Text('Quantity: ${product.quantity}', style: TextStyle(fontSize: 14.sp)),
                                    Text('Price: \$${product.price.toStringAsFixed(2)}', style: TextStyle(fontSize: 14.sp)),
                                  ],
                                ),
                                trailing: Row(
                                  mainAxisSize: MainAxisSize.min,
                                  children: [
                                    // edit button
                                    IconButton(
                                      icon: Icon(Icons.edit, color: Colors.blue),
                                      onPressed: () async {
                                        await Navigator.push(
                                          context,
                                          MaterialPageRoute(
                                            builder: (context) => EditProductScreen(product: product),
                                          ),
                                        );
                                        _loadProducts(); // refresh after edit
                                      },
                                    ),
                                    // delete button
                                    IconButton(
                                      icon: Icon(Icons.delete, color: Colors.red),
                                      onPressed: () {
                                        deleteProductConfirm(product);
                                      },
                                    ),
                                  ],
                                ),
                              ),
                            );
                          },
                        ),
                ),
              ],
            ),
    );
  }
}
