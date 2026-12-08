
from flask import Flask, render_template, request, redirect, url_for, flash

from database import connect_database

from products import (
    add_products,
    update_stock,
    dispatch_stock,
    update_product,
    delete_product
)

from orders import (
    create_order,
    allocate_stock,
    process_stock,
    show_all_orders,
    get_order_status
)


app = Flask(__name__)
app.secret_key = "warehouse-development-key"


# =====================================
# DASHBOARD
# =====================================

@app.route("/")
def home():

    conn, cursor = connect_database()

    try:

        # INVENTORY DATA
        cursor.execute("SELECT * FROM products")
        products = cursor.fetchall()

        cursor.execute("SELECT COUNT(*) FROM products")
        total_products = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COALESCE(SUM(quantity), 0)
            FROM products
        """)
        total_stock = cursor.fetchone()[0]

        # ORDER STATISTICS
        cursor.execute("SELECT COUNT(*) FROM orders")
        total_orders = cursor.fetchone()[0]

        # GET ALL ORDERS
        all_orders = show_all_orders(cursor)

        # ORDER STATUS AND PROGRESS
        order_statuses = {}
        order_progress = {}

        for order in all_orders:

            order_id = order[0]
            required = order[2]
            allocated = order[3]
            processed = order[4]

            order_statuses[order_id] = get_order_status(
                cursor, order_id
            )

            order_progress[order_id] = {
                "allocated": round((allocated / required) * 100),
                "processed": round((processed / required) * 100)
            }

        # SEARCH AND FILTER
        search_id = request.args.get("order_id", "").strip()
        selected_status = request.args.get("status", "")

        orders = all_orders

        if search_id:

            if search_id.isdigit():

                orders = [
                    order for order in orders
                    if order[0] == int(search_id)
                ]

            else:
                orders = []

        valid_statuses = [
            "Pending",
            "Partially Allocated",
            "Fully Allocated",
            "Partially Processed",
            "Completed"
        ]

        if selected_status in valid_statuses:

            orders = [
                order for order in orders
                if order_statuses[order[0]] == selected_status
            ]

        return render_template(
            "index.html",
            products=products,
            orders=orders,
            order_statuses=order_statuses,
            order_progress=order_progress,
            search_id=search_id,
            selected_status=selected_status,
            total_products=total_products,
            total_stock=total_stock,
            total_orders=total_orders
        )

    finally:
        conn.close()


# =====================================
# ADD PRODUCT
# =====================================

@app.route("/add-product", methods=["POST"])
def add_product():

    name = request.form["name"].strip()

    try:

        quantity = int(request.form["quantity"])
        price = float(request.form["price"])

        if not name or quantity < 0 or price < 0:
            flash("Please enter valid product details.", "error")
            return redirect(url_for("home"))

        conn, cursor = connect_database()

        try:

            success, message = add_products(
                cursor, conn, name, quantity, price
            )

            flash(message, "success" if success else "error")

        finally:
            conn.close()

    except ValueError:
        flash("Please enter a valid quantity and price.", "error")

    return redirect(url_for("home"))


# =====================================
# RECEIVE STOCK
# =====================================

@app.route("/receive-stock", methods=["POST"])
def receive_stock():

    name = request.form["name"]

    try:

        incoming_stock = int(request.form["quantity"])

        conn, cursor = connect_database()

        try:

            success, message = update_stock(
                cursor, conn, name, incoming_stock
            )

            flash(message, "success" if success else "error")

        finally:
            conn.close()

    except ValueError:
        flash("Please enter a valid stock quantity.", "error")

    return redirect(url_for("home"))


# =====================================
# DISPATCH STOCK
# =====================================

@app.route("/dispatch-stock", methods=["POST"])
def dispatch_inventory():

    name = request.form["name"]

    try:

        outgoing_stock = int(request.form["quantity"])

        conn, cursor = connect_database()

        try:

            success, message = dispatch_stock(
                cursor, conn, name, outgoing_stock
            )

            flash(message, "success" if success else "error")

        finally:
            conn.close()

    except ValueError:
        flash("Please enter a valid dispatch quantity.", "error")

    return redirect(url_for("home"))


# =====================================
# EDIT PRODUCT
# =====================================

@app.route("/edit-product", methods=["POST"])
def edit_product():

    try:

        product_id = int(request.form["product_id"])
        name = request.form["name"].strip()
        quantity = int(request.form["quantity"])
        price = float(request.form["price"])

        if quantity < 0 or price < 0:
            flash("Quantity and price cannot be negative.", "error")
            return redirect(url_for("home"))

        conn, cursor = connect_database()

        try:

            success, message = update_product(
                cursor,
                conn,
                product_id,
                name,
                quantity,
                price
            )

            flash(message, "success" if success else "error")

        finally:
            conn.close()

    except ValueError:
        flash("Please enter valid product details.", "error")

    return redirect(url_for("home"))


# =====================================
# DELETE PRODUCT
# =====================================

@app.route("/delete-product", methods=["POST"])
def remove_product():

    name = request.form["name"]

    conn, cursor = connect_database()

    try:

        success, message = delete_product(
            cursor, conn, name
        )

        flash(message, "success" if success else "error")

    finally:
        conn.close()

    return redirect(url_for("home"))


# =====================================
# CREATE ORDER
# =====================================

@app.route("/create-order", methods=["POST"])
def add_order():

    try:

        product_id = int(request.form["product_id"])
        quantity = int(request.form["quantity"])
        order_date = request.form["order_date"]

        conn, cursor = connect_database()

        try:

            success, message = create_order(
                cursor,
                conn,
                product_id,
                quantity,
                order_date
            )

            flash(message, "success" if success else "error")

        finally:
            conn.close()

    except ValueError:
        flash("Please enter valid order details.", "error")

    return redirect(url_for("home"))


# =====================================
# ALLOCATE STOCK
# =====================================

@app.route("/allocate-stock", methods=["POST"])
def allocate_order_stock():

    try:

        order_id = int(request.form["order_id"])
        allocation_quantity = int(request.form["quantity"])

        conn, cursor = connect_database()

        try:

            success, message = allocate_stock(
                cursor,
                conn,
                order_id,
                allocation_quantity
            )

            flash(message, "success" if success else "error")

        finally:
            conn.close()

    except ValueError:
        flash("Please enter a valid allocation quantity.", "error")

    return redirect(url_for("home"))


# =====================================
# PROCESS STOCK
# =====================================

@app.route("/process-stock", methods=["POST"])
def process_order_stock():

    try:

        order_id = int(request.form["order_id"])
        processing_quantity = int(request.form["quantity"])

        conn, cursor = connect_database()

        try:

            success, message = process_stock(
                cursor,
                conn,
                order_id,
                processing_quantity
            )

            flash(message, "success" if success else "error")

        finally:
            conn.close()

    except ValueError:
        flash("Please enter a valid processing quantity.", "error")

    return redirect(url_for("home"))


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(debug=True)
