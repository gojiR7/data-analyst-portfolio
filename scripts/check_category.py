import pandas as pd

df = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

print("--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print("Jumlah baris duplikat:", df.duplicated().sum())

print("\n--- DUPLICATE CATEGORY NAME ---")
print(
    "Jumlah kategori duplikat:",
    df["product_category_name"].duplicated().sum()
)