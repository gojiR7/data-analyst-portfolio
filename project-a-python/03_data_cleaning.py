
import pandas as pd
from pathlib import Path

# Menentukan lokasi folder
BASE_PATH = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_PATH / "data" / "raw"
PROCESSED_PATH = BASE_PATH / "data" / "processed"

# Membuat folder processed jika belum tersedia
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

# ==========================================
# 1. MEMBACA DATASET
# ==========================================

orders = pd.read_csv(RAW_PATH / "olist_orders_dataset.csv")
items = pd.read_csv(RAW_PATH / "olist_order_items_dataset.csv")
products = pd.read_csv(RAW_PATH / "olist_products_dataset.csv")
customers = pd.read_csv(RAW_PATH / "olist_customers_dataset.csv")
categories = pd.read_csv(
    RAW_PATH / "product_category_name_translation.csv"
)

# ==========================================
# 2. KONVERSI KOLOM TANGGAL
# ==========================================

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

# ==========================================
# 3. FILTER PESANAN DELIVERED
# ==========================================

delivered_orders = orders[
    orders["order_status"] == "delivered"
].copy()

# ==========================================
# 4. GABUNGKAN DATASET
# ==========================================

sales = items.merge(
    delivered_orders,
    on="order_id",
    how="inner",
    validate="many_to_one"
)

sales = sales.merge(
    products,
    on="product_id",
    how="left",
    validate="many_to_one"
)

sales = sales.merge(
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

sales = sales.merge(
    categories,
    on="product_category_name",
    how="left",
    validate="many_to_one"
)

# ==========================================
# 5. PENANGANAN KATEGORI KOSONG
# ==========================================

sales["product_category_name_english"] = (
    sales["product_category_name_english"]
    .fillna("Unknown")
)

# ==========================================
# 6. MEMBUAT KOLOM ANALISIS
# ==========================================

sales["order_month"] = (
    sales["order_purchase_timestamp"]
    .dt.to_period("M")
    .astype("string")
)

sales["total_item_value"] = sales["price"]

sales["total_order_value"] = (
    sales["price"] + sales["freight_value"]
)

# ==========================================
# 7. MENYIMPAN DATASET BERSIH
# ==========================================

output_path = PROCESSED_PATH / "olist_sales_clean.csv"

sales.to_csv(output_path, index=False)

# ==========================================
# 8. RINGKASAN HASIL
# ==========================================

print("=" * 60)
print("HASIL DATA CLEANING")
print("=" * 60)

print("Jumlah baris dataset awal orders:", len(orders))
print("Jumlah pesanan delivered:", len(delivered_orders))
print("Jumlah baris hasil penggabungan:", len(sales))

print("\nMissing values setelah cleaning:")
print(sales.isnull().sum())

print("\nJumlah kategori produk:")
print(sales["product_category_name_english"].nunique())

print("\nTotal nilai produk:")
print(sales["total_item_value"].sum())

print("\nTotal nilai termasuk ongkir:")
print(sales["total_order_value"].sum())

print("\nDataset berhasil disimpan di:")
print(output_path)