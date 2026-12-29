import pandas as pd
from pathlib import Path

data_path = Path("data/raw")

files = [
    "olist_order_items_dataset.csv",
    "olist_products_dataset.csv",
    "olist_customers_dataset.csv",
    "product_category_name_translation.csv"
]

for file in files:
    df = pd.read_csv(data_path / file)

    print(f"\n--- {file} ---")
    print("Jumlah baris:", len(df))
    print("Jumlah kolom:", len(df.columns))
    print("Nama kolom:", list(df.columns))