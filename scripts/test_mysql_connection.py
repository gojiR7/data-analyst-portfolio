
import mysql.connector
from getpass import getpass

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("Masukkan password MySQL: "),
        database="olist_ecommerce",
        port=3306
    )

    if connection.is_connected():
        print("Koneksi ke MySQL berhasil!")
        print("Database:", connection.database)

    connection.close()

except mysql.connector.Error as error:
    print("Koneksi gagal:", error)
