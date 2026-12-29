
import pandas as pd
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_PATH / "data" / "raw"
PROCESSED_PATH = BASE_PATH / "data" / "processed"

# Baca data asli dan hasil cleaning
orders = pd.read_csv(RAW_PATH / "olist_orders_dataset.csv")
items = pd.read_csv(RAW_PATH / "olist_order_items_dataset.csv")
sales = pd.read_csv(PROCESSED_PATH / "olist_sales_clean.csv")

# Filter item berdasarkan pesanan delivered
delivered_ids = orders.loc[
    orders["order_status"] == "delivered", "order_id"
]

expected_items = items[items["order_id"].isin(delivered_ids)]

print("=" * 55)
print("VALIDASI HASIL PENGGABUNGAN DATA")
print("=" * 55)

# 1. Perbandingan jumlah baris
print("\nJumlah item delivered dari data asli:")
print(len(expected_items))

print("\nJumlah baris hasil cleaning:")
print(len(sales))

print("\nApakah jumlah baris konsisten?")
print(len(expected_items) == len(sales))

# 2. Perbandingan total nilai barang
print("\nTotal nilai barang dari data asli:")
print(expected_items["price"].sum())

print("\nTotal nilai barang hasil cleaning:")
print(sales["price"].sum())

print("\nApakah total nilai barang konsisten?")
print(
    abs(expected_items["price"].sum() - sales["price"].sum()) < 0.01
)

# 3. Pemeriksaan duplikasi item
print("\nDuplikasi kombinasi order_id dan order_item_id:")
print(sales.duplicated(
    subset=["order_id", "order_item_id"]
).sum())

# 4. Pemeriksaan kategori Unknown
print("\nJumlah item dengan kategori Unknown:")
print(
    (sales["product_category_name_english"] == "Unknown").sum()
)