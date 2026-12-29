
import csv
import mysql.connector
from getpass import getpass
from pathlib import Path

# Konfigurasi
CSV_FILE = Path("data/processed/olist_orders_mysql.csv")
BATCH_SIZE = 1000
EXPECTED_ROWS = 99441

COLUMNS = [
    "order_id",
    "customer_id",
    "order_status",
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

connection = None
cursor = None

try:
    # Koneksi ke MySQL
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("Masukkan password MySQL: "),
        database="olist_ecommerce",
        port=3306
    )

    cursor = connection.cursor()

    sql = """
    INSERT INTO orders (
        order_id,
        customer_id,
        order_status,
        order_purchase_timestamp,
        order_approved_at,
        order_delivered_carrier_date,
        order_delivered_customer_date,
        order_estimated_delivery_date
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    total_inserted = 0
    batch = []

    print("\nMemulai import dataset...")

    with CSV_FILE.open(
        "r",
        encoding="utf-8",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        if reader.fieldnames != COLUMNS:
            raise ValueError("Header CSV tidak sesuai!")

        for row in reader:
            values = tuple(
                None if row[column] == "NULL" else row[column]
                for column in COLUMNS
            )

            if not values[0]:
                raise ValueError("Ditemukan order_id kosong!")

            batch.append(values)

            if len(batch) == BATCH_SIZE:
                cursor.executemany(sql, batch)
                total_inserted += len(batch)
                batch.clear()

                print(
                    f"Berhasil diproses: "
                    f"{total_inserted:,}/{EXPECTED_ROWS:,}"
                )

        # Memproses sisa baris
        if batch:
            cursor.executemany(sql, batch)
            total_inserted += len(batch)

    # Validasi sebelum menyimpan transaksi
    if total_inserted != EXPECTED_ROWS:
        raise ValueError(
            f"Jumlah baris tidak sesuai: {total_inserted}"
        )

    connection.commit()

    print("\nIMPORT BERHASIL!")
    print("Total baris:", total_inserted)

except Exception as error:
    if connection and connection.is_connected():
        connection.rollback()

    print("\nIMPORT GAGAL!")
    print("Error:", error)
    print("Transaksi dibatalkan dengan ROLLBACK.")

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()

    print("\nKoneksi MySQL ditutup.")
