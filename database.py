
import sqlite3


def connect_database():

    conn = sqlite3.connect("Inventory.db")
    conn.execute("PRAGMA foreign_keys = ON")

    cursor = conn.cursor()

    return conn, cursor


def create_products_table(cursor, conn):

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL
        )
    """)

    conn.commit()


def create_orders_table(cursor, conn):

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            allocated_units INTEGER NOT NULL DEFAULT 0,
            processed_units INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)

    conn.commit()


def add_allocation_column(cursor, conn):

    cursor.execute("PRAGMA table_info(orders)")
    columns = [column[1] for column in cursor.fetchall()]

    if "allocated_units" not in columns:
        cursor.execute("""
            ALTER TABLE orders
            ADD COLUMN allocated_units INTEGER NOT NULL DEFAULT 0
        """)
        print("Allocation column added successfully.")

    if "processed_units" not in columns:
        cursor.execute("""
            ALTER TABLE orders
            ADD COLUMN processed_units INTEGER NOT NULL DEFAULT 0
        """)
        print("Processed column added successfully.")

    conn.commit()
