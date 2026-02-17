import pandas as pd

# Read the existing Excel file
df_products = pd.read_excel('pharmacy_inventory_data.xlsx', sheet_name='Products')
df_transactions = pd.read_excel('pharmacy_inventory_data.xlsx', sheet_name='Transactions')

print("=== PRODUCTS SHEET ===")
print(df_products.head(20))
print(f"\nTotal products: {len(df_products)}")
print(f"\nColumns: {df_products.columns.tolist()}")

print("\n\n=== TRANSACTIONS SHEET ===")
print(df_transactions.head(20))
print(f"\nTotal transactions: {len(df_transactions)}")
print(f"\nColumns: {df_transactions.columns.tolist()}")
