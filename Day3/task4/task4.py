import pandas as pd

#1. Recreate and clean orders.csv (from earlier steps)
orders_csv = """order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900
"""
with open("orders.csv", "w", encoding="utf-8") as f:
  f.write(orders_csv.strip())

orders = pd.read_csv("orders.csv")
orders = orders.drop_duplicates().copy()
orders["amount"] = pd.to_numeric(orders["amount"], errors="coerce")
orders["order_id"] = orders["order_id"].astype(str)
orders["amount"] = orders["amount"].fillna(orders["amount"].median())

# 2. Create customers.csv and load it
customers_csv = """customer_id,name,city
101,Arun,Chennai
102,Priya,Mumbai
103,Rahul,Chennai
105,Divya,Bangalore
"""
with open("customers.csv", "w", encoding="utf-8") as f:
  f.write(customers_csv.strip())

customers = pd.read_csv("customers.csv")

# 3. Inner join on customer_id 
inner_df = pd.merge(orders, customers, on="customer_id", how="inner")
print(f"Inner join rows: {len(inner_df)} (customer 104 dropped)")
print(inner_df)
print()

# 4. Left join from customers and find customers with no orders 
left_df = pd.merge(customers, orders, on="customer_id", how="left")
no_orders = left_df[left_df["order_id"].isna()]
print("No orders:", ", ".join(no_orders["name"]))
print(left_df)
print()

# 5. Outer join and find orders without a customer record
outer_df = pd.merge(orders, customers, on="customer_id", how="outer")
unmatched_orders = outer_df[outer_df["name"].isna()]
print(
    "Order without customer: customer_id",
    ", ".join(unmatched_orders["customer_id"].astype(str)),
)
print(outer_df)
print()

# 6. Bonus Challenge
month1 = orders[orders["order_id"].isin(["1", "2", "3"])].copy()
month2 = orders[orders["order_id"].isin(["4", "5"])].copy()

month1.to_csv("orders_jan.csv", index=False)
month2.to_csv("orders_feb.csv", index=False)

combined_orders = pd.concat(
    [pd.read_csv("orders_jan.csv"), pd.read_csv("orders_feb.csv")],
    ignore_index=True,
)
combined_orders["order_id"] = combined_orders["order_id"].astype(str)

bonus_summary = combined_orders.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count"),
)
print("Bonus groupby summary after pd.concat:")
print(bonus_summary)