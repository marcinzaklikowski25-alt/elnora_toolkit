"""Order Manager Module - Comprehensive POS and Order Management System."""

import json
import os
from datetime import datetime, timedelta
from .utils import load_json, save_json
from .file_exporter import save_to_file
from .customer_manager import load_customers as load_customer_data
from .recipe_scaler import load_recipes
from .ingredient_manager import load_ingredients

ORDERS_FILE = 'data/orders.json'
ORDER_TEMPLATES_FILE = 'data/order_templates.json'

# Order status constants
ORDER_STATUSES = ['pending', 'confirmed', 'preparing', 'ready', 'completed', 'cancelled']
PAYMENT_METHODS = ['cash', 'card', 'account', 'online', 'check']
ORDER_TYPES = ['dine_in', 'takeout', 'delivery', 'catering', 'phone', 'online']

def load_orders():
    """Load orders from file."""
    data = load_json(ORDERS_FILE)
    return data if isinstance(data, list) else []

def save_orders(orders):
    """Save orders to file."""
    save_json(ORDERS_FILE, orders)

def load_order_templates():
    """Load order templates from file."""
    data = load_json(ORDER_TEMPLATES_FILE)
    return data if isinstance(data, dict) else {}

def save_order_templates(templates):
    """Save order templates to file."""
    save_json(ORDER_TEMPLATES_FILE, templates)

def generate_order_number():
    """Generate a unique order number."""
    orders = load_orders()
    if not orders:
        return "ORD-0001"

    # Find the highest order number
    max_num = 0
    for order in orders:
        order_num = order.get('order_number', '')
        if order_num.startswith('ORD-'):
            try:
                num = int(order_num[4:])
                max_num = max(max_num, num)
            except ValueError:
                continue

    return f"ORD-{max_num + 1:04d}"

def create_order(customer_id=None, order_type='takeout'):
    """Create a new order with enhanced structure."""
    order_number = generate_order_number()

    order = {
        'order_number': order_number,
        'customer_id': customer_id,
        'order_type': order_type,
        'status': 'pending',
        'status_history': [{
            'status': 'pending',
            'timestamp': datetime.now().isoformat(),
            'note': 'Order created'
        }],
        'items': [],
        'subtotal': 0.0,
        'tax_rate': 0.0875,  # Default 8.75% tax
        'tax_amount': 0.0,
        'delivery_fee': 0.0,
        'discount_amount': 0.0,
        'grand_total': 0.0,
        'payment_method': None,
        'payment_status': 'unpaid',
        'delivery_address': None,
        'delivery_instructions': '',
        'special_instructions': '',
        'estimated_ready_time': None,
        'actual_ready_time': None,
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat(),
        'created_by': 'system',
        'notes': []
    }

    return order

def add_item_to_order(order, item_name, quantity, unit_price, category='food', recipe_id=None):
    """Add an item to an order with validation."""
    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    if unit_price < 0:
        raise ValueError("Unit price cannot be negative")

    item = {
        'item_name': item_name,
        'quantity': quantity,
        'unit_price': unit_price,
        'total_price': quantity * unit_price,
        'category': category,
        'recipe_id': recipe_id,
        'added_at': datetime.now().isoformat()
    }

    order['items'].append(item)
    recalculate_order_totals(order)
    order['updated_at'] = datetime.now().isoformat()

    return order

def recalculate_order_totals(order):
    """Recalculate all order totals."""
    subtotal = sum(item['total_price'] for item in order['items'])
    order['subtotal'] = subtotal

    # Apply tax
    tax_amount = subtotal * order['tax_rate']
    order['tax_amount'] = tax_amount

    # Calculate grand total
    grand_total = subtotal + tax_amount + order['delivery_fee'] - order['discount_amount']
    order['grand_total'] = max(0, grand_total)  # Ensure non-negative

def update_order_status(order, new_status, note=''):
    """Update order status with history tracking."""
    if new_status not in ORDER_STATUSES:
        raise ValueError(f"Invalid status: {new_status}")

    old_status = order['status']
    order['status'] = new_status

    # Add to status history
    status_entry = {
        'status': new_status,
        'timestamp': datetime.now().isoformat(),
        'note': note or f"Status changed from {old_status} to {new_status}"
    }
    order['status_history'].append(status_entry)

    # Set timestamps for key status changes
    if new_status == 'ready' and not order['estimated_ready_time']:
        order['estimated_ready_time'] = datetime.now().isoformat()

    if new_status == 'completed' and not order['actual_ready_time']:
        order['actual_ready_time'] = datetime.now().isoformat()

    order['updated_at'] = datetime.now().isoformat()

def validate_order(order):
    """Validate order data."""
    errors = []

    if not order.get('customer_id'):
        errors.append("Customer is required")

    if not order.get('items'):
        errors.append("Order must have at least one item")

    if order['grand_total'] < 0:
        errors.append("Order total cannot be negative")

    if order['order_type'] not in ORDER_TYPES:
        errors.append(f"Invalid order type: {order['order_type']}")

    return errors

