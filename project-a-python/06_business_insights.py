
import pandas as pd
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_PATH / "data" / "processed"

df = pd.read_csv(DATA_PATH / "olist_sales_clean.csv")

# 1. Penjualan bulanan
print("\n=== MONTHLY SALES ===")

monthly = (
    df.groupby("order_month")["total_item_value"]
    .sum()
    .sort_values(ascending=False)
)

print("5 bulan dengan penjualan tertinggi:")
print(monthly.head(5))

# 2. Kategori produk
print("\n=== TOP PRODUCT CATEGORIES ===")

categories = (
    df[df["product_category_name_english"] != "Unknown"]
    .groupby("product_category_name_english")["total_item_value"]
    .sum()
    .sort_values(ascending=False)
)

print(categories.head(10))

# 3. Distribusi nilai pesanan
print("\n=== ORDER VALUE DISTRIBUTION ===")

order_values = (
    df.groupby("order_id")["total_order_value"]
    .sum()
)

print(order_values.describe(
    percentiles=[0.25, 0.50, 0.75, 0.90, 0.95, 0.99]
))

# 4. Penjualan berdasarkan negara bagian
print("\n=== TOP STATES ===")

states = (
    df.groupby("customer_state")["total_item_value"]
    .sum()
    .sort_values(ascending=False)
)

print(states.head(10))

# 5. Hubungan harga dan ongkir
print("\n=== PRICE AND FREIGHT ANALYSIS ===")

correlation = df["price"].corr(df["freight_value"])

print("Korelasi Pearson:", round(correlation, 4))
print("Rata-rata harga produk:", round(df["price"].mean(), 2))
print("Rata-rata ongkir:", round(df["freight_value"].mean(), 2))

# 6. Ringkasan tambahan
print("\n=== OVERALL SUMMARY ===")

print("Total transaksi unik:", df["order_id"].nunique())
print("Total item terjual:", len(df))
print("Total nilai barang:", round(df["price"].sum(), 2))
print("Total ongkir:", round(df["freight_value"].sum(), 2))
