
from database import (
    connect_database,
    create_products_table,
    create_orders_table,
    add_allocation_column
)

from products import (
    show_all_products,
    add_products,
    update_stock,
    dispatch_stock,
    delete_product
)

from orders import (
    create_order,
    allocate_stock,
    process_stock,
    remaining_to_process,
    get_order_status,
    search_order,
    show_all_orders,
    check_orders
)

from helpers import (
    get_integer_input,
    get_float_input,
    get_date_input
)

def warehouse_menu():

    print("\n===== WAREHOUSE MANAGEMENT SYSTEM =====")
    print("1. View all products")
    print("2. Add product")
    print("3. Receive stock")
    print("4. Dispatch stock")
    print("5. Create order")
    print("6. Allocate stock")
    print("7. Process stock")
    print("8. View all orders")
    print("9. Check order status")
    print("10. Search for an order")
    print("0. Exit")

    return input("Select an option: ")


def run_warehouse(cursor, conn):

    while True:

        choice = warehouse_menu()

        if choice == "1":
            show_all_products(cursor)

        elif choice == "2":
            name = input("Enter product name: ")
            quantity = get_integer_input("Enter product quantity: ")
            price = get_float_input("Enter product price: ")

            add_products(cursor, conn, name, quantity, price)

        elif choice == "3":
            name = input("Enter product name: ")
            incoming_stock = get_integer_input(
                "Enter incoming stock quantity: "
            )

            update_stock(cursor, conn, name, incoming_stock)

        elif choice == "4":
            name = input("Enter product name: ")
            outgoing_stock = get_integer_input(
                "Enter outgoing stock quantity: "
            )

            dispatch_stock(cursor, conn, name, outgoing_stock)

        elif choice == "5":
            product_id = get_integer_input("Enter product ID: ")
            quantity = get_integer_input("Enter required quantity: ")
            order_date = get_date_input(
                "Enter order date (DD/MM/YYYY): "
            )

            create_order(cursor, conn, product_id, quantity, order_date)

        elif choice == "6":
            order_id = get_integer_input("Enter order ID: ")
            allocation_quantity = get_integer_input(
                "Enter quantity to allocate: "
            )

            allocate_stock(cursor, conn, order_id, allocation_quantity)

        elif choice == "7":
            order_id = get_integer_input("Enter order ID: ")
            processing_quantity = get_integer_input(
                "Enter quantity to process: "
            )

            process_stock(cursor, conn, order_id, processing_quantity)

        elif choice == "8":
            show_all_orders(cursor)

        elif choice == "9":
            order_id = get_integer_input("Enter order ID: ")
            get_order_status(cursor, order_id)

        elif choice == "10":
            order_id = get_integer_input("Enter order ID: ")
            search_order(cursor, order_id)

        elif choice == "0":
            print("Closing Warehouse Management System.")
            break

        else:
            print("Invalid option. Please try again.")


conn, cursor = connect_database()

try:
    create_products_table(cursor, conn)
    create_orders_table(cursor, conn)
    add_allocation_column(cursor, conn)

    run_warehouse(cursor, conn)

finally:
    conn.close()