def save_order(order):
    """Save a single order with validation."""
    errors = validate_order(order)
    if errors:
        raise ValueError(f"Order validation failed: {', '.join(errors)}")

    orders = load_orders()

    # Check if order already exists (update) or is new
    existing_index = None
    for i, existing_order in enumerate(orders):
        if existing_order['order_number'] == order['order_number']:
            existing_index = i
            break

    if existing_index is not None:
        orders[existing_index] = order
    else:
        orders.append(order)

    save_orders(orders)
    return order

def view_orders(status_filter=None, date_filter=None):
    """View orders with optional filtering."""
    orders = load_orders()
    customers = load_customer_data()

    if not orders:
        print("No orders in database.")
        return

    # Apply filters
    filtered_orders = orders
    if status_filter:
        filtered_orders = [o for o in filtered_orders if o.get('status') == status_filter]
    if date_filter:
        filter_date = datetime.fromisoformat(date_filter).date()
        filtered_orders = [o for o in filtered_orders if
                          datetime.fromisoformat(o['created_at']).date() == filter_date]

    if not filtered_orders:
        print(f"No orders found with current filters.")
        return

    print(f"\nOrders ({len(filtered_orders)} total):")
    print("-" * 100)
    print(f"{'Order #':<10} {'Customer':<20} {'Type':<10} {'Status':<10} {'Total':<10} {'Date':<12}")
    print("-" * 100)

    for order in filtered_orders:
        customer_name = "Unknown"
        if order.get('customer_id'):
            customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
            if customer:
                customer_name = customer.get('name', 'Unknown')

        order_num = order.get('order_number', 'N/A')
        order_type = order.get('order_type', 'N/A')
        status = order.get('status', 'N/A')
        total = f"${order.get('grand_total', 0):.2f}"
        date = datetime.fromisoformat(order['created_at']).strftime('%m/%d/%y')

        print(f"{order_num:<10} {customer_name:<20} {order_type:<10} {status:<10} {total:<10} {date:<12}")

def view_order_details(order_number=None):
    """View detailed information about a specific order."""
    orders = load_orders()
    customers = load_customer_data()

    if order_number:
        order = next((o for o in orders if o.get('order_number') == order_number), None)
        if not order:
            print(f"Order {order_number} not found.")
            return
        orders_to_show = [order]
    else:
        if not orders:
            print("No orders to view.")
            return

        view_orders()
        try:
            choice = input("Enter order number to view details: ").strip().upper()
            order = next((o for o in orders if o.get('order_number') == choice), None)
            if not order:
                print(f"Order {choice} not found.")
                return
            orders_to_show = [order]
        except KeyboardInterrupt:
            return

    for order in orders_to_show:
        print(f"\n{'='*80}")
        print(f"ORDER DETAILS - {order.get('order_number', 'N/A')}")
        print(f"{'='*80}")

        # Customer info
        customer_name = "Walk-in Customer"
        customer_phone = ""
        if order.get('customer_id'):
            customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
            if customer:
                customer_name = customer.get('name', 'Unknown')
                customer_phone = customer.get('phone', '')

        print(f"Customer: {customer_name}")
        if customer_phone:
            print(f"Phone: {customer_phone}")
        print(f"Order Type: {order.get('order_type', 'N/A').title()}")
        print(f"Status: {order.get('status', 'N/A').title()}")
        print(f"Created: {datetime.fromisoformat(order['created_at']).strftime('%m/%d/%Y %I:%M %p')}")
        print(f"Last Updated: {datetime.fromisoformat(order['updated_at']).strftime('%m/%d/%Y %I:%M %p')}")

        # Status history
        if order.get('status_history'):
            print(f"\nStatus History:")
            for status_entry in order['status_history']:
                timestamp = datetime.fromisoformat(status_entry['timestamp']).strftime('%m/%d %I:%M%p')
                print(f"  {timestamp}: {status_entry['status'].title()} - {status_entry['note']}")

        # Items
        print(f"\nItems:")
        print("-" * 60)
        for item in order.get('items', []):
            item_name = item.get('item_name', 'N/A')
            qty = item.get('quantity', 0)
            price = item.get('unit_price', 0)
            total = item.get('total_price', 0)
            print(f"  {item_name:<30} {qty:>3} x ${price:>6.2f} = ${total:>7.2f}")

        # Totals
        print("-" * 60)
        print(f"  {'Subtotal:':<45} ${order.get('subtotal', 0):>8.2f}")
        print(f"  {'Tax ('}{order.get('tax_rate', 0)*100:.1f}{'%):':<45} ${order.get('tax_amount', 0):>8.2f}")
        if order.get('delivery_fee', 0) > 0:
            print(f"  {'Delivery Fee:':<45} ${order.get('delivery_fee', 0):>8.2f}")
        if order.get('discount_amount', 0) > 0:
            print(f"  {'Discount:':<45} -${order.get('discount_amount', 0):>8.2f}")
        print(f"  {'GRAND TOTAL:':<45} ${order.get('grand_total', 0):>8.2f}")

        # Payment info
        payment_method = order.get('payment_method')
        payment_status = order.get('payment_status', 'unpaid')
        if payment_method:
            print(f"\nPayment: {payment_method.title()} - {payment_status.title()}")

        # Delivery info
        if order.get('order_type') == 'delivery':
            delivery_addr = order.get('delivery_address', 'Not specified')
            delivery_instructions = order.get('delivery_instructions', '')
            print(f"\nDelivery Address: {delivery_addr}")
            if delivery_instructions:
                print(f"Delivery Instructions: {delivery_instructions}")

        # Special instructions
        special_instructions = order.get('special_instructions', '')
        if special_instructions:
            print(f"\nSpecial Instructions: {special_instructions}")

        # Notes
        if order.get('notes'):
            print(f"\nNotes:")
            for note in order['notes']:
                timestamp = datetime.fromisoformat(note['timestamp']).strftime('%m/%d %I:%M%p')
                print(f"  {timestamp}: {note['note']}")

