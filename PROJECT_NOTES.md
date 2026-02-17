# Pharmacy Inventory App - Project Notes

## Client: Rajesh (pharmacy clerk in Chennai)

## Main Features Needed:
1. Add products to inventory
2. Update product stock levels
3. Delete products
4. Record transactions (sales)
5. View all products list
6. Search for products
7. Basic validation (no negative numbers, etc)
8. Local database storage (SQLite)

## Tech Stack:
- Flutter/Dart
- SQLite for local database
- Basic UI (nothing fancy, just functional)

## Database Tables:
### Products Table
- id (int, primary key)
- name (string)
- quantity (int)
- price (double)
- category (string)
- last_updated (datetime)

### Transactions Table
- id (int, primary key)
- product_id (int)
- quantity_sold (int)
- total_amount (double)
- transaction_date (datetime)

## Screens to Build:
1. Home screen - main menu with buttons
2. View Products screen - list all products
3. Add Product screen - form to add new product
4. Edit Product screen - modify existing product
5. Transactions screen - record sales
6. Transaction History - view past transactions

## Coding Style Reminders:
- Use human-like variable names (mix of styles)
- No comments in code
- Some shortcuts and quick solutions
- Inconsistent formatting in places
- Practical over perfect
- Mix camelCase and snake_case
- Use common abbreviations (temp, val, idx, etc)

## TODO:
- [x] Create project structure
- [ ] Add sqflite dependency
- [ ] Create database helper class
- [ ] Build basic screens
- [ ] Add navigation
- [ ] Implement CRUD operations
- [ ] Add transaction functionality
- [ ] Basic validation
- [ ] Test with sample data