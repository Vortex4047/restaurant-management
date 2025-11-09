from config.db_config import get_connection

def view_menu():
    conn = get_connection()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM menu_items WHERE available = TRUE")
        items = cursor.fetchall()
        
        if items:
            print("\n--- Menu Items ---")
            for item in items:
                print(f"ID: {item[0]}, {item[1]} ({item[2]}) - Rs.{item[3]}")
        else:
            print("No menu items available.")
    except Exception as e:
        print(f"Error fetching menu: {e}")
    finally:
        cursor.close()
        conn.close()