def search_orders():
    """Advanced search for orders."""
    orders = load_orders()
    customers = load_customer_data()

    print("\nAdvanced Order Search")
    print("1. Search by customer name")
    print("2. Search by order number")
    print("3. Search by date range")
    print("4. Search by status")
    print("5. Search by order type")
    print("6. Search by amount range")
    print("7. Back")

    choice = input("Select search type: ").strip()

    results = []

    if choice == '1':
        search_term = input("Customer name: ").strip().lower()
        for order in orders:
            if order.get('customer_id'):
                customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
                if customer and search_term in customer.get('name', '').lower():
                    results.append(order)

    elif choice == '2':
        order_num = input("Order number: ").strip().upper()
        results = [o for o in orders if o.get('order_number') == order_num]

    elif choice == '3':
        try:
            start_date = input("Start date (MM/DD/YYYY): ").strip()
            end_date = input("End date (MM/DD/YYYY): ").strip()

            start = datetime.strptime(start_date, '%m/%d/%Y').date()
            end = datetime.strptime(end_date, '%m/%d/%Y').date()

            for order in orders:
                order_date = datetime.fromisoformat(order['created_at']).date()
                if start <= order_date <= end:
                    results.append(order)
        except ValueError:
            print("Invalid date format. Use MM/DD/YYYY")
            return

    elif choice == '4':
        print("Available statuses:", ', '.join(ORDER_STATUSES))
        status = input("Status: ").strip().lower()
        results = [o for o in orders if o.get('status') == status]

    elif choice == '5':
        print("Available types:", ', '.join(ORDER_TYPES))
        order_type = input("Order type: ").strip().lower()
        results = [o for o in orders if o.get('order_type') == order_type]

    elif choice == '6':
        try:
            min_amount = float(input("Minimum amount: "))
            max_amount = float(input("Maximum amount: "))
            results = [o for o in orders if min_amount <= o.get('grand_total', 0) <= max_amount]
        except ValueError:
            print("Invalid amount")
            return

    else:
        return

    if not results:
        print("No orders found.")
        return

    print(f"\nFound {len(results)} order(s):")
    view_orders()  # This will show the filtered results
    # Actually, let's show the results directly
    print(f"\nSearch Results ({len(results)} orders):")
    print("-" * 100)
    print(f"{'Order #':<10} {'Customer':<20} {'Type':<10} {'Status':<10} {'Total':<10} {'Date':<12}")
    print("-" * 100)

    for order in results:
        customer_name = "Unknown"
        if order.get('customer_id'):
            customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
            if customer:
                customer_name = customer.get('name', 'Unknown')

        order_num = order.get('order_number', 'N/A')
        order_type = order.get('order_type', 'N/A')
        status = order.get('status', 'N/A')
        total = f"${order.get('grand_total', 0):.2f}"
        date = datetime.fromisoformat(order['created_at']).strftime('%m/%d/%y')

        print(f"{order_num:<10} {customer_name:<20} {order_type:<10} {status:<10} {total:<10} {date:<12}")

