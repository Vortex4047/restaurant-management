from modules import customer, staff, table, menu, order, kitchen, billing, inventory
from config.db_config import initialize_database

def main_menu():
    while True:
        print("\n" + "="*50)
        print("RESTAURANT ORDER & KITCHEN MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Customer Management")
        print("2. View Staff")
        print("3. View Tables")
        print("4. View Menu")
        print("5. Create Order")
        print("6. Add Item to Order")
        print("7. Kitchen Tickets")
        print("8. Generate Bill")
        print("9. Inventory Management")
        print("0. Exit")
        print("="*50)
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            customer_menu()
        elif choice == '2':
            staff.view_staff()
        elif choice == '3':
            table.view_tables()
        elif choice == '4':
            menu.view_menu()
        elif choice == '5':
            create_order_flow()
        elif choice == '6':
            add_item_flow()
        elif choice == '7':
            kitchen_menu()
        elif choice == '8':
            billing_flow()
        elif choice == '9':
            inventory_menu()
        elif choice == '0':
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice. Please try again.")

def customer_menu():
    print("\n--- Customer Management ---")
    print("1. Add Customer")
    print("2. View Customers")
    choice = input("Enter choice: ")
    
    if choice == '1':
        name = input("Enter customer name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email (optional): ")
        customer.add_customer(name, phone, email if email else None)
    elif choice == '2':
        customer.view_customers()

def create_order_flow():
    customer_id = int(input("Enter Customer ID: "))
    staff_id = int(input("Enter Staff ID: "))
    table_id = int(input("Enter Table ID: "))
    order.create_order(customer_id, staff_id, table_id)

def add_item_flow():
    order_id = int(input("Enter Order ID: "))
    item_id = int(input("Enter Menu Item ID: "))
    quantity = int(input("Enter Quantity: "))
    order.add_item_to_order(order_id, item_id, quantity)

def kitchen_menu():
    print("\n--- Kitchen Management ---")
    print("1. View Kitchen Tickets")
    print("2. Update Ticket Status")
    choice = input("Enter choice: ")
    
    if choice == '1':
        kitchen.view_kitchen_tickets()
    elif choice == '2':
        ticket_id = int(input("Enter Ticket ID: "))
        print("Status options: Pending, Cooking, Served")
        status = input("Enter new status: ")
        kitchen.update_kitchen_status(ticket_id, status)

def billing_flow():
    order_id = int(input("Enter Order ID: "))
    print("Payment modes: Cash, Card, UPI, Other")
    payment_mode = input("Enter payment mode: ")
    billing.generate_bill(order_id, payment_mode)

def inventory_menu():
    print("\n--- Inventory Management ---")
    print("1. View Inventory")
    print("2. Update Stock")
    choice = input("Enter choice: ")
    
    if choice == '1':
        inventory.view_inventory()
    elif choice == '2':
        ingredient_id = int(input("Enter Ingredient ID: "))
        quantity = float(input("Enter quantity to add: "))
        inventory.update_stock(ingredient_id, quantity)

if __name__ == "__main__":
    # Initialize database on first run
    print("Initializing database...")
    initialize_database()
    print()
    main_menu()
