"""Customer Manager Module - Manage customer information."""

import json
import re
from .utils import load_json, save_json
from .file_exporter import save_to_file
from datetime import datetime

CUSTOMERS_FILE = 'data/customers.json'

# Customer categories
CATEGORIES = ['Regular', 'VIP', 'Wholesale', 'Catering', 'Online', 'Walk-in']

def load_customers():
    """Load customers from file."""
    data = load_json(CUSTOMERS_FILE)
    return data if isinstance(data, list) else []

def save_customers(customers):
    """Save customers to file."""
    save_json(CUSTOMERS_FILE, customers)

def validate_phone(phone):
    """Basic phone number validation."""
    # Remove all non-digit characters
    digits = re.sub(r'\D', '', phone)
    return len(digits) >= 10

def validate_email(email):
    """Basic email validation."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def add_customer():
    """Add a new customer."""
    customers = load_customers()
    
    name = input("Customer name: ").strip()
    if not name:
        print("Name is required.")
        return
    
    phone = input("Phone number: ").strip()
    if not validate_phone(phone):
        print("⚠ Invalid phone number format. Please enter at least 10 digits.")
        phone = input("Phone number (required): ").strip()
    
    email = input("Email (optional): ").strip()
    if email and not validate_email(email):
        print("⚠ Invalid email format.")
        email = input("Email (optional, press Enter to skip): ").strip()
    
    address = input("Address (optional): ").strip()
    
    print("\nCategories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"{i}. {cat}")
    try:
        cat_choice = int(input("Select category (or 0 for 'Regular'): ")) - 1
        category = CATEGORIES[cat_choice] if cat_choice >= 0 else 'Regular'
    except (ValueError, IndexError):
        category = 'Regular'
    
    birthday = input("Birthday (MM/DD/YYYY, optional): ").strip()
    if birthday:
        try:
            datetime.strptime(birthday, '%m/%d/%Y')
        except ValueError:
            print("⚠ Invalid date format. Use MM/DD/YYYY")
            birthday = ""
    
    notes = input("Notes (optional): ").strip()
    
    customer = {
        'name': name,
        'phone': phone,
        'email': email,
        'address': address,
        'category': category,
        'birthday': birthday,
        'notes': notes,
        'loyalty_points': 0,
        'total_orders': 0,
        'total_spent': 0.0,
        'last_order_date': '',
        'date_added': datetime.now().strftime('%Y-%m-%d'),
        'order_history': []
    }
    
    customers.append(customer)
    save_customers(customers)
    print(f"✓ Added customer: {name}")

def view_customers():
    """View all customers with filtering."""
    customers = load_customers()
    
    if not customers:
        print("No customers in database.")
        return
    
    print("\nView Options:")
    print("1. View all customers")
    print("2. View by category")
    print("3. View VIP customers")
    print("4. View customers with birthdays this month")
    
    choice = input("Select: ").strip()
    
    filtered_customers = customers
    
    if choice == '1':
        pass  # Show all
    
    elif choice == '2':
        print("\nCategories:")
        for i, cat in enumerate(CATEGORIES, 1):
            count = sum(1 for c in customers if c.get('category', 'Regular') == cat)
            print(f"{i}. {cat} ({count})")
        
        try:
            cat_choice = int(input("Select category: ")) - 1
            category = CATEGORIES[cat_choice]
            filtered_customers = [c for c in customers if c.get('category', 'Regular') == category]
        except (ValueError, IndexError):
            print("Invalid selection")
            return
    
    elif choice == '3':
        filtered_customers = [c for c in customers if c.get('category') == 'VIP']
    
    elif choice == '4':
        current_month = datetime.now().month
        filtered_customers = []
        for c in customers:
            if c.get('birthday'):
                try:
                    bday_month = datetime.strptime(c['birthday'], '%m/%d/%Y').month
                    if bday_month == current_month:
                        filtered_customers.append(c)
                except ValueError:
                    pass
    
    if not filtered_customers:
        print("No customers found.")
        return
    
    print(f"\nCustomer List ({len(filtered_customers)} customers):")
    print("-" * 80)
    for i, cust in enumerate(filtered_customers, 1):
        category = cust.get('category', 'Regular')
        points = cust.get('loyalty_points', 0)
        spent = cust.get('total_spent', 0)
        print(f"{i:2}. {cust['name']:<25} {cust['phone']:<15} {category:<10} "
              f"Points: {points:<4} Spent: ${spent:<8.2f}")
    
    # Option to view detailed info
    try:
        detail_choice = input("\nEnter customer number for details (or press Enter to skip): ").strip()
        if detail_choice:
            idx = int(detail_choice) - 1
            if 0 <= idx < len(filtered_customers):
                view_customer_details(filtered_customers[idx])
    except ValueError:
        pass

def view_customer_details(customer):
    """View detailed customer information."""
    print(f"\n{'='*60}")
    print(f"CUSTOMER DETAILS: {customer['name'].upper()}")
    print(f"{'='*60}")
    print(f"Phone:        {customer['phone']}")
    print(f"Email:        {customer.get('email', 'N/A')}")
    print(f"Address:      {customer.get('address', 'N/A')}")
    print(f"Category:     {customer.get('category', 'Regular')}")
    print(f"Birthday:     {customer.get('birthday', 'N/A')}")
    print(f"Date Added:   {customer['date_added']}")
    print(f"Loyalty Points: {customer.get('loyalty_points', 0)}")
    print(f"Total Orders: {customer.get('total_orders', 0)}")
    print(f"Total Spent:  ${customer.get('total_spent', 0):.2f}")
    print(f"Last Order:   {customer.get('last_order_date', 'Never')}")
    
    if customer.get('notes'):
        print(f"\nNotes: {customer['notes']}")
    
    order_history = customer.get('order_history', [])
    if order_history:
        print(f"\nRecent Orders ({len(order_history)} total):")
        for order in order_history[-5:]:  # Show last 5
            print(f"  {order.get('date', 'N/A')}: ${order.get('total', 0):.2f}")

def search_customers():
    """Search customers by name, phone, or email."""
    customers = load_customers()
    
    if not customers:
        print("No customers in database.")
        return
    
    search_term = input("Search (name, phone, or email): ").strip().lower()
    
    results = []
    for cust in customers:
        if (search_term in cust['name'].lower() or
            search_term in cust['phone'] or
            search_term in cust.get('email', '').lower()):
            results.append(cust)
    
    if not results:
        print("No customers found.")
        return
    
    print(f"\nFound {len(results)} customer(s):")
    print("-" * 80)
    for i, cust in enumerate(results, 1):
        print(f"{i}. {cust['name']:<25} {cust['phone']:<15} {cust.get('category', 'Regular')}")
    
    try:
        choice = input("\nEnter number for details (or press Enter): ").strip()
        if choice:
            idx = int(choice) - 1
            if 0 <= idx < len(results):
                view_customer_details(results[idx])
    except ValueError:
        pass

def update_customer():
    """Update customer information."""
    customers = load_customers()
    
    if not customers:
        print("No customers to update.")
        return
    
    # Search first
    search = input("Search customer (or press Enter to see all): ").strip()
    if search:
        results = [c for c in customers if search.lower() in c['name'].lower()]
        if not results:
            print("No customers found.")
            return
        customers = results
    
    print("\nAvailable customers:")
    for i, cust in enumerate(customers, 1):
        print(f"{i}. {cust['name']} ({cust['phone']})")
    
    try:
        choice = int(input("Select customer to update: ")) - 1
        customer = customers[choice]
        
        print(f"\nUpdating {customer['name']}")
        print("1. Contact Info")
        print("2. Category & Status")
        print("3. Loyalty Points")
        print("4. Notes")
        print("5. Birthday")
        
        update_choice = input("What to update: ").strip()
        
        if update_choice == '1':
            phone = input(f"Phone ({customer['phone']}): ").strip() or customer['phone']
            if not validate_phone(phone):
                print("⚠ Invalid phone format")
                phone = customer['phone']
            customer['phone'] = phone
            
            email = input(f"Email ({customer.get('email', 'N/A')}): ").strip() or customer.get('email', '')
            if email and not validate_email(email):
                print("⚠ Invalid email format")
                email = customer.get('email', '')
            customer['email'] = email
            
            customer['address'] = input(f"Address ({customer.get('address', 'N/A')}): ").strip() or customer.get('address', '')
        
        elif update_choice == '2':
            print("Categories:")
            for i, cat in enumerate(CATEGORIES, 1):
                print(f"{i}. {cat}")
            try:
                cat_choice = int(input("Select category: ")) - 1
                customer['category'] = CATEGORIES[cat_choice]
            except (ValueError, IndexError):
                pass
        
        elif update_choice == '3':
            try:
                points = int(input(f"Loyalty points ({customer.get('loyalty_points', 0)}): "))
                customer['loyalty_points'] = points
            except ValueError:
                print("Invalid number")
        
        elif update_choice == '4':
            customer['notes'] = input(f"Notes ({customer.get('notes', 'N/A')}): ").strip() or customer.get('notes', '')
        
        elif update_choice == '5':
            birthday = input(f"Birthday ({customer.get('birthday', 'N/A')}): ").strip()
            if birthday:
                try:
                    datetime.strptime(birthday, '%m/%d/%Y')
                    customer['birthday'] = birthday
                except ValueError:
                    print("⚠ Invalid date format")
        
        save_customers(load_customers())  # Reload and save to preserve all data
        print("✓ Customer updated")
    
    except (ValueError, IndexError):
        print("Invalid selection")

def delete_customer():
    """Delete a customer."""
    customers = load_customers()
    
    if not customers:
        print("No customers to delete.")
        return
    
    search = input("Search customer (or press Enter to see all): ").strip()
    if search:
        results = [c for c in customers if search.lower() in c['name'].lower()]
        if not results:
            print("No customers found.")
            return
        customers = results
    
    print("\nAvailable customers:")
    for i, cust in enumerate(customers, 1):
        print(f"{i}. {cust['name']} ({cust['phone']})")
    
    try:
        choice = int(input("Select customer to delete: ")) - 1
        deleted = customers.pop(choice)
        save_customers(load_customers())  # Reload to get full list, then remove
        print(f"✓ Deleted {deleted['name']}")
    except (ValueError, IndexError):
        print("Invalid selection")

def export_customers():
    """Export customer database to file."""
    customers = load_customers()
    
    if not customers:
        print("No customers to export.")
        return
    
    report = "CUSTOMER DATABASE REPORT\n"
    report += "=" * 80 + "\n"
    report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    report += f"Total Customers: {len(customers)}\n"
    report += "=" * 80 + "\n\n"
    
    for category in CATEGORIES:
        cat_customers = [c for c in customers if c.get('category', 'Regular') == category]
        if cat_customers:
            report += f"{category} Customers ({len(cat_customers)})\n"
            report += "-" * 80 + "\n"
            for cust in cat_customers:
                report += f"Name: {cust['name']}\n"
                report += f"Phone: {cust['phone']}\n"
                if cust.get('email'):
                    report += f"Email: {cust['email']}\n"
                if cust.get('address'):
                    report += f"Address: {cust['address']}\n"
                report += f"Category: {cust.get('category', 'Regular')}\n"
                report += f"Loyalty Points: {cust.get('loyalty_points', 0)}\n"
                report += f"Total Spent: ${cust.get('total_spent', 0):.2f}\n"
                if cust.get('birthday'):
                    report += f"Birthday: {cust['birthday']}\n"
                if cust.get('notes'):
                    report += f"Notes: {cust['notes']}\n"
                report += "\n"
    
    filename = f"customer_database_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    save_to_file(filename, report)
    print(f"✓ Exported to {filename}")

def print_customer_list():
    """Print a vague customer list."""
    customers = load_customers()
    
    if not customers:
        print("No customers to print.")
        return
    
    print("\nSelect print format:")
    print("1. Vague list (names and phone numbers only)")
    print("2. Detailed list (all info)")
    
    choice = input("Select: ").strip()
    
    if choice == '1':
        output = "CUSTOMER LIST\n"
        output += "=" * 40 + "\n"
        output += f"Generated: {datetime.now().strftime('%Y-%m-%d')}\n"
        output += f"Total Customers: {len(customers)}\n"
        output += "=" * 40 + "\n\n"
        
        for cust in sorted(customers, key=lambda x: x['name']):
            output += f"{cust['name']:<25} {cust['phone']}\n"
    
    elif choice == '2':
        output = "DETAILED CUSTOMER LIST\n"
        output += "=" * 60 + "\n"
        output += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        output += f"Total Customers: {len(customers)}\n"
        output += "=" * 60 + "\n\n"
        
        for category in CATEGORIES:
            cat_customers = [c for c in customers if c.get('category', 'Regular') == category]
            if cat_customers:
                output += f"{category} Customers:\n"
                output += "-" * 60 + "\n"
                for cust in sorted(cat_customers, key=lambda x: x['name']):
                    output += f"Name: {cust['name']}\n"
                    output += f"Phone: {cust['phone']}\n"
                    if cust.get('email'):
                        output += f"Email: {cust['email']}\n"
                    if cust.get('address'):
                        output += f"Address: {cust['address']}\n"
                    output += f"Category: {cust.get('category', 'Regular')}\n"
                    output += f"Loyalty Points: {cust.get('loyalty_points', 0)}\n"
                    output += f"Total Spent: ${cust.get('total_spent', 0):.2f}\n"
                    if cust.get('birthday'):
                        output += f"Birthday: {cust['birthday']}\n"
                    output += "\n"
    
    else:
        print("Invalid choice")
        return
    
    print(output)
    
    save_choice = input("Save to file? (y/n): ").strip().lower()
    if save_choice == 'y':
        filename = f"customer_list_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_to_file(filename, output)
        print(f"✓ Saved to {filename}")

def menu():
    """Customer manager menu."""
    while True:
        print("\n" + "="*50)
        print("CUSTOMER MANAGER")
        print("="*50)
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Search Customers")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("6. Print Customer List")
        print("7. Export Database")
        print("8. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            add_customer()
        elif choice == '2':
            view_customers()
        elif choice == '3':
            search_customers()
        elif choice == '4':
            update_customer()
        elif choice == '5':
            delete_customer()
        elif choice == '6':
            print_customer_list()
        elif choice == '7':
            export_customers()
        elif choice == '8':
            break
        else:
            print("Invalid choice")
