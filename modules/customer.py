from config.db_config import get_connection

def add_customer(name, phone, email=None):
    conn = get_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        query = "INSERT INTO customers (name, phone, email) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, phone, email))
        conn.commit()
        customer_id = cursor.lastrowid
        print(f"Customer added successfully! ID: {customer_id}")
        return customer_id
    except Exception as e:
        print(f"Error adding customer: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def view_customers():
    conn = get_connection()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM customers")
        customers = cursor.fetchall()
        
        if customers:
            print("\n--- Customer List ---")
            for customer in customers:
                print(f"ID: {customer[0]}, Name: {customer[1]}, Phone: {customer[2]}, Email: {customer[3]}")
        else:
            print("No customers found.")
    except Exception as e:
        print(f"Error fetching customers: {e}")
    finally:
        cursor.close()
        conn.close()
