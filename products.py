
import sqlite3


def show_all_products(cursor):

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    if products:

        for product in products:
            product_id = product[0]
            name = product[1]
            quantity = product[2]
            price = product[3]

            print(
                f"ID: {product_id} | {name} | "
                f"Quantity: {quantity} | Price: R{price:.2f}"
            )

    else:
        print("No products found.")



def add_products(cursor, conn, name, quantity, price):

    if not name.strip():
        return False, "Product name cannot be empty."

    cursor.execute("""
        SELECT name FROM products
        WHERE name = ?
    """, (name,))

    if cursor.fetchone():
        return False, "Product already exists."

    try:
        cursor.execute("""
            INSERT INTO products (name, quantity, price)
            VALUES (?, ?, ?)
        """, (name, quantity, price))

        conn.commit()
        return True, "Product added successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Could not add product. Database error."



def update_stock(cursor, conn, name, incoming_stock):

    if (isinstance(incoming_stock, bool)
            or not isinstance(incoming_stock, int)
            or incoming_stock <= 0):
        return False, "Invalid stock quantity."

    cursor.execute("""
        SELECT quantity FROM products
        WHERE name = ?
    """, (name,))

    current_stock = cursor.fetchone()

    if current_stock is None:
        return False, "Product not found."

    new_stock = current_stock[0] + incoming_stock

    try:
        cursor.execute("""
            UPDATE products
            SET quantity = ?
            WHERE name = ?
        """, (new_stock, name))

        conn.commit()
        return True, "Stock received successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Stock update failed."



def update_product(cursor, conn, product_id, name, quantity, price):

    if not name.strip():
        return False, "Product name cannot be empty."

    if quantity < 0 or price < 0:
        return False, "Quantity and price cannot be negative."

    cursor.execute("""
        SELECT id FROM products
        WHERE name = ? AND id != ?
    """, (name, product_id))

    if cursor.fetchone():
        return False, "Another product already uses that name."

    cursor.execute("""
        SELECT id FROM products
        WHERE id = ?
    """, (product_id,))

    if cursor.fetchone() is None:
        return False, "Product not found."

    try:
        cursor.execute("""
            UPDATE products
            SET name = ?, quantity = ?, price = ?
            WHERE id = ?
        """, (name, quantity, price, product_id))

        conn.commit()
        return True, "Product updated successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Could not update product."


def dispatch_stock(cursor, conn, name, outgoing_stock):

    if (isinstance(outgoing_stock, bool)
            or not isinstance(outgoing_stock, int)
            or outgoing_stock <= 0):
        return False, "Invalid dispatch quantity."

    cursor.execute("""
        SELECT quantity FROM products
        WHERE name = ?
    """, (name,))

    current_stock = cursor.fetchone()

    if current_stock is None:
        return False, "Product not found."

    if outgoing_stock > current_stock[0]:
        return False, "Insufficient stock available."

    new_stock = current_stock[0] - outgoing_stock

    try:
        cursor.execute("""
            UPDATE products
            SET quantity = ?
            WHERE name = ?
        """, (new_stock, name))

        conn.commit()
        return True, "Stock dispatched successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Stock dispatch failed."




def delete_product(cursor, conn, name):

    cursor.execute("""
        SELECT id FROM products
        WHERE name = ?
    """, (name,))

    product = cursor.fetchone()

    if product is None:
        return False, "Product not found."

    try:
        cursor.execute("""
            DELETE FROM products
            WHERE name = ?
        """, (name,))

        conn.commit()
        return True, "Product deleted successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Could not delete product. It may be linked to an order."
