from config.db_config import get_connection

def generate_bill(order_id, payment_mode):
    conn = get_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        
        # Calculate total amount
        query = """
            SELECT SUM(quantity * price) 
            FROM order_items 
            WHERE order_id = %s
        """
        cursor.execute(query, (order_id,))
        result = cursor.fetchone()
        total_amount = result[0] if result[0] else 0
        
        # Insert bill
        query = "INSERT INTO bills (order_id, total_amount, payment_mode, payment_status) VALUES (%s, %s, %s, 'Paid')"
        cursor.execute(query, (order_id, total_amount, payment_mode))
        conn.commit()
        bill_id = cursor.lastrowid
        
        # Update order status
        cursor.execute("UPDATE orders SET status = 'Completed' WHERE order_id = %s", (order_id,))
        
        # Get table_id and free the table
        cursor.execute("SELECT table_id FROM orders WHERE order_id = %s", (order_id,))
        table_result = cursor.fetchone()
        if table_result:
            cursor.execute("UPDATE tables SET status = 'Available' WHERE table_id = %s", (table_result[0],))
        
        conn.commit()
        
        print(f"\n--- Bill Generated ---")
        print(f"Bill ID: {bill_id}")
        print(f"Order ID: {order_id}")
        print(f"Total Amount: Rs.{total_amount}")
        print(f"Payment Mode: {payment_mode}")
        print(f"Status: Paid")
        
        return bill_id
    except Exception as e:
        print(f"Error generating bill: {e}")
        return False
    finally:
        cursor.close()
        conn.close()
