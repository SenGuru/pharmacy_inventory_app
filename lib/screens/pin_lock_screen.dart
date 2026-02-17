// pin_lock_screen.dart - enter pin to unlock the app

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'home_screen.dart';

class PinLockScreen extends StatefulWidget {
  @override
  _PinLockScreenState createState() => _PinLockScreenState();
}

class _PinLockScreenState extends State<PinLockScreen> {
  String enteredPin = '';
  String errorMsg = '';
  String? correctPin;

  @override
  void initState() {
    super.initState();
    _loadPin();
  }

  void _loadPin() async {
    SharedPreferences prefs = await SharedPreferences.getInstance();
    setState(() {
      correctPin = prefs.getString('app_pin');
    });
  }

  void _onNumberTap(String number) {
    setState(() {
      if (enteredPin.length < 4) {
        enteredPin += number;
        errorMsg = '';
        if (enteredPin.length == 4) {
          _verifyPin();
        }
      }
    });
  }

  void _onDelete() {
    setState(() {
      if (enteredPin.isNotEmpty) {
        enteredPin = enteredPin.substring(0, enteredPin.length - 1);
        errorMsg = '';
      }
    });
  }

  void _verifyPin() {
    if (enteredPin == correctPin) {
      Navigator.of(context).pushReplacement(
        MaterialPageRoute(builder: (_) => HomeScreen()),
      );
    } else {
      setState(() {
        errorMsg = 'Incorrect PIN. Try again.';
        enteredPin = '';
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.blue.shade50,
      body: SafeArea(
        child: Center(
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(Icons.lock_outline, size: 80.sp, color: Colors.blue),
              SizedBox(height: 20.h),
              Text(
                'Enter PIN',
                style: TextStyle(fontSize: 24.sp, fontWeight: FontWeight.bold),
              ),
              SizedBox(height: 10.h),
              Text(
                'Unlock Pharmacy Inventory',
                style: TextStyle(fontSize: 14.sp, color: Colors.grey),
              ),
              SizedBox(height: 30.h),

              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: List.generate(4, (index) {
                  return Container(
                    margin: EdgeInsets.symmetric(horizontal: 10.w),
                    width: 15.w,
                    height: 15.w,
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      color: index < enteredPin.length ? Colors.blue : Colors.grey.shade300,
                    ),
                  );
                }),
              ),

              SizedBox(height: 20.h),

              if (errorMsg.isNotEmpty)
                Text(
                  errorMsg,
                  style: TextStyle(color: Colors.red, fontSize: 14.sp),
                ),

              SizedBox(height: 40.h),

              Container(
                width: 280.w,
                child: Column(
                  children: [
                    _buildNumberRow(['1', '2', '3']),
                    SizedBox(height: 15.h),
                    _buildNumberRow(['4', '5', '6']),
                    SizedBox(height: 15.h),
                    _buildNumberRow(['7', '8', '9']),
                    SizedBox(height: 15.h),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                      children: [
                        SizedBox(width: 70.w),
                        _buildNumberButton('0'),
                        _buildDeleteButton(),
                      ],
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildNumberRow(List<String> numbers) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceEvenly,
      children: numbers.map((num) => _buildNumberButton(num)).toList(),
    );
  }

  Widget _buildNumberButton(String number) {
    return GestureDetector(
      onTap: () => _onNumberTap(number),
      child: Container(
        width: 70.w,
        height: 70.w,
        decoration: BoxDecoration(
          color: Colors.white,
          shape: BoxShape.circle,
          boxShadow: [
            BoxShadow(
              color: Colors.grey.withOpacity(0.3),
              spreadRadius: 1,
              blurRadius: 5,
            ),
          ],
        ),
        child: Center(
          child: Text(
            number,
            style: TextStyle(fontSize: 24.sp, fontWeight: FontWeight.bold),
          ),
        ),
      ),
    );
  }

  Widget _buildDeleteButton() {
    return GestureDetector(
      onTap: _onDelete,
      child: Container(
        width: 70.w,
        height: 70.w,
        decoration: BoxDecoration(
          color: Colors.red.shade100,
          shape: BoxShape.circle,
        ),
        child: Center(
          child: Icon(Icons.backspace_outlined, size: 24.sp),
        ),
      ),
    );
  }
}
