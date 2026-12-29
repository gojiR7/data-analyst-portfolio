
import pandas as pd
from pathlib import Path

# Lokasi folder dataset
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "raw"

# Daftar dataset yang akan diperiksa
files = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "category": "product_category_name_translation.csv"
}

# Pemeriksaan setiap dataset
for name, filename in files.items():
    print("\n" + "=" * 60)
    print(f"DATASET: {name.upper()}")
    print("=" * 60)

    file_path = DATA_PATH / filename

    df = pd.read_csv(file_path)

    print("\nJumlah baris dan kolom:")
    print(df.shape)

    print("\nNama kolom:")
    print(df.columns.tolist())

    print("\nTipe data:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nJumlah duplikat:")
    print(df.duplicated().sum())

    print("\nLima data pertama:")
    print(df.head())
