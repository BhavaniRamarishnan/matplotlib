import pandas as pd

#1 created and loaded th csv file
df=pd.read_csv("Day3/task3/order.csv")

#2 find missing values and duplicates
print("missing values :\n ", df.isna().sum())
print("duplicates : \n" , df.duplicated())

#3 removing duplicate row and fill the missing val with median

df = df.drop_duplicates().copy()
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
median_amount = df["amount"].median()
df["amount"] = df["amount"].fillna(median_amount)

print(f"Median amount: {median_amount}")
print("\nCleaned DataFrame:")
print(df)

#4 ensure amount is numeric, order id is a str
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["order_id"] = df["order_id"].astype(str)

print(df.info())

#5 groupby
result = df.groupby("customer_id").agg(total=("amount","sum"), orders=("order_id", "count"))
print("groupby values : ", result)

