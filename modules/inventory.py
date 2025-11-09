from config.db_config import get_connection

def view_inventory():
    conn = get_connection()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM ingredients")
        ingredients = cursor.fetchall()
        
        if ingredients:
            print("\n--- Inventory Status ---")
            for ing in ingredients:
                status = "LOW STOCK" if ing[3] <= ing[4] else "OK"
                print(f"ID: {ing[0]}, {ing[1]}: {ing[3]} {ing[2]} [{status}]")
        else:
            print("No ingredients found.")
    except Exception as e:
        print(f"Error fetching inventory: {e}")
    finally:
        cursor.close()
        conn.close()

def update_stock(ingredient_id, quantity):
    conn = get_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        query = "UPDATE ingredients SET stock_quantity = stock_quantity + %s WHERE ingredient_id = %s"
        cursor.execute(query, (quantity, ingredient_id))
        conn.commit()
        print(f"Stock updated successfully!")
        return True
    except Exception as e:
        print(f"Error updating stock: {e}")
        return False
    finally:
        cursor.close()
        conn.close()
