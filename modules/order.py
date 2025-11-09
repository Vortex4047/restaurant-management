from config.db_config import get_connection

def create_order(customer_id, staff_id, table_id):
    conn = get_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        query = "INSERT INTO orders (customer_id, staff_id, table_id) VALUES (%s, %s, %s)"
        cursor.execute(query, (customer_id, staff_id, table_id))
        conn.commit()
        order_id = cursor.lastrowid
        
        # Update table status to Occupied
        cursor.execute("UPDATE tables SET status = 'Occupied' WHERE table_id = %s", (table_id,))
        conn.commit()
        
        # Create kitchen ticket
        cursor.execute("INSERT INTO kitchen_tickets (order_id) VALUES (%s)", (order_id,))
        conn.commit()
        
        print(f"Order created successfully! Order ID: {order_id}")
        return order_id
    except Exception as e:
        print(f"Error creating order: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def add_item_to_order(order_id, item_id, quantity):
    conn = get_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        
        # Get item price
        cursor.execute("SELECT price FROM menu_items WHERE item_id = %s", (item_id,))
        result = cursor.fetchone()
        if not result:
            print("Menu item not found.")
            return False
        
        price = result[0]
        
        # Add to order_items
        query = "INSERT INTO order_items (order_id, item_id, quantity, price) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (order_id, item_id, quantity, price))
        conn.commit()
        
        # Deduct ingredients from inventory
        cursor.execute("""
            SELECT ingredient_id, quantity_required 
            FROM menu_item_ingredients 
            WHERE item_id = %s
        """, (item_id,))
        ingredients = cursor.fetchall()
        
        for ing_id, qty_req in ingredients:
            total_qty = qty_req * quantity
            cursor.execute("""
                UPDATE ingredients 
                SET stock_quantity = stock_quantity - %s 
                WHERE ingredient_id = %s
            """, (total_qty, ing_id))
        
        conn.commit()
        print(f"Item added to order! Quantity: {quantity}")
        return True
    except Exception as e:
        print(f"Error adding item to order: {e}")
        return False
    finally:
        cursor.close()
        conn.close()
