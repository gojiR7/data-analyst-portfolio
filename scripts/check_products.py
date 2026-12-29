import pandas as pd

df = pd.read_csv("data/raw/olist_products_dataset.csv")

print("--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print("Jumlah baris duplikat:", df.duplicated().sum())

print("\n--- DUPLICATE PRODUCT ID ---")
print(
    "Jumlah product_id duplikat:",
    df["product_id"].duplicated().sum()
)