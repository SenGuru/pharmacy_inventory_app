// home_screen.dart - main menu screen with navigation cards
// this is the first screen after PIN unlock

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import 'products_list_screen.dart';
import 'add_product_screen.dart';
import 'transaction_screen.dart';
import 'transaction_history_screen.dart';
import 'reports_screen.dart';

class HomeScreen extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Pharmacy Inventory', style: TextStyle(fontSize: 20.sp)),
        backgroundColor: Colors.blue,
        centerTitle: true,
      ),
      body: Padding(
        padding: EdgeInsets.all(16.w),
        child: Column(
          children: [
            // top row - 2 cards
            Row(
              children: [
                // view products card
                Expanded(
                  child: GestureDetector(
                    onTap: () {
                      print('navigating to products list');
                      Navigator.push(context, MaterialPageRoute(builder: (context) => ProductsListScreen()));
                    },
                    child: Card(
                      elevation: 4,
                      child: Container(
                        height: 140.h,
                        child: Column(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            Icon(Icons.inventory, size: 48.sp, color: Colors.green),
                            SizedBox(height: 12.h),
                            Text('View Products',
                              textAlign: TextAlign.center,
                              style: TextStyle(fontSize: 16.sp, fontWeight: FontWeight.bold)),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),
                SizedBox(width: 16.w),
                // add product card
                Expanded(
                  child: GestureDetector(
                    onTap: () {
                      print('navigating to add product');
                      Navigator.push(context, MaterialPageRoute(builder: (context) => AddProductScreen()));
                    },
                    child: Card(
                      elevation: 4,
                      child: Container(
                        height: 140.h,
                        child: Column(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            Icon(Icons.add_box, size: 48.sp, color: Colors.orange),
                            SizedBox(height: 12.h),
                            Text('Add Product',
                              textAlign: TextAlign.center,
                              style: TextStyle(fontSize: 16.sp, fontWeight: FontWeight.bold)),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),
              ],
            ),
            SizedBox(height: 16.h),
            // middle row - 2 cards
            Row(
              children: [
                // new transaction card
                Expanded(
                  child: GestureDetector(
                    onTap: () {
                      print('navigating to new transaction');
                      Navigator.push(context, MaterialPageRoute(builder: (context) => TransactionScreen()));
                    },
                    child: Card(
                      elevation: 4,
                      child: Container(
                        height: 140.h,
                        child: Column(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            Icon(Icons.shopping_cart, size: 48.sp, color: Colors.purple),
                            SizedBox(height: 12.h),
                            Text('New Transaction',
                              textAlign: TextAlign.center,
                              style: TextStyle(fontSize: 16.sp, fontWeight: FontWeight.bold)),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),
                SizedBox(width: 16.w),
                // transaction history card
                Expanded(
                  child: GestureDetector(
                    onTap: () {
                      print('navigating to history');
                      Navigator.push(context, MaterialPageRoute(builder: (context) => TransactionHistoryScreen()));
                    },
                    child: Card(
                      elevation: 4,
                      child: Container(
                        height: 140.h,
                        child: Column(
                          mainAxisAlignment: MainAxisAlignment.center,
                          children: [
                            Icon(Icons.history, size: 48.sp, color: Colors.red),
                            SizedBox(height: 12.h),
                            Text('Transaction History',
                              textAlign: TextAlign.center,
                              style: TextStyle(fontSize: 16.sp, fontWeight: FontWeight.bold)),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),
              ],
            ),
            SizedBox(height: 16.h),
            // bottom row - reports card (centered, takes full width)
            GestureDetector(
              onTap: () {
                print('navigating to reports');
                Navigator.push(context, MaterialPageRoute(builder: (context) => ReportsScreen()));
              },
              child: Card(
                elevation: 4,
                child: Container(
                  width: double.infinity,
                  height: 140.h,
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Icon(Icons.analytics, size: 48.sp, color: Colors.teal),
                      SizedBox(height: 12.h),
                      Text('Reports & Analytics',
                        textAlign: TextAlign.center,
                        style: TextStyle(fontSize: 16.sp, fontWeight: FontWeight.bold)),
                    ],
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
