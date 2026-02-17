// reports screen for generating reports
// made by me for IB CS IA
// this shows stats and stuff

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import '../database_helper.dart';
import '../globals.dart';

class ReportsScreen extends StatefulWidget {
  @override
  _ReportsScreenState createState() => _ReportsScreenState();
}

class _ReportsScreenState extends State<ReportsScreen> {
  bool isLoading = true;
  var db = DatabaseHelper.instance;

  // all the variables for the report data
  int total_products = 0;
  int total_transactions = 0;
  double total_revenue = 0.0;
  int lowStockCount = 0;
  int outOfStockCount = 0; // not using this rn but might later

  List<Map<String, dynamic>> products_list = [];
  List<Map<String, dynamic>> transactions_list = [];
  List<Map<String, dynamic>> low_stock_items = [];
  List<Map<String, dynamic>> best_sellers = [];
  List<Map<String, dynamic>> category_revenue = [];

  // temp variables
  var temp;
  var temp2;
  var tempList = [];

  @override
  void initState() {
    super.initState();
    loadData();
  }

  // loads all the data from database
  void loadData() async {
    setState(() {
      isLoading = true;
    });

    try {
      // get products
      products_list = await db.getAllProducts();
      print('loaded ${products_list.length} products'); // debug

      // get transactions
      transactions_list = await db.getAllTransactions();
      print('loaded ${transactions_list.length} transactions'); // debug

      // calculate total products
      total_products = 0;
      for (int i = 0; i < products_list.length; i++) {
        total_products = total_products + 1;
      }

      // calculate total transactions
      total_transactions = 0;
      for (var t in transactions_list) {
        total_transactions++;
      }

      // calculate total revenue - loop thru all transactions and add up
      total_revenue = 0;
      for (int i = 0; i < transactions_list.length; i++) {
        var transaction = transactions_list[i];
        var amount = transaction['total_amount'];
        if (amount != null) {
          total_revenue = total_revenue + amount;
        }
      }
      print('total revenue: $total_revenue'); // debug

      // find low stock items (less than or equal to 10)
      low_stock_items = [];
      lowStockCount = 0;
      for (int i = 0; i < products_list.length; i++) {
        var product = products_list[i];
        int qty = product['quantity'] ?? 0;
        if (qty <= 10) {
          low_stock_items.add(product);
          lowStockCount = lowStockCount + 1;
        }
        if (qty == 0) {
          outOfStockCount++;
        }
      }

      // calculate best selling products
      // first i need to group transactions by product
      Map<int, int> salesCount = {};
      Map<int, double> salesRevenue = {};
      Map<int, String> productNames = {};

      for (var t in transactions_list) {
        int pid = t['product_id'] ?? 0;
        int qty = t['quantity_sold'] ?? 0;
        double amt = t['total_amount'] ?? 0.0;
        String name = t['product_name'] ?? 'Unknown';

        if (salesCount.containsKey(pid)) {
          salesCount[pid] = salesCount[pid]! + qty;
          salesRevenue[pid] = salesRevenue[pid]! + amt;
        } else {
          salesCount[pid] = qty;
          salesRevenue[pid] = amt;
          productNames[pid] = name;
        }
      }

      // convert to list for sorting
      best_sellers = [];
      salesCount.forEach((pid, count) {
        best_sellers.add({
          'product_id': pid,
          'product_name': productNames[pid],
          'units_sold': count,
          'revenue': salesRevenue[pid],
        });
      });

      // sort by units sold (descending) - bubble sort would be too slow so using built in
      best_sellers.sort((a, b) {
        return b['units_sold'].compareTo(a['units_sold']);
      });

      // only keep top 5
      if (best_sellers.length > 5) {
        List<Map<String, dynamic>> temp = [];
        for (int i = 0; i < 5; i++) {
          temp.add(best_sellers[i]);
        }
        best_sellers = temp;
      }

      // calculate revenue by category
      Map<String, double> catRevenue = {};

      for (int i = 0; i < transactions_list.length; i++) {
        var t = transactions_list[i];
        int pid = t['product_id'] ?? 0;
        double amt = t['total_amount'] ?? 0.0;

        // find the product to get category
        String cat = 'Unknown';
        for (int j = 0; j < products_list.length; j++) {
          if (products_list[j]['id'] == pid) {
            cat = products_list[j]['category'] ?? 'Uncategorized';
            if (cat == '' || cat.isEmpty) {
              cat = 'Uncategorized';
            }
            break; // found it so stop looking
          }
        }

        if (catRevenue.containsKey(cat)) {
          catRevenue[cat] = catRevenue[cat]! + amt;
        } else {
          catRevenue[cat] = amt;
        }
      }

      // convert to list
      category_revenue = [];
      catRevenue.forEach((cat, rev) {
        category_revenue.add({
          'category': cat,
          'revenue': rev,
        });
      });

      // sort by revenue
      category_revenue.sort((a, b) => b['revenue'].compareTo(a['revenue']));

      // update global revenue (might use later)
      totalRevenue = total_revenue;

    } catch (e) {
      print('ERROR loading report data: $e');
    }

    setState(() {
      isLoading = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('Reports', style: TextStyle(fontSize: 20.sp)),
        backgroundColor: Colors.teal,
        actions: [
          IconButton(
            icon: Icon(Icons.refresh),
            onPressed: () {
              loadData(); // reload data when pressed
            },
          ),
        ],
      ),
      body: isLoading == true
          ? Center(child: CircularProgressIndicator())
          : SingleChildScrollView(
              padding: EdgeInsets.all(16.w),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  // summary cards section
                  buildSummarySection(),
                  SizedBox(height: 24.h),

                  // low stock section
                  Row(
                    children: [
                      Icon(Icons.warning, color: Colors.orange),
                      SizedBox(width: 8.w),
                      Text('Low Stock Alert',
                        style: TextStyle(fontSize: 18.sp, fontWeight: FontWeight.bold, color: Colors.orange)),
                    ],
                  ),
                  SizedBox(height: 8.h),
                  buildLowStockSection(),
                  SizedBox(height: 24.h),

                  // best sellers section
                  Row(
                    children: [
                      Icon(Icons.trending_up, color: Colors.green),
                      SizedBox(width: 8.w),
                      Text('Best Selling Products',
                        style: TextStyle(fontSize: 18.sp, fontWeight: FontWeight.bold, color: Colors.green)),
                    ],
                  ),
                  SizedBox(height: 8.h),
                  buildBestSellersSection(),
                  SizedBox(height: 24.h),

                  // category revenue section
                  Row(
                    children: [
                      Icon(Icons.pie_chart, color: Colors.purple),
                      SizedBox(width: 8.w),
                      Text('Revenue by Category',
                        style: TextStyle(fontSize: 18.sp, fontWeight: FontWeight.bold, color: Colors.purple)),
                    ],
                  ),
                  SizedBox(height: 8.h),
                  buildCategorySection(),
                  SizedBox(height: 24.h),

                  // recent transactions
                  Row(
                    children: [
                      Icon(Icons.history, color: Colors.blue),
                      SizedBox(width: 8.w),
                      Text('Recent Transactions',
                        style: TextStyle(fontSize: 18.sp, fontWeight: FontWeight.bold, color: Colors.blue)),
                    ],
                  ),
                  SizedBox(height: 8.h),
                  buildRecentTransactionsSection(),

                  SizedBox(height: 20.h), // padding at bottom
                ],
              ),
            ),
    );
  }

  // builds the 4 summary cards at top
  Widget buildSummarySection() {
    return GridView.count(
      crossAxisCount: 2,
      shrinkWrap: true,
      physics: NeverScrollableScrollPhysics(),
      crossAxisSpacing: 12.w,
      mainAxisSpacing: 12.h,
      childAspectRatio: 1.5,
      children: [
        // card 1 - total products
        Card(
          elevation: 3,
          child: Container(
            padding: EdgeInsets.all(12.w),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.inventory, size: 28.sp, color: Colors.blue),
                SizedBox(height: 8.h),
                Text(total_products.toString(),
                  style: TextStyle(fontSize: 20.sp, fontWeight: FontWeight.bold, color: Colors.blue)),
                Text('Total Products', style: TextStyle(fontSize: 12.sp, color: Colors.grey)),
              ],
            ),
          ),
        ),
        // card 2 - total sales
        Card(
          elevation: 3,
          child: Container(
            padding: EdgeInsets.all(12.w),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.shopping_cart, size: 28.sp, color: Colors.green),
                SizedBox(height: 8.h),
                Text(total_transactions.toString(),
                  style: TextStyle(fontSize: 20.sp, fontWeight: FontWeight.bold, color: Colors.green)),
                Text('Total Sales', style: TextStyle(fontSize: 12.sp, color: Colors.grey)),
              ],
            ),
          ),
        ),
        // card 3 - revenue
        Card(
          elevation: 3,
          child: Container(
            padding: EdgeInsets.all(12.w),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.attach_money, size: 28.sp, color: Colors.teal),
                SizedBox(height: 8.h),
                Text('\$${total_revenue.toStringAsFixed(2)}',
                  style: TextStyle(fontSize: 18.sp, fontWeight: FontWeight.bold, color: Colors.teal)),
                Text('Total Revenue', style: TextStyle(fontSize: 12.sp, color: Colors.grey)),
              ],
            ),
          ),
        ),
        // card 4 - low stock warning
        Card(
          elevation: 3,
          child: Container(
            padding: EdgeInsets.all(12.w),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.warning, size: 28.sp, color: Colors.orange),
                SizedBox(height: 8.h),
                Text(lowStockCount.toString(),
                  style: TextStyle(fontSize: 20.sp, fontWeight: FontWeight.bold, color: Colors.orange)),
                Text('Low Stock', style: TextStyle(fontSize: 12.sp, color: Colors.grey)),
              ],
            ),
          ),
        ),
      ],
    );
  }

  // builds low stock list
  Widget buildLowStockSection() {
    if (low_stock_items.length == 0) {
      return Card(
        child: Padding(
          padding: EdgeInsets.all(16.w),
          child: Text('All products are well stocked!'),
        ),
      );
    }

    return Card(
      child: Column(
        children: [
          for (int i = 0; i < low_stock_items.length; i++)
            Container(
              decoration: BoxDecoration(
                border: i < low_stock_items.length - 1
                  ? Border(bottom: BorderSide(color: Colors.grey.shade300))
                  : null,
              ),
              child: ListTile(
                leading: CircleAvatar(
                  backgroundColor: low_stock_items[i]['quantity'] == 0 ? Colors.red : Colors.orange,
                  child: Text(
                    low_stock_items[i]['quantity'].toString(),
                    style: TextStyle(color: Colors.white),
                  ),
                ),
                title: Text(low_stock_items[i]['name'] ?? 'Unknown'),
                subtitle: Text(low_stock_items[i]['category'] ?? ''),
                trailing: low_stock_items[i]['quantity'] == 0
                  ? Text('OUT OF STOCK', style: TextStyle(color: Colors.red, fontWeight: FontWeight.bold, fontSize: 11.sp))
                  : Text('Low', style: TextStyle(color: Colors.orange)),
              ),
            ),
        ],
      ),
    );
  }

  // builds best sellers section
  Widget buildBestSellersSection() {
    if (best_sellers.length == 0 || best_sellers.isEmpty) {
      return Card(
        child: Padding(
          padding: EdgeInsets.all(16.w),
          child: Text('No sales data available yet.'),
        ),
      );
    }

    List<Widget> items = [];
    for (int i = 0; i < best_sellers.length; i++) {
      var product = best_sellers[i];
      items.add(
        Container(
          decoration: BoxDecoration(
            border: i < best_sellers.length - 1
              ? Border(bottom: BorderSide(color: Colors.grey.shade300))
              : null,
          ),
          child: ListTile(
            leading: CircleAvatar(
              backgroundColor: Colors.green,
              child: Text('${i + 1}', style: TextStyle(color: Colors.white)),
            ),
            title: Text(product['product_name'] ?? 'Unknown'),
            subtitle: Text('${product['units_sold']} units sold'),
            trailing: Text(
              '\$${product['revenue'].toStringAsFixed(2)}',
              style: TextStyle(color: Colors.green, fontWeight: FontWeight.bold),
            ),
          ),
        ),
      );
    }

    return Card(child: Column(children: items));
  }

  // category revenue section
  Widget buildCategorySection() {
    if (category_revenue.isEmpty) {
      return Card(
        child: Padding(
          padding: EdgeInsets.all(16.w),
          child: Text('No category data yet.'),
        ),
      );
    }

    return Card(
      child: Column(
        children: [
          for (var i = 0; i < category_revenue.length; i++)
            Container(
              decoration: BoxDecoration(
                border: i < category_revenue.length - 1
                  ? Border(bottom: BorderSide(color: Colors.grey.shade300))
                  : null,
              ),
              child: ListTile(
                leading: CircleAvatar(
                  backgroundColor: Colors.purple,
                  child: Icon(Icons.category, color: Colors.white, size: 18.sp),
                ),
                title: Text(category_revenue[i]['category']),
                subtitle: Container(
                  margin: EdgeInsets.only(top: 4.h),
                  child: LinearProgressIndicator(
                    value: total_revenue > 0
                      ? category_revenue[i]['revenue'] / total_revenue
                      : 0,
                    backgroundColor: Colors.grey[300],
                    valueColor: AlwaysStoppedAnimation(Colors.purple),
                  ),
                ),
                trailing: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  crossAxisAlignment: CrossAxisAlignment.end,
                  children: [
                    Text('\$${category_revenue[i]['revenue'].toStringAsFixed(2)}',
                      style: TextStyle(fontWeight: FontWeight.bold)),
                    Text(
                      total_revenue > 0
                        ? '${(category_revenue[i]['revenue'] / total_revenue * 100).toStringAsFixed(1)}%'
                        : '0%',
                      style: TextStyle(fontSize: 12.sp, color: Colors.grey),
                    ),
                  ],
                ),
              ),
            ),
        ],
      ),
    );
  }

  // recent transactions
  Widget buildRecentTransactionsSection() {
    if (transactions_list.isEmpty || transactions_list.length == 0) {
      return Card(
        child: Padding(
          padding: EdgeInsets.all(16.w),
          child: Text('No transactions yet.'),
        ),
      );
    }

    // get last 5 transactions
    List recent = [];
    int count = 0;
    for (var t in transactions_list) {
      if (count >= 5) break;
      recent.add(t);
      count++;
    }

    return Card(
      child: Column(
        children: [
          for (int idx = 0; idx < recent.length; idx++)
            Container(
              decoration: BoxDecoration(
                border: idx < recent.length - 1
                  ? Border(bottom: BorderSide(color: Colors.grey.shade300))
                  : null,
              ),
              child: ListTile(
                leading: CircleAvatar(
                  backgroundColor: Colors.blue,
                  child: Icon(Icons.receipt, color: Colors.white, size: 18.sp),
                ),
                title: Text(recent[idx]['product_name'] ?? 'Unknown Product'),
                subtitle: Text(
                  'Qty: ${recent[idx]['quantity_sold']} | ${recent[idx]['transaction_date'].toString().split(' ')[0]}',
                ),
                trailing: Text(
                  '\$${(recent[idx]['total_amount'] ?? 0.0).toStringAsFixed(2)}',
                  style: TextStyle(color: Colors.blue, fontWeight: FontWeight.bold),
                ),
              ),
            ),
        ],
      ),
    );
  }
}