def get_order_analytics():
    """Generate comprehensive order analytics."""
    orders = load_orders()
    customers = load_customer_data()

    if not orders:
        print("No orders for analytics.")
        return

    # Basic metrics
    total_orders = len(orders)
    total_revenue = sum(o.get('grand_total', 0) for o in orders)
    total_tax = sum(o.get('tax_amount', 0) for o in orders)
    avg_order = total_revenue / total_orders if total_orders > 0 else 0

    # Status breakdown
    status_counts = {}
    for order in orders:
        status = order.get('status', 'unknown')
        status_counts[status] = status_counts.get(status, 0) + 1

    # Order type breakdown
    type_counts = {}
    for order in orders:
        order_type = order.get('order_type', 'unknown')
        type_counts[order_type] = type_counts.get(order_type, 0) + 1

    # Payment method breakdown
    payment_counts = {}
    for order in orders:
        payment = order.get('payment_method', 'unknown')
        payment_counts[payment] = payment_counts.get(payment, 0) + 1

    # Time-based analytics
    today = datetime.now().date()
    this_week = today - timedelta(days=today.weekday())
    this_month = today.replace(day=1)

    today_orders = [o for o in orders if datetime.fromisoformat(o['created_at']).date() == today]
    week_orders = [o for o in orders if datetime.fromisoformat(o['created_at']).date() >= this_week]
    month_orders = [o for o in orders if datetime.fromisoformat(o['created_at']).date() >= this_month]

    print(f"\n{'='*60}")
    print("ORDER ANALYTICS REPORT")
    print(f"{'='*60}")
    print(f"Report Generated: {datetime.now().strftime('%m/%d/%Y %I:%M %p')}")
    print(f"Total Orders: {total_orders}")
    print(f"Total Revenue: ${total_revenue:.2f}")
    print(f"Total Tax Collected: ${total_tax:.2f}")
    print(f"Average Order Value: ${avg_order:.2f}")

    print(f"\nOrder Status Breakdown:")
    for status, count in status_counts.items():
        percentage = (count / total_orders) * 100
        print(f"  {status.title():<12}: {count:>3} ({percentage:>5.1f}%)")

    print(f"\nOrder Type Breakdown:")
    for order_type, count in type_counts.items():
        percentage = (count / total_orders) * 100
        print(f"  {order_type.title():<12}: {count:>3} ({percentage:>5.1f}%)")

    print(f"\nPayment Methods:")
    for payment, count in payment_counts.items():
        if payment != 'unknown':
            percentage = (count / total_orders) * 100
            print(f"  {payment.title():<12}: {count:>3} ({percentage:>5.1f}%)")

    print(f"\nTime Period Analysis:")
    print(f"  Today:       {len(today_orders):>3} orders (${sum(o.get('grand_total', 0) for o in today_orders):>8.2f})")
    print(f"  This Week:   {len(week_orders):>3} orders (${sum(o.get('grand_total', 0) for o in week_orders):>8.2f})")
    print(f"  This Month:  {len(month_orders):>3} orders (${sum(o.get('grand_total', 0) for o in month_orders):>8.2f})")

    # Top customers
    customer_totals = {}
    for order in orders:
        if order.get('customer_id'):
            customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
            if customer:
                customer_name = customer.get('name', 'Unknown')
                customer_totals[customer_name] = customer_totals.get(customer_name, 0) + order.get('grand_total', 0)

    if customer_totals:
        print(f"\nTop 5 Customers by Revenue:")
        sorted_customers = sorted(customer_totals.items(), key=lambda x: x[1], reverse=True)[:5]
        for i, (name, total) in enumerate(sorted_customers, 1):
            print(f"  {i}. {name:<20} ${total:>8.2f}")

def export_orders():
    """Export orders to various formats."""
    orders = load_orders()
    customers = load_customer_data()

    if not orders:
        print("No orders to export.")
        return

    print("\nExport Orders")
    print("1. Export all orders to CSV")
    print("2. Export orders by date range to CSV")
    print("3. Export order summary report")
    print("4. Export customer order history")
    print("5. Back")

    choice = input("Select export type: ").strip()

    if choice == '1':
        export_all_orders_csv(orders, customers)
    elif choice == '2':
        export_date_range_csv(orders, customers)
    elif choice == '3':
        export_summary_report(orders)
    elif choice == '4':
        export_customer_history(orders, customers)
    else:
        return

def export_all_orders_csv(orders, customers):
    """Export all orders to CSV format."""
    filename = f"all_orders_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    with open(f"exports/{filename}", 'w', newline='') as csvfile:
        csvfile.write("Order Number,Customer,Type,Status,Subtotal,Tax,Delivery Fee,Discount,Total,Payment Method,Payment Status,Created Date\n")

        for order in orders:
            customer_name = "Walk-in Customer"
            if order.get('customer_id'):
                customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
                if customer:
                    customer_name = customer.get('name', 'Unknown')

            row = [
                order.get('order_number', ''),
                customer_name,
                order.get('order_type', ''),
                order.get('status', ''),
                f"{order.get('subtotal', 0):.2f}",
                f"{order.get('tax_amount', 0):.2f}",
                f"{order.get('delivery_fee', 0):.2f}",
                f"{order.get('discount_amount', 0):.2f}",
                f"{order.get('grand_total', 0):.2f}",
                order.get('payment_method', ''),
                order.get('payment_status', ''),
                datetime.fromisoformat(order['created_at']).strftime('%Y-%m-%d %H:%M:%S')
            ]
            csvfile.write(','.join(row) + '\n')

    print(f"Exported {len(orders)} orders to exports/{filename}")

def export_date_range_csv(orders, customers):
    """Export orders by date range to CSV."""
    try:
        start_date = input("Start date (MM/DD/YYYY): ").strip()
        end_date = input("End date (MM/DD/YYYY): ").strip()

        start = datetime.strptime(start_date, '%m/%d/%Y').date()
        end = datetime.strptime(end_date, '%m/%d/%Y').date()

        filtered_orders = []
        for order in orders:
            order_date = datetime.fromisoformat(order['created_at']).date()
            if start <= order_date <= end:
                filtered_orders.append(order)

        if not filtered_orders:
            print("No orders found in date range.")
            return

        export_all_orders_csv(filtered_orders, customers)

    except ValueError:
        print("Invalid date format. Use MM/DD/YYYY")

