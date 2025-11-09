import mysql.connector
from mysql.connector import Error

class DatabaseConnection:
    def __init__(self):
        self.host = 'localhost'
        self.user = 'root'
        self.password = 'tiger'  # Update with your MySQL password
        self.database = 'restaurant_db'
        self.connection = None
    
    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                return self.connection
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return None
    
    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()

def initialize_database():
    """Create database and tables if they don't exist"""
    try:
        # Connect without specifying database
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='tiger'  # Update with your MySQL password
        )
        cursor = conn.cursor()
        
        # Create database if not exists
        cursor.execute("CREATE DATABASE IF NOT EXISTS restaurant_db")
        cursor.execute("USE restaurant_db")
        
        # Create tables
        tables = [
            """CREATE TABLE IF NOT EXISTS customers (
                customer_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                phone VARCHAR(15) UNIQUE,
                email VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )""",
            
            """CREATE TABLE IF NOT EXISTS staff (
                staff_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                role VARCHAR(50) NOT NULL,
                phone VARCHAR(15),
                salary DECIMAL(10,2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )""",
            
            """CREATE TABLE IF NOT EXISTS tables (
                table_id INT PRIMARY KEY AUTO_INCREMENT,
                table_number INT UNIQUE NOT NULL,
                capacity INT NOT NULL,
                status ENUM('Available', 'Occupied', 'Reserved') DEFAULT 'Available'
            )""",
            
            """CREATE TABLE IF NOT EXISTS menu_items (
                item_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                category VARCHAR(50) NOT NULL,
                price DECIMAL(10,2) NOT NULL,
                available BOOLEAN DEFAULT TRUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )""",
            
            """CREATE TABLE IF NOT EXISTS orders (
                order_id INT PRIMARY KEY AUTO_INCREMENT,
                customer_id INT,
                staff_id INT,
                table_id INT,
                order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status ENUM('Active', 'Completed', 'Cancelled') DEFAULT 'Active',
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
                FOREIGN KEY (staff_id) REFERENCES staff(staff_id),
                FOREIGN KEY (table_id) REFERENCES tables(table_id)
            )""",
            
            """CREATE TABLE IF NOT EXISTS order_items (
                order_item_id INT PRIMARY KEY AUTO_INCREMENT,
                order_id INT NOT NULL,
                item_id INT NOT NULL,
                quantity INT NOT NULL DEFAULT 1,
                price DECIMAL(10,2) NOT NULL,
                FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
                FOREIGN KEY (item_id) REFERENCES menu_items(item_id)
            )""",
            
            """CREATE TABLE IF NOT EXISTS kitchen_tickets (
                ticket_id INT PRIMARY KEY AUTO_INCREMENT,
                order_id INT NOT NULL,
                status ENUM('Pending', 'Cooking', 'Served') DEFAULT 'Pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE
            )""",
            
            """CREATE TABLE IF NOT EXISTS bills (
                bill_id INT PRIMARY KEY AUTO_INCREMENT,
                order_id INT NOT NULL,
                total_amount DECIMAL(10,2) NOT NULL,
                payment_mode ENUM('Cash', 'Card', 'UPI', 'Other') NOT NULL,
                payment_status ENUM('Paid', 'Pending') DEFAULT 'Pending',
                bill_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (order_id) REFERENCES orders(order_id)
            )""",
            
            """CREATE TABLE IF NOT EXISTS ingredients (
                ingredient_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                unit VARCHAR(20) NOT NULL,
                stock_quantity DECIMAL(10,2) NOT NULL DEFAULT 0,
                reorder_level DECIMAL(10,2) NOT NULL DEFAULT 10,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )""",
            
            """CREATE TABLE IF NOT EXISTS menu_item_ingredients (
                mapping_id INT PRIMARY KEY AUTO_INCREMENT,
                item_id INT NOT NULL,
                ingredient_id INT NOT NULL,
                quantity_required DECIMAL(10,2) NOT NULL,
                FOREIGN KEY (item_id) REFERENCES menu_items(item_id) ON DELETE CASCADE,
                FOREIGN KEY (ingredient_id) REFERENCES ingredients(ingredient_id)
            )"""
        ]
        
        for table_query in tables:
            cursor.execute(table_query)
        
        # Check if sample data exists
        cursor.execute("SELECT COUNT(*) FROM staff")
        if cursor.fetchone()[0] == 0:
            # Insert sample data
            sample_data = [
                "INSERT INTO staff (name, role, phone, salary) VALUES ('John Doe', 'Waiter', '9876543210', 15000.00), ('Jane Smith', 'Chef', '9876543211', 25000.00)",
                "INSERT INTO tables (table_number, capacity, status) VALUES (1, 4, 'Available'), (2, 2, 'Available'), (3, 6, 'Available'), (4, 4, 'Available')",
                "INSERT INTO menu_items (name, category, price) VALUES ('Chicken Biryani', 'Main Course', 250.00), ('Paneer Tikka', 'Starter', 180.00), ('Dal Makhani', 'Main Course', 150.00), ('Gulab Jamun', 'Dessert', 80.00), ('Mango Lassi', 'Beverage', 60.00)",
                "INSERT INTO ingredients (name, unit, stock_quantity, reorder_level) VALUES ('Rice', 'kg', 50.0, 10.0), ('Chicken', 'kg', 30.0, 5.0), ('Paneer', 'kg', 20.0, 5.0), ('Dal', 'kg', 25.0, 5.0), ('Milk', 'liter', 40.0, 10.0)",
                "INSERT INTO menu_item_ingredients (item_id, ingredient_id, quantity_required) VALUES (1, 1, 0.3), (1, 2, 0.25), (2, 3, 0.2), (3, 4, 0.25), (5, 5, 0.3)"
            ]
            
            for data_query in sample_data:
                cursor.execute(data_query)
            
            conn.commit()
            print("Database and tables created successfully with sample data!")
        else:
            print("Database already initialized.")
        
        cursor.close()
        conn.close()
        return True
        
    except Error as e:
        print(f"Error initializing database: {e}")
        return False

def get_connection():
    db = DatabaseConnection()
    return db.connect()
