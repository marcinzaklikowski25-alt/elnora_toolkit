import json
import os
from datetime import datetime

# Assuming utils and file_exporter are available
# from utils import ensure_directories_and_files
# from file_exporter import save_to_file

# For now, define simple functions

def load_customers():
    customers_file = 'data/customers.json'
    if os.path.exists(customers_file):
        with open(customers_file, 'r') as f:
            return json.load(f)
    return []

def save_customers(customers):
    customers_file = 'data/customers.json'
    os.makedirs(os.path.dirname(customers_file), exist_ok=True)
    with open(customers_file, 'w') as f:
        json.dump(customers, f, indent=4)

def load_orders():
    orders_file = 'data/orders.json'
    if os.path.exists(orders_file):
        with open(orders_file, 'r') as f:
            return json.load(f)
    return []

def save_orders(orders):
    orders_file = 'data/orders.json'
    os.makedirs(os.path.dirname(orders_file), exist_ok=True)
    with open(orders_file, 'w') as f:
        json.dump(orders, f, indent=4)

def take_order():
    customers = load_customers()
    print("Available customers:")
    for i, cust in enumerate(customers):
        print(f"{i+1}. {cust['name']}")
    print("0. Add new customer")

    choice = input("Select customer or add new: ").strip()
    if choice == '0':
        name = input("Customer name: ").strip()
        phone = input("Phone: ").strip()
        customers.append({'name': name, 'phone': phone})
        save_customers(customers)
        customer = customers[-1]
    else:
        idx = int(choice) - 1
        customer = customers[idx]

    order = {
        'customer': customer,
        'items': [],
        'total': 0,
        'tax': 0,
        'grand_total': 0,
        'signature': '',
        'date': str(datetime.now())
    }

    while True:
        item = input("Item name (or 'done'): ").strip()
        if item.lower() == 'done':
            break
        qty = float(input("Quantity: "))
        price = float(input("Price per unit: "))
        order['items'].append({'item': item, 'qty': qty, 'price': price})
        order['total'] += qty * price

    tax_rate = float(input("Tax rate (%): ")) / 100
    order['tax'] = order['total'] * tax_rate
    order['grand_total'] = order['total'] + order['tax']

    signature = input("Signature (optional): ").strip()
    order['signature'] = signature

    orders = load_orders()
    orders.append(order)
    save_orders(orders)

    print(f"Order saved. Total: {order['grand_total']}")

def view_orders():
    orders = load_orders()
    for i, order in enumerate(orders):
        print(f"Order {i+1}: Customer {order['customer']['name']}, Total {order['grand_total']}, Date {order['date']}")

def manage_customers():
    while True:
        print("\nCustomer Management")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Back")
        choice = input("Select: ").strip()
        if choice == '1':
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            customers = load_customers()
            customers.append({'name': name, 'phone': phone})
            save_customers(customers)
        elif choice == '2':
            customers = load_customers()
            for cust in customers:
                print(f"Name: {cust['name']}, Phone: {cust['phone']}")
        elif choice == '3':
            break

def menu():
    while True:
        print("\nOrder Taking Module")
        print("1. Take Order")
        print("2. View Orders")
        print("3. Manage Customers")
        print("4. Back")
        choice = input("Select: ").strip()
        if choice == '1':
            take_order()
        elif choice == '2':
            view_orders()
        elif choice == '3':
            manage_customers()
        elif choice == '4':
            break
        else:
            print("Invalid choice.")