def export_summary_report(orders):
    """Export order summary report."""
    filename = f"order_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    total_orders = len(orders)
    total_revenue = sum(o.get('grand_total', 0) for o in orders)
    avg_order = total_revenue / total_orders if total_orders > 0 else 0

    report = f"""ELNORA BAKERY - ORDER SUMMARY REPORT
Generated: {datetime.now().strftime('%m/%d/%Y %I:%M %p')}

TOTAL ORDERS: {total_orders}
TOTAL REVENUE: ${total_revenue:.2f}
AVERAGE ORDER: ${avg_order:.2f}

Status Breakdown:
"""

    status_counts = {}
    for order in orders:
        status = order.get('status', 'unknown')
        status_counts[status] = status_counts.get(status, 0) + 1

    for status, count in status_counts.items():
        percentage = (count / total_orders) * 100 if total_orders > 0 else 0
        report += f"  {status.title()}: {count} ({percentage:.1f}%)\n"

    save_to_file(filename, report)
    print(f"Summary report exported to exports/{filename}")

def create_new_order():
    """Create a new order with full workflow."""
    customers = load_customer_data()
    recipes = load_recipes()

    print("\nCreate New Order")
    print("-" * 40)

    # Select customer
    print("1. Select existing customer")
    print("2. Add new customer")
    print("3. Walk-in customer (no account)")

    customer_choice = input("Select customer option: ").strip()

    customer_id = None
    if customer_choice == '1':
        if not customers:
            print("No customers in database. Adding as walk-in.")
        else:
            print("\nAvailable Customers:")
            for i, customer in enumerate(customers, 1):
                name = customer.get('name', 'Unknown')
                phone = customer.get('phone', '')
                print(f"{i}. {name} - {phone}")

            try:
                cust_idx = int(input("Select customer: ")) - 1
                if 0 <= cust_idx < len(customers):
                    customer_id = customers[cust_idx].get('id')
                else:
                    print("Invalid selection. Using walk-in.")
            except ValueError:
                print("Invalid input. Using walk-in.")

    elif customer_choice == '2':
        from .customer_manager import add_customer
        print("Adding new customer...")
        customer_id = add_customer()
        if customer_id:
            customers = load_customer_data()  # Reload to get new customer

    # Select order type
    print("\nOrder Types:")
    for i, order_type in enumerate(ORDER_TYPES, 1):
        print(f"{i}. {order_type.replace('_', ' ').title()}")

    try:
        type_choice = int(input("Select order type: ")) - 1
        order_type = ORDER_TYPES[type_choice] if 0 <= type_choice < len(ORDER_TYPES) else 'takeout'
    except (ValueError, IndexError):
        order_type = 'takeout'

    # Create order
    order = create_order(customer_id, order_type)

    # Add delivery info if delivery order
    if order_type == 'delivery':
        order['delivery_address'] = input("Delivery address: ").strip()
        order['delivery_instructions'] = input("Delivery instructions: ").strip()
        try:
            delivery_fee = float(input("Delivery fee ($): ") or "0")
            order['delivery_fee'] = delivery_fee
        except ValueError:
            order['delivery_fee'] = 0

    # Add items
    print("\nAdding Items (enter 'done' when finished):")
    while True:
        print("\n1. Add item from recipes")
        print("2. Add custom item")
        print("3. Done adding items")

        item_choice = input("Select: ").strip()

        if item_choice == '3' or item_choice.lower() == 'done':
            break

        if item_choice == '1':
            # Show available recipes
            if not recipes:
                print("No recipes available. Adding as custom item.")
                item_choice = '2'
            else:
                print("\nAvailable Recipes:")
                recipe_list = list(recipes.keys())
                for i, recipe_name in enumerate(recipe_list, 1):
                    recipe = recipes[recipe_name]
                    yield_info = f" (yields {recipe.get('yield', 1)})" if recipe.get('yield', 1) > 1 else ""
                    print(f"{i}. {recipe_name}{yield_info}")

                try:
                    recipe_choice = int(input("Select recipe: ")) - 1
                    if 0 <= recipe_choice < len(recipe_list):
                        selected_recipe = recipes[recipe_list[recipe_choice]]
                        recipe_id = recipe_list[recipe_choice]

                        # For pizza recipes, show sizes
                        if selected_recipe.get('recipe_type') == 'pizza' and selected_recipe.get('sizes'):
                            print(f"\nPizza Sizes for {recipe_id}:")
                            sizes = selected_recipe['sizes']
                            size_list = list(sizes.keys())
                            for i, size_name in enumerate(size_list, 1):
                                multiplier = sizes[size_name]
                                print(f"{i}. {size_name} (x{multiplier:.1f})")

                            try:
                                size_choice = int(input("Select size: ")) - 1
                                selected_size = size_list[size_choice] if 0 <= size_choice < len(size_list) else size_list[0]
                                size_mult = sizes[selected_size]

                                # Calculate price based on ingredients
                                base_price = 10.00  # Base pizza price, could be calculated from ingredients
                                item_price = base_price * size_mult

                                item_name = f"{recipe_id} - {selected_size}"
                                quantity = 1

                            except (ValueError, IndexError):
                                print("Invalid size selection.")
                                continue
                        else:
                            # Regular recipe
                            try:
                                quantity = float(input("Quantity: "))
                                item_price = float(input("Price per unit: $"))
                                item_name = recipe_id
                            except ValueError:
                                print("Invalid input.")
                                continue

                        add_item_to_order(order, item_name, quantity, item_price, 'food', recipe_id)
                        print(f"Added {item_name} - ${quantity * item_price:.2f}")

                    else:
                        print("Invalid recipe selection.")
                except ValueError:
                    print("Invalid input.")

        elif item_choice == '2':
            # Custom item
            item_name = input("Item name: ").strip()
            if not item_name:
                continue

            try:
                quantity = float(input("Quantity: "))
                item_price = float(input("Price per unit: $"))
                category = input("Category (food/beverage/other): ").strip().lower()
                if category not in ['food', 'beverage', 'other']:
                    category = 'food'

                add_item_to_order(order, item_name, quantity, item_price, category)
                print(f"Added {item_name} - ${quantity * item_price:.2f}")

            except ValueError:
                print("Invalid quantity or price.")

    if not order['items']:
        print("No items added. Order cancelled.")
        return

    # Add special instructions
    special_instructions = input("Special instructions: ").strip()
    if special_instructions:
        order['special_instructions'] = special_instructions

    # Apply discount if applicable
    try:
        discount = float(input("Discount amount ($): ") or "0")
        if discount > 0:
            order['discount_amount'] = discount
            recalculate_order_totals(order)
    except ValueError:
        pass

    # Save order
    try:
        saved_order = save_order(order)
        print(f"\n✓ Order {saved_order['order_number']} created successfully!")
        print(f"Total: ${saved_order['grand_total']:.2f}")

        # Ask to print receipt
        if input("Print receipt? (y/n): ").strip().lower() == 'y':
            print_order_receipt(saved_order)

    except ValueError as e:
        print(f"Error saving order: {e}")

