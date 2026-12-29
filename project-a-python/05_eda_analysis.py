
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Lokasi dataset
BASE_PATH = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_PATH / "data" / "processed"
OUTPUT_PATH = BASE_PATH / "project-a-python" / "visualizations"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# Membaca dataset
df = pd.read_csv(DATA_PATH / "olist_sales_clean.csv")

# Pengaturan visualisasi
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)

# ==========================================
# 1. TREN PENJUALAN BULANAN
# ==========================================

monthly_sales = (
    df.groupby("order_month")["total_item_value"]
    .sum()
    .reset_index()
)

plt.figure()
sns.lineplot(
    data=monthly_sales,
    x="order_month",
    y="total_item_value",
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales Value (BRL)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_PATH / "01_monthly_sales.png")
plt.show()

# ==========================================
# 2. TOP 10 KATEGORI PRODUK
# ==========================================

top_categories = (
    df[df["product_category_name_english"] != "Unknown"]
    .groupby("product_category_name_english")["total_item_value"]
    .sum()
    .nlargest(10)
    .sort_values()
)

plt.figure()
top_categories.plot(kind="barh")

plt.title("Top 10 Product Categories by Sales")
plt.xlabel("Sales Value (BRL)")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig(OUTPUT_PATH / "02_top_categories.png")
plt.show()

# ==========================================
# 3. DISTRIBUSI NILAI PESANAN
# ==========================================

order_values = (
    df.groupby("order_id")["total_order_value"]
    .sum()
)

plt.figure()
sns.histplot(order_values, bins=50, kde=True)

plt.title("Distribution of Order Values")
plt.xlabel("Order Value (BRL)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(OUTPUT_PATH / "03_order_distribution.png")
plt.show()

# ==========================================
# 4. TOP 10 NEGARA BAGIAN
# ==========================================

top_states = (
    df.groupby("customer_state")["total_item_value"]
    .sum()
    .nlargest(10)
    .sort_values()
)

plt.figure()
top_states.plot(kind="barh")

plt.title("Top 10 States by Sales Value")
plt.xlabel("Sales Value (BRL)")
plt.ylabel("State")
plt.tight_layout()
plt.savefig(OUTPUT_PATH / "04_top_states.png")
plt.show()

# ==========================================
# 5. HARGA PRODUK VS ONGKOS KIRIM
# ==========================================

plt.figure()
sns.scatterplot(
    data=df,
    x="price",
    y="freight_value",
    alpha=0.3
)

plt.title("Product Price vs Freight Value")
plt.xlabel("Product Price (BRL)")
plt.ylabel("Freight Value (BRL)")
plt.tight_layout()
plt.savefig(OUTPUT_PATH / "05_price_vs_freight.png")
plt.show()

print("EDA selesai!")
print("Jumlah visualisasi:", 5)
print("Lokasi:", OUTPUT_PATH)