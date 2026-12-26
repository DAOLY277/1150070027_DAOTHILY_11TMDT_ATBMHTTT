
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

if __name__ == "__main__":
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id, name, price, quantity FROM products"
        )

        products = cursor.fetchall()

        print("KET NOI MYSQL THANH CONG!")

        for product in products:
            print(product)

        cursor.close()
        connection.close()

    except mysql.connector.Error as error:
        print("LOI MYSQL:", error)
