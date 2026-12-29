
import csv
import mysql.connector
from getpass import getpass

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Masukkan password MySQL: "),
    database="olist_ecommerce"
)

cursor = connection.cursor()

try:
    rows = []

    with open(
        "data/processed/olist_orders_mysql.csv",
        "r",
        encoding="utf-8",
        newline=""
    ) as file:
        reader = csv.DictReader(file)

        for row in reader:
            values = [
                None if value == "NULL" else value
                for value in row.values()
            ]

            rows.append(values)

            if len(rows) == 5:
                break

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

    cursor.executemany(sql, rows)

    print("Jumlah baris yang berhasil diuji:", cursor.rowcount)

    connection.rollback()
    print("ROLLBACK berhasil. Data percobaan tidak disimpan.")

except Exception as error:
    connection.rollback()
    print("Pengujian gagal:", error)

finally:
    cursor.close()
    connection.close()
