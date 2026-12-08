# Warehouse Management System (WMS)

A web-based Warehouse Management System built with Python, Flask, SQLite, HTML and CSS. The application helps manage inventory, create customer orders, allocate stock and track order processing.

**Project Status:** In Development

## Overview

This project started as a Python command-line application and was developed into a Flask web application.

The goal is to simulate real warehouse operations through a simple dashboard, allowing users to manage stock and monitor order progress.

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Jinja2 Templates
- Git and GitHub

## Features Implemented

### Inventory Management
- View available products.
- Add new products.
- Receive incoming stock.
- Dispatch outgoing stock.
- Edit product details.
- Delete products.
- Display total products and stock quantities.

### Order Management
- Create orders linked to inventory products.
- Allocate available stock to orders.
- Automatically deduct allocated stock from inventory.
- Process allocated stock.
- Track allocated and processed quantities.
- Calculate remaining units to process.
- Monitor order statuses.

### Dashboard
- Display inventory statistics.
- View product records.
- Search for orders by ID.
- Filter orders by status.
- Display allocation and processing progress bars.

## How It Works

The system follows a basic warehouse workflow:

1. Products are added to the inventory.
2. Orders are created for specific products.
3. Available stock is allocated to an order.
4. Allocated quantities are deducted from inventory.
5. Warehouse staff process the allocated units.
6. The dashboard displays order progress and status.

## Database

The application uses SQLite to store product and order information.

Main database tables:

- `products` – stores product names, quantities and prices.
- `orders` – stores order quantities, dates, allocated units and processed units.

## Running the Project Locally

1. Clone this repository.
2. Open the project folder in VS Code.
3. Install the required dependency:

```bash
python -m pip install flask
```

4. Run the Flask application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## What I Learned

Through this project, I have developed practical experience with:

- Python functions and modular programming.
- Connecting Python applications to SQLite databases.
- Writing SQL queries and updating database records.
- Building web applications with Flask.
- Handling HTTP routes and form submissions.
- Passing database information into HTML templates using Jinja2.
- Implementing inventory and order-management logic.
- Validating user input and handling database errors.
- Debugging and improving an existing application.

## Future Improvements

- User authentication and role-based access.
- Low-stock alerts.
- Advanced warehouse reports.
- Automated testing.
- Improved dashboard design.
- Deployment to a live hosting platform.

---

**Developer:** Personal Software Development Project

**Purpose:** Practical learning, software development experience and portfolio development.