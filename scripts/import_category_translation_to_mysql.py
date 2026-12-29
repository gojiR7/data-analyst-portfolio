
import csv
import mysql.connector
from pathlib import Path
from getpass import getpass

CSV_FILE = Path("data/raw/product_category_name_translation.csv")
EXPECTED_ROWS = 71

COLUMNS = [
    "product_category_name",
    "product_category_name_english"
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
        INSERT INTO category_translation (
            product_category_name,
            product_category_name_english
        )
        VALUES (%s, %s)
    """

    batch = []

    with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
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

    if len(batch) != EXPECTED_ROWS:
        raise ValueError(
            f"Jumlah data tidak sesuai: {len(batch)}"
        )

    cursor.executemany(sql, batch)
    connection.commit()

    print("\nIMPORT BERHASIL!")
    print("Total baris:", len(batch))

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