def edit_order():
    """Edit an existing order."""
    orders = load_orders()

    if not orders:
        print("No orders to edit.")
        return

    view_orders()
    order_num = input("Enter order number to edit: ").strip().upper()

    order = next((o for o in orders if o.get('order_number') == order_num), None)
    if not order:
        print(f"Order {order_num} not found.")
        return

    if order['status'] in ['completed', 'cancelled']:
        print(f"Cannot edit {order['status']} order.")
        return

    print(f"\nEditing Order {order_num}")
    print("1. Add item")
    print("2. Remove item")
    print("3. Change quantities")
    print("4. Update delivery info")
    print("5. Add discount")
    print("6. Update special instructions")
    print("7. Change order status")
    print("8. Back")

    choice = input("Select: ").strip()

    if choice == '1':
        # Add item
        item_name = input("Item name: ").strip()
        try:
            quantity = float(input("Quantity: "))
            price = float(input("Price per unit: $"))
            add_item_to_order(order, item_name, quantity, price)
            print("Item added.")
        except ValueError:
            print("Invalid input.")

    elif choice == '2':
        # Remove item
        if not order['items']:
            print("No items to remove.")
            return

        print("Items:")
        for i, item in enumerate(order['items'], 1):
            print(f"{i}. {item['item_name']} - {item['quantity']} x ${item['unit_price']:.2f}")

        try:
            item_idx = int(input("Select item to remove: ")) - 1
            if 0 <= item_idx < len(order['items']):
                removed_item = order['items'].pop(item_idx)
                recalculate_order_totals(order)
                print(f"Removed {removed_item['item_name']}")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Invalid input.")

    elif choice == '3':
        # Change quantities
        if not order['items']:
            print("No items to modify.")
            return

        print("Items:")
        for i, item in enumerate(order['items'], 1):
            print(f"{i}. {item['item_name']} - {item['quantity']} x ${item['unit_price']:.2f}")

        try:
            item_idx = int(input("Select item: ")) - 1
            if 0 <= item_idx < len(order['items']):
                new_qty = float(input("New quantity: "))
                if new_qty > 0:
                    order['items'][item_idx]['quantity'] = new_qty
                    order['items'][item_idx]['total_price'] = new_qty * order['items'][item_idx]['unit_price']
                    recalculate_order_totals(order)
                    print("Quantity updated.")
                else:
                    print("Quantity must be positive.")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Invalid input.")

    elif choice == '4':
        # Update delivery info
        if order['order_type'] == 'delivery':
            order['delivery_address'] = input("New delivery address: ").strip() or order.get('delivery_address', '')
            order['delivery_instructions'] = input("New delivery instructions: ").strip() or order.get('delivery_instructions', '')
            try:
                new_fee = float(input("New delivery fee: $") or str(order.get('delivery_fee', 0)))
                order['delivery_fee'] = new_fee
                recalculate_order_totals(order)
            except ValueError:
                pass
        else:
            print("Not a delivery order.")

    elif choice == '5':
        # Add discount
        try:
            discount = float(input("Discount amount: $"))
            if discount >= 0:
                order['discount_amount'] = discount
                recalculate_order_totals(order)
                print("Discount applied.")
            else:
                print("Discount cannot be negative.")
        except ValueError:
            print("Invalid discount amount.")

    elif choice == '6':
        # Update special instructions
        instructions = input("Special instructions: ").strip()
        order['special_instructions'] = instructions
        print("Instructions updated.")

    elif choice == '7':
        # Change status
        print("Available statuses:", ', '.join(ORDER_STATUSES))
        new_status = input("New status: ").strip().lower()
        if new_status in ORDER_STATUSES:
            note = input("Status change note: ").strip()
            update_order_status(order, new_status, note)
            print(f"Status updated to {new_status}.")
        else:
            print("Invalid status.")

    # Save changes
    try:
        save_order(order)
        print("Order updated successfully.")
    except ValueError as e:
        print(f"Error updating order: {e}")

