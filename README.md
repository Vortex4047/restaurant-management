# Restaurant Order & Kitchen Management System

A comprehensive Python-based system for managing restaurant operations including orders, kitchen tickets, billing, and inventory tracking.

## Features

- Customer Management
- Staff Management
- Table Assignment
- Menu Management
- Order Processing
- Kitchen Ticket System
- Automated Billing
- Inventory Tracking with Recipe Mapping

## Setup Instructions

### 1. Install MySQL
Make sure MySQL is installed and running on your system.

### 2. Create Database
Run the SQL schema file to create the database and tables:

```bash
mysql -u root -p < database/schema.sql
```

Or manually execute the SQL file in MySQL Workbench or command line.

### 3. Configure Database Connection
Edit `config/db_config.py` and update the database credentials:

```python
self.host = 'localhost'
self.user = 'root'
self.password = 'your_password'  # Update this
self.database = 'restaurant_db'
```

### 4. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Application
```bash
python main.py
```

## Usage Flow

1. **Add Customer** - Register customer details
2. **Create Order** - Assign customer, staff, and table
3. **Add Items** - Add menu items to the order
4. **Kitchen Tickets** - Track cooking status
5. **Generate Bill** - Complete order and process payment

## Database Schema

- **customers** - Customer information
- **staff** - Restaurant staff details
- **tables** - Table management
- **menu_items** - Food items with pricing
- **orders** - Order records
- **order_items** - Items in each order
- **kitchen_tickets** - Kitchen status tracking
- **bills** - Payment records
- **ingredients** - Inventory stock
- **menu_item_ingredients** - Recipe mapping

## Technologies

- Python 3.x
- MySQL 8.0+
- mysql-connector-python

## Project Structure

```
restaurant-management/
├── config/
│   ├── __init__.py
│   └── db_config.py
├── database/
│   └── schema.sql
├── modules/
│   ├── __init__.py
│   ├── customer.py
│   ├── staff.py
│   ├── table.py
│   ├── menu.py
│   ├── order.py
│   ├── kitchen.py
│   ├── billing.py
│   └── inventory.py
├── main.py
├── requirements.txt
└── README.md
```
