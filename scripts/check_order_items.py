import pandas as pd

df = pd.read_csv("data/raw/olist_order_items_dataset.csv")

print("--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print("Jumlah baris duplikat:", df.duplicated().sum())

print("\n--- DUPLICATE ORDER ITEM KEY ---")
print(
    "Jumlah duplikat kombinasi order_id dan order_item_id:",
    df.duplicated(
        subset=["order_id", "order_item_id"]
    ).sum()
)