def process_payment():
    """Process payment for an order."""
    orders = load_orders()

    if not orders:
        print("No orders to process payment for.")
        return

    # Show unpaid orders
    unpaid_orders = [o for o in orders if o.get('payment_status') != 'paid']

    if not unpaid_orders:
        print("No unpaid orders.")
        return

    print("Unpaid Orders:")
    for i, order in enumerate(unpaid_orders, 1):
        customer_name = "Walk-in"
        if order.get('customer_id'):
            customers = load_customer_data()
            customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
            if customer:
                customer_name = customer.get('name', 'Unknown')

        print(f"{i}. {order['order_number']} - {customer_name} - ${order['grand_total']:.2f}")

    try:
        choice = int(input("Select order: ")) - 1
        if 0 <= choice < len(unpaid_orders):
            order = unpaid_orders[choice]

            print(f"\nProcessing payment for Order {order['order_number']}")
            print(f"Amount due: ${order['grand_total']:.2f}")

            print("Payment methods:")
            for i, method in enumerate(PAYMENT_METHODS, 1):
                print(f"{i}. {method.title()}")

            try:
                method_choice = int(input("Select payment method: ")) - 1
                if 0 <= method_choice < len(PAYMENT_METHODS):
                    payment_method = PAYMENT_METHODS[method_choice]
                    order['payment_method'] = payment_method
                    order['payment_status'] = 'paid'

                    # Add payment note
                    payment_note = {
                        'timestamp': datetime.now().isoformat(),
                        'note': f"Payment processed via {payment_method}"
                    }
                    order['notes'].append(payment_note)

                    save_order(order)
                    print(f"✓ Payment processed successfully!")

                    # Print receipt
                    if input("Print receipt? (y/n): ").strip().lower() == 'y':
                        print_order_receipt(order)

                else:
                    print("Invalid payment method.")
            except ValueError:
                print("Invalid input.")
        else:
            print("Invalid order selection.")
    except ValueError:
        print("Invalid input.")

def print_order_receipt(order):
    """Print a professional order receipt."""
    customers = load_customer_data()

    customer_name = "Walk-in Customer"
    customer_phone = ""
    if order.get('customer_id'):
        customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
        if customer:
            customer_name = customer.get('name', 'Unknown')
            customer_phone = customer.get('phone', '')

    receipt = f"""
{'='*50}
        ELNORA BAKERY
         ORDER RECEIPT
{'='*50}

Order #: {order.get('order_number', 'N/A')}
Date: {datetime.fromisoformat(order['created_at']).strftime('%m/%d/%Y %I:%M %p')}
Type: {order.get('order_type', 'N/A').replace('_', ' ').title()}
Status: {order.get('status', 'N/A').title()}

Customer: {customer_name}
"""

    if customer_phone:
        receipt += f"Phone: {customer_phone}\n"

    receipt += f"""
{'-'*50}
ITEMS:
{'-'*50}
"""

    for item in order['items']:
        item_name = item.get('item_name', 'N/A')
        qty = item.get('quantity', 0)
        price = item.get('unit_price', 0)
        total = item.get('total_price', 0)
        receipt += f"{item_name:<30} {qty:>3} x ${price:>6.2f} = ${total:>7.2f}\n"

    receipt += f"""
{'-'*50}
Subtotal: ${order.get('subtotal', 0):>32.2f}
Tax ({order.get('tax_rate', 0)*100:.1f}%): ${order.get('tax_amount', 0):>26.2f}
"""

    if order.get('delivery_fee', 0) > 0:
        receipt += f"Delivery Fee: ${order.get('delivery_fee', 0):>25.2f}\n"

    if order.get('discount_amount', 0) > 0:
        receipt += f"Discount: -${order.get('discount_amount', 0):>26.2f}\n"

    receipt += f"{'TOTAL:':<40} ${order.get('grand_total', 0):>7.2f}\n"

    payment_info = order.get('payment_method', 'Not paid')
    if payment_info != 'Not paid':
        payment_info += f" - {order.get('payment_status', 'unknown').title()}"

    receipt += f"""
Payment: {payment_info}
"""

    if order.get('order_type') == 'delivery':
        receipt += f"""
Delivery Address: {order.get('delivery_address', 'N/A')}
Instructions: {order.get('delivery_instructions', 'None')}
"""

    if order.get('special_instructions'):
        receipt += f"""
Special Instructions: {order.get('special_instructions')}
"""

    receipt += f"""
{'='*50}
     Thank you for your business!
   Please call us at (555) 123-BAKE
{'='*50}
"""

    # Save to file
    filename = f"receipt_{order['order_number']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    save_to_file(filename, receipt.strip())
    print(f"Receipt saved to exports/{filename}")

    # Also print to console
    print(receipt)

