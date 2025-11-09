from config.db_config import get_connection

def view_tables():
    conn = get_connection()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tables")
        tables = cursor.fetchall()
        
        if tables:
            print("\n--- Table Status ---")
            for table in tables:
                print(f"Table {table[1]}: Capacity {table[2]}, Status: {table[3]}")
        else:
            print("No tables found.")
    except Exception as e:
        print(f"Error fetching tables: {e}")
    finally:
        cursor.close()
        conn.close()

def update_table_status(table_id, status):
    conn = get_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        query = "UPDATE tables SET status = %s WHERE table_id = %s"
        cursor.execute(query, (status, table_id))
        conn.commit()
        print(f"Table status updated to {status}")
        return True
    except Exception as e:
        print(f"Error updating table: {e}")
        return False
    finally:
        cursor.close()
        conn.close()
