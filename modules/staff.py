from config.db_config import get_connection

def view_staff():
    conn = get_connection()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM staff")
        staff_list = cursor.fetchall()
        
        if staff_list:
            print("\n--- Staff List ---")
            for staff in staff_list:
                print(f"ID: {staff[0]}, Name: {staff[1]}, Role: {staff[2]}, Phone: {staff[3]}")
        else:
            print("No staff found.")
    except Exception as e:
        print(f"Error fetching staff: {e}")
    finally:
        cursor.close()
        conn.close()
