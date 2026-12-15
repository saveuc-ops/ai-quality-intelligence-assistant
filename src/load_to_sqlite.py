# Load CSV data into SQLite

import csv
import sqlite3
from pathlib import Path

# Define project file paths
BASE_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = BASE_DIR / "data" / "northstar_retail_orders.csv"

DB_FILE = BASE_DIR / "data" / "northstar_quality.db"


def load_csv_to_sqlite():
    """Load the defective CSV dataset into a SQLite database"""


    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    with open(CSV_FILE, mode='r', newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        
        # Create the orders table
        cursor.execute("DROP TABLE IF EXISTS orders")

        cursor.execute("""
            CREATE TABLE orders (
                order_line_id TEXT,
                order_id TEXT,
                customer_id TEXT,
                order_date TEXT,
                product_id TEXT,
                quantity TEXT,
                unit_price TEXT,
                email TEXT,
                status TEXT
            )
        """)

        # Insert CSV records into the orders table
        rows = [
            (
                row["order_line_id"],
                row["order_id"],
                row["customer_id"],
                row["order_date"],
                row["product_id"],
                row["quantity"],
                row["unit_price"],
                row["email"],
                row["status"]
            )
            for row in reader
        ]

        cursor.executemany("""
            INSERT INTO orders (
                order_line_id,
                order_id,
                customer_id,
                order_date,
                product_id,
                quantity,
                unit_price,
                email,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, rows)

    print(f"Successfully loaded {len(rows)} records into SQLite.")
    connection.commit()
    connection.close()


if __name__=="__main__":
    load_csv_to_sqlite()