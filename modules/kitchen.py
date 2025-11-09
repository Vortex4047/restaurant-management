from config.db_config import get_connection

def view_kitchen_tickets():
    conn = get_connection()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        query = """
            SELECT kt.ticket_id, kt.order_id, kt.status, o.table_id, kt.created_at
            FROM kitchen_tickets kt
            JOIN orders o ON kt.order_id = o.order_id
            WHERE o.status = 'Active'
            ORDER BY kt.created_at
        """
        cursor.execute(query)
        tickets = cursor.fetchall()
        
        if tickets:
            print("\n--- Kitchen Tickets ---")
            for ticket in tickets:
                print(f"Ticket ID: {ticket[0]}, Order: {ticket[1]}, Table: {ticket[3]}, Status: {ticket[2]}")
        else:
            print("No active kitchen tickets.")
    except Exception as e:
        print(f"Error fetching kitchen tickets: {e}")
    finally:
        cursor.close()
        conn.close()

def update_kitchen_status(ticket_id, status):
    conn = get_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        query = "UPDATE kitchen_tickets SET status = %s WHERE ticket_id = %s"
        cursor.execute(query, (status, ticket_id))
        conn.commit()
        print(f"Kitchen ticket updated to {status}")
        return True
    except Exception as e:
        print(f"Error updating kitchen ticket: {e}")
        return False
    finally:
        cursor.close()
        conn.close()
