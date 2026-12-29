
import csv
import mysql.connector
from pathlib import Path
from getpass import getpass

CSV_FILE = Path("data/raw/olist_order_items_dataset.csv")
BATCH_SIZE = 1000
EXPECTED_ROWS = 112650

COLUMNS = [
    "order_id",
    "order_item_id",
    "product_id",
    "seller_id",
    "shipping_limit_date",
    "price",
    "freight_value"
]

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("Masukkan password MySQL: "),
        database="olist_ecommerce",
        port=3306
    )

    cursor = connection.cursor()

    sql = """
        INSERT INTO order_items (
            order_id,
            order_item_id,
            product_id,
            seller_id,
            shipping_limit_date,
            price,
            freight_value
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    total_inserted = 0
    batch = []

    with open(CSV_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != COLUMNS:
            raise ValueError(
                f"Kolom CSV tidak sesuai: {reader.fieldnames}"
            )

        for row in reader:
            values = tuple(
                None if row[column] in ("", "NULL") else row[column]
                for column in COLUMNS
            )

            batch.append(values)

            if len(batch) >= BATCH_SIZE:
                cursor.executemany(sql, batch)
                total_inserted += len(batch)
                batch.clear()

                print("Berhasil diproses:", total_inserted)

        if batch:
            cursor.executemany(sql, batch)
            total_inserted += len(batch)

    if total_inserted != EXPECTED_ROWS:
        raise ValueError(
            f"Jumlah data tidak sesuai: {total_inserted}"
        )

    connection.commit()

    print("\nIMPORT BERHASIL!")
    print("Total baris:", total_inserted)

except Exception as error:
    if connection and connection.is_connected():
        connection.rollback()

    print("\nIMPORT GAGAL!")
    print("Penyebab:", error)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()

    print("Koneksi MySQL ditutup.")
