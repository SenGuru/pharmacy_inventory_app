// pin_setup_screen.dart - create a 4-digit pin

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'home_screen.dart';

class PinSetupScreen extends StatefulWidget {
  @override
  _PinSetupScreenState createState() => _PinSetupScreenState();
}

class _PinSetupScreenState extends State<PinSetupScreen> {
  String pin = '';
  String confirmPin = '';
  bool isConfirming = false;
  String errorMsg = '';

  void _onNumberTap(String number) {
    setState(() {
      if (!isConfirming) {
        if (pin.length < 4) {
          pin += number;
          if (pin.length == 4) {
            isConfirming = true;
            errorMsg = 'Re-enter PIN to confirm';
          }
        }
      } else {
        if (confirmPin.length < 4) {
          confirmPin += number;
          if (confirmPin.length == 4) {
            _verifyPins();
          }
        }
      }
    });
  }

  void _onDelete() {
    setState(() {
      if (!isConfirming) {
        if (pin.isNotEmpty) {
          pin = pin.substring(0, pin.length - 1);
        }
      } else {
        if (confirmPin.isNotEmpty) {
          confirmPin = confirmPin.substring(0, confirmPin.length - 1);
        }
      }
      errorMsg = '';
    });
  }

  void _verifyPins() async {
    if (pin == confirmPin) {
      SharedPreferences prefs = await SharedPreferences.getInstance();
      await prefs.setString('app_pin', pin);

      Navigator.of(context).pushReplacement(
        MaterialPageRoute(builder: (_) => HomeScreen()),
      );
    } else {
      setState(() {
        errorMsg = 'PINs do not match. Try again.';
        pin = '';
        confirmPin = '';
        isConfirming = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    String currentPin = isConfirming ? confirmPin : pin;

    return Scaffold(
      backgroundColor: Colors.blue.shade50,
      body: SafeArea(
        child: Center(
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(Icons.lock, size: 80.sp, color: Colors.blue),
              SizedBox(height: 20.h),
              Text(
                isConfirming ? 'Confirm Your PIN' : 'Set Up PIN',
                style: TextStyle(fontSize: 24.sp, fontWeight: FontWeight.bold),
              ),
              SizedBox(height: 10.h),
              Text(
                isConfirming ? 'Enter PIN again' : 'Create a 4-digit PIN',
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
                      color: index < currentPin.length ? Colors.blue : Colors.grey.shade300,
                    ),
                  );
                }),
              ),

              SizedBox(height: 20.h),

              if (errorMsg.isNotEmpty)
                Padding(
                  padding: EdgeInsets.symmetric(horizontal: 40.w),
                  child: Text(
                    errorMsg,
                    style: TextStyle(
                      color: errorMsg.contains('match') ? Colors.red : Colors.orange,
                      fontSize: 14.sp,
                    ),
                    textAlign: TextAlign.center,
                  ),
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
