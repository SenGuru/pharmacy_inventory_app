// main.dart - entry point of the app

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'screens/home_screen.dart';
import 'screens/pin_setup_screen.dart';
import 'screens/pin_lock_screen.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    // ScreenUtilInit helps make the app look good on different screen sizes
    return ScreenUtilInit(
      designSize: Size(412, 915),
      minTextAdapt: true,
      splitScreenMode: true,
      builder: (context, child) {
        return MaterialApp(
          title: 'Pharmacy Inventory',
          theme: ThemeData(
            colorScheme: ColorScheme.fromSeed(seedColor: Colors.blue),
            useMaterial3: true,
          ),
          home: PinAuthWrapper(),
          debugShowCheckedModeBanner: false,
        );
      },
    );
  }
}

// decides whether to show pin setup or pin lock screen
class PinAuthWrapper extends StatefulWidget {
  @override
  _PinAuthWrapperState createState() => _PinAuthWrapperState();
}

class _PinAuthWrapperState extends State<PinAuthWrapper> {
  bool isLoading = true;
  bool hasPinSetup = false;

  @override
  void initState() {
    super.initState();
    _checkPinSetup();
  }

  void _checkPinSetup() async {
    SharedPreferences prefs = await SharedPreferences.getInstance();
    String? pin = prefs.getString('app_pin');

    setState(() {
      hasPinSetup = pin != null && pin.isNotEmpty;
      isLoading = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    if (isLoading) {
      return Scaffold(
        body: Center(
          child: CircularProgressIndicator(),
        ),
      );
    }

    if (hasPinSetup) {
      return PinLockScreen();
    } else {
      return PinSetupScreen();
    }
  }
}