def manage_order_status():
    """Manage order status changes."""
    orders = load_orders()

    if not orders:
        print("No orders to manage.")
        return

    # Show orders that can be updated
    active_orders = [o for o in orders if o.get('status') not in ['completed', 'cancelled']]

    if not active_orders:
        print("No active orders to manage.")
        return

    print("Active Orders:")
    for i, order in enumerate(active_orders, 1):
        customer_name = "Walk-in"
        if order.get('customer_id'):
            customers = load_customer_data()
            customer = next((c for c in customers if c.get('id') == order['customer_id']), None)
            if customer:
                customer_name = customer.get('name', 'Unknown')

        print(f"{i}. {order['order_number']} - {customer_name} - {order['status'].title()}")

    try:
        choice = int(input("Select order: ")) - 1
        if 0 <= choice < len(active_orders):
            order = active_orders[choice]

            print(f"\nCurrent Status: {order['status'].title()}")
            print("Available statuses:", ', '.join(ORDER_STATUSES))

            new_status = input("New status: ").strip().lower()
            if new_status in ORDER_STATUSES:
                note = input("Status change note: ").strip()
                update_order_status(order, new_status, note)
                save_order(order)
                print(f"✓ Status updated to {new_status}")

                # If completed, ask about payment
                if new_status == 'completed' and order.get('payment_status') != 'paid':
                    if input("Mark as paid? (y/n): ").strip().lower() == 'y':
                        process_payment_for_order(order)

            else:
                print("Invalid status.")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")

def process_payment_for_order(order):
    """Process payment for a specific order."""
    print(f"Payment for Order {order['order_number']} - Amount: ${order['grand_total']:.2f}")

    print("Payment methods:")
    for i, method in enumerate(PAYMENT_METHODS, 1):
        print(f"{i}. {method.title()}")

    try:
        method_choice = int(input("Select payment method: ")) - 1
        if 0 <= method_choice < len(PAYMENT_METHODS):
            payment_method = PAYMENT_METHODS[method_choice]
            order['payment_method'] = payment_method
            order['payment_status'] = 'paid'

            payment_note = {
                'timestamp': datetime.now().isoformat(),
                'note': f"Payment processed via {payment_method}"
            }
            order['notes'].append(payment_note)

            print("✓ Payment processed!")
        else:
            print("Invalid payment method.")
    except ValueError:
        print("Invalid input.")

def menu():
    """Enhanced Order Manager menu."""
    while True:
        print(f"\n{'='*60}")
        print("ORDER MANAGER - Professional POS & Order Management")
        print(f"{'='*60}")
        print("Create, track, and manage customer orders with full workflow")
        print("• Order creation with recipe integration")
        print("• Status tracking and payment processing")
        print("• Customer management and analytics")
        print("• Professional receipts and reporting")
        print(f"{'-'*60}")
        print("1. Create New Order")
        print("2. View All Orders")
        print("3. View Order Details")
        print("4. Edit Order")
        print("5. Manage Order Status")
        print("6. Process Payment")
        print("7. Search Orders")
        print("8. Order Analytics")
        print("9. Export Orders")
        print("10. Print Receipt")
        print("11. Back")

        choice = input("Select: ").strip()

        if choice == '1':
            create_new_order()
        elif choice == '2':
            view_orders()
        elif choice == '3':
            view_order_details()
        elif choice == '4':
            edit_order()
        elif choice == '5':
            manage_order_status()
        elif choice == '6':
            process_payment()
        elif choice == '7':
            search_orders()
        elif choice == '8':
            get_order_analytics()
        elif choice == '9':
            export_orders()
        elif choice == '10':
            # Print receipt for specific order
            order_num = input("Enter order number: ").strip().upper()
            orders = load_orders()
            order = next((o for o in orders if o.get('order_number') == order_num), None)
            if order:
                print_order_receipt(order)
            else:
                print(f"Order {order_num} not found.")
        elif choice == '11':
            break
        else:
            print("Invalid choice. Please select 1-11.")

        input("\nPress Enter to continue...")
