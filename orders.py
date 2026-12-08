
import sqlite3


# CREATE ORDER
def create_order(cursor, conn, product_id, quantity, order_date):

    if isinstance(product_id, bool) or not isinstance(product_id, int) or product_id <= 0:
        return False, "Invalid product ID."

    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
        return False, "Order quantity must be greater than zero."

    if not order_date or not order_date.strip():
        return False, "Order date is required."

    cursor.execute("""
        SELECT id FROM products
        WHERE id = ?
    """, (product_id,))

    if cursor.fetchone() is None:
        return False, "Product not found."

    try:
        cursor.execute("""
            INSERT INTO orders (product_id, quantity, order_date)
            VALUES (?, ?, ?)
        """, (product_id, quantity, order_date))

        conn.commit()
        return True, "Order created successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Could not create order."


# ALLOCATE STOCK
def allocate_stock(cursor, conn, order_id, allocation_quantity):

    if isinstance(allocation_quantity, bool) or not isinstance(allocation_quantity, int) or allocation_quantity <= 0:
        return False, "Invalid allocation quantity."

    cursor.execute("""
        SELECT product_id, quantity, allocated_units
        FROM orders
        WHERE id = ?
    """, (order_id,))

    order = cursor.fetchone()

    if order is None:
        return False, "Order not found."

    product_id, required_quantity, allocated_quantity = order

    remaining_quantity = required_quantity - allocated_quantity

    if allocation_quantity > remaining_quantity:
        return False, "Allocation exceeds the remaining order quantity."

    cursor.execute("""
        SELECT quantity FROM products
        WHERE id = ?
    """, (product_id,))

    product = cursor.fetchone()

    if product is None:
        return False, "Product not found."

    available_stock = product[0]

    if allocation_quantity > available_stock:
        return False, "Insufficient stock available."

    try:
        cursor.execute("""
            UPDATE products
            SET quantity = quantity - ?
            WHERE id = ?
        """, (allocation_quantity, product_id))

        cursor.execute("""
            UPDATE orders
            SET allocated_units = allocated_units + ?
            WHERE id = ?
        """, (allocation_quantity, order_id))

        conn.commit()
        return True, "Stock allocated successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Stock allocation failed."


# PROCESS STOCK
def process_stock(cursor, conn, order_id, processing_quantity):

    if isinstance(processing_quantity, bool) or not isinstance(processing_quantity, int) or processing_quantity <= 0:
        return False, "Invalid processing quantity."

    cursor.execute("""
        SELECT quantity, allocated_units, processed_units
        FROM orders
        WHERE id = ?
    """, (order_id,))

    order = cursor.fetchone()

    if order is None:
        return False, "Order not found."

    required_quantity, allocated_quantity, processed_quantity = order

    remaining_allocated = allocated_quantity - processed_quantity

    if processing_quantity > remaining_allocated:
        return False, "Cannot process more than the allocated quantity."

    try:
        cursor.execute("""
            UPDATE orders
            SET processed_units = processed_units + ?
            WHERE id = ?
        """, (processing_quantity, order_id))

        conn.commit()
        return True, "Stock processed successfully."

    except sqlite3.Error:
        conn.rollback()
        return False, "Stock processing failed."


# REMAINING UNITS TO PROCESS
def remaining_to_process(cursor, order_id):

    cursor.execute("""
        SELECT allocated_units, processed_units
        FROM orders
        WHERE id = ?
    """, (order_id,))

    order = cursor.fetchone()

    if order is None:
        return None

    return order[0] - order[1]


# GET ORDER STATUS
def get_order_status(cursor, order_id):

    cursor.execute("""
        SELECT quantity, allocated_units, processed_units
        FROM orders
        WHERE id = ?
    """, (order_id,))

    order = cursor.fetchone()

    if order is None:
        return None

    required, allocated, processed = order

    if processed == required:
        return "Completed"

    elif processed > 0:
        return "Partially Processed"

    elif allocated == required:
        return "Fully Allocated"

    elif allocated > 0:
        return "Partially Allocated"

    return "Pending"


# SEARCH FOR ONE ORDER
def search_order(cursor, order_id):

    cursor.execute("""
        SELECT
            orders.id,
            products.name,
            orders.quantity,
            orders.allocated_units,
            orders.processed_units,
            orders.order_date
        FROM orders
        JOIN products ON orders.product_id = products.id
        WHERE orders.id = ?
    """, (order_id,))

    order = cursor.fetchone()

    return order


# GET ALL ORDERS
def show_all_orders(cursor):

    cursor.execute("""
        SELECT
            orders.id,
            products.name,
            orders.quantity,
            orders.allocated_units,
            orders.processed_units,
            orders.order_date
        FROM orders
        JOIN products ON orders.product_id = products.id
        ORDER BY orders.id DESC
    """)

    return cursor.fetchall()


# CHECK ORDER PROGRESS
def check_orders(cursor):

    cursor.execute("""
        SELECT
            id,
            quantity,
            allocated_units,
            processed_units
        FROM orders
        ORDER BY id DESC
    """)

    return cursor.fetchall()
