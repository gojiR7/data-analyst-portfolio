
import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "raw"

# Membaca dataset
orders = pd.read_csv(DATA_PATH / "olist_orders_dataset.csv")
products = pd.read_csv(DATA_PATH / "olist_products_dataset.csv")

# ==========================================
# 1. Pemeriksaan status pesanan
# ==========================================

print("=" * 60)
print("DISTRIBUSI STATUS PESANAN")
print("=" * 60)

print(orders["order_status"].value_counts(dropna=False))

# Missing values berdasarkan status pesanan
print("\nMISSING VALUES BERDASARKAN STATUS PESANAN")

missing_by_status = orders.groupby("order_status").agg(
    total_orders=("order_id", "count"),
    approval_missing=("order_approved_at", lambda x: x.isna().sum()),
    carrier_missing=("order_delivered_carrier_date", lambda x: x.isna().sum()),
    delivery_missing=("order_delivered_customer_date", lambda x: x.isna().sum())
)

print(missing_by_status)

# ==========================================
# 2. Pemeriksaan missing values products
# ==========================================

print("\n" + "=" * 60)
print("POLA MISSING VALUES PRODUCTS")
print("=" * 60)

print(products.isnull().sum())

print("\nJUMLAH PRODUK DENGAN DATA KATEGORI KOSONG:")
print(products["product_category_name"].isna().sum())

print("\nJUMLAH PRODUK DENGAN SEMUA INFORMASI UTAMA KOSONG:")

product_info_columns = [
    "product_category_name",
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty"
]

print(products[product_info_columns].isna().all(axis=1).sum())

print("\nPRODUK DENGAN DIMENSI KOSONG:")
print(
    products[
        products["product_weight_g"].isna()
    ][["product_id", "product_weight_g",
       "product_length_cm", "product_height_cm",
       "product_width_cm"]]
)