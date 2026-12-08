
from datetime import datetime


def get_integer_input(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Please enter a number greater than zero.")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_float_input(message):
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Price must be greater than zero.")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a valid price.")


def get_date_input(message):
    while True:
        date = input(message)

        try:
            datetime.strptime(date, "%d/%m/%Y")
            return date

        except ValueError:
            print("Invalid date. Use DD/MM/YYYY.")
