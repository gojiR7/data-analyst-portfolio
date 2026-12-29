import pandas as pd

df = pd.read_csv("data/raw/olist_customers_dataset.csv")

print("--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print("Jumlah baris duplikat:", df.duplicated().sum())

print("\n--- DUPLICATE CUSTOMER ID ---")
print(
    "Jumlah customer_id duplikat:",
    df["customer_id"].duplicated().sum()
)

print("\n--- DUPLICATE CUSTOMER UNIQUE ID ---")
print(
    "Jumlah customer_unique_id duplikat:",
    df["customer_unique_id"].duplicated().sum()
)