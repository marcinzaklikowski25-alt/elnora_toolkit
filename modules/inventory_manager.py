"""Inventory Management Module - Track stock, monitor inventory, manage reorders."""

import json
from datetime import datetime
from .utils import load_json, save_json

INVENTORY_FILE = 'data/inventory.json'

def load_inventory():
    """Load inventory data."""
    return load_json(INVENTORY_FILE)

def save_inventory(inventory):
    """Save inventory data."""
    save_json(INVENTORY_FILE, inventory)

def add_inventory_item():
    """Add a new inventory item."""
    inventory = load_inventory()
    
    ingredient_name = input("Ingredient name: ").strip()
    if ingredient_name in inventory:
        print("Item already in inventory.")
        return
    
    try:
        current_qty = float(input("Current quantity: "))
        unit = input("Unit (g, ml, cups, lbs, etc.): ").strip()
        reorder_point = float(input("Reorder point (quantity): "))
        reorder_qty = float(input("Reorder quantity: "))
        supplier = input("Supplier name (or skip): ").strip()
        cost_per_unit = float(input("Cost per unit: ") or "0")
        
        item = {
            'ingredient': ingredient_name,
            'current_quantity': current_qty,
            'unit': unit,
            'reorder_point': reorder_point,
            'reorder_quantity': reorder_qty,
            'supplier': supplier,
            'cost_per_unit': cost_per_unit,
            'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'total_cost': current_qty * cost_per_unit,
            'notes': input("Notes (optional): ").strip()
        }
        
        inventory[ingredient_name] = item
        save_inventory(inventory)
        print(f"✓ Added {ingredient_name} to inventory")
        
    except ValueError:
        print("Invalid input")

def update_inventory():
    """Update inventory quantity."""
    inventory = load_inventory()
    
    if not inventory:
        print("No inventory items.")
        return
    
    print("Inventory items:")
    items = list(inventory.keys())
    for i, name in enumerate(items, 1):
        item = inventory[name]
        status = "✓ OK" if item['current_quantity'] > item['reorder_point'] else "⚠️ LOW"
        print(f"{i}. {name} - {item['current_quantity']} {item['unit']} {status}")
    
    try:
        idx = int(input("Select item to update: ")) - 1
        item_name = items[idx]
        item = inventory[item_name]
        
        print(f"\n{item_name}:")
        print(f"  Current qty: {item['current_quantity']} {item['unit']}")
        print(f"  Reorder point: {item['reorder_point']}")
        print("\nUpdate:")
        print("1. Add quantity (received shipment)")
        print("2. Remove quantity (used in production)")
        print("3. Adjust reorder point")
        print("4. Update supplier info")
        print("5. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            add_qty = float(input("Quantity to add: "))
            item['current_quantity'] += add_qty
            item['total_cost'] = item['current_quantity'] * item['cost_per_unit']
            print(f"✓ Added {add_qty}. New total: {item['current_quantity']} {item['unit']}")
        
        elif choice == '2':
            remove_qty = float(input("Quantity to remove: "))
            if remove_qty > item['current_quantity']:
                print("Cannot remove more than current quantity")
                return
            item['current_quantity'] -= remove_qty
            item['total_cost'] = item['current_quantity'] * item['cost_per_unit']
            print(f"✓ Removed {remove_qty}. New total: {item['current_quantity']} {item['unit']}")
        
        elif choice == '3':
            new_point = float(input("New reorder point: "))
            item['reorder_point'] = new_point
            print(f"✓ Reorder point updated to {new_point}")
        
        elif choice == '4':
            item['supplier'] = input("New supplier name: ").strip()
            item['cost_per_unit'] = float(input("New cost per unit: ") or item['cost_per_unit'])
            item['total_cost'] = item['current_quantity'] * item['cost_per_unit']
            print("✓ Supplier info updated")
        
        elif choice == '5':
            return
        else:
            print("Invalid choice")
            return
        
        item['last_updated'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        save_inventory(inventory)
        
    except (ValueError, IndexError):
        print("Invalid selection")

def check_low_stock():
    """Check for low stock items."""
    inventory = load_inventory()
    low_stock = {}
    
    for name, item in inventory.items():
        if item['current_quantity'] <= item['reorder_point']:
            low_stock[name] = item
    
    return low_stock

def display_low_stock_alert():
    """Display low stock alert."""
    low_stock = check_low_stock()
    
    if not low_stock:
        print("All inventory levels OK ✓")
        return
    
    print("\n⚠️  LOW STOCK ALERT:")
    print("="*60)
    for name, item in low_stock.items():
        shortage = item['reorder_point'] - item['current_quantity']
        print(f"  {name}: {item['current_quantity']}/{item['reorder_point']} {item['unit']}")
        print(f"    Shortage: {shortage} | Reorder qty: {item['reorder_quantity']}")
        if item['supplier']:
            print(f"    Supplier: {item['supplier']}")
        print()

def get_inventory_value():
    """Get total inventory value."""
    inventory = load_inventory()
    total_value = sum(item.get('total_cost', 0) for item in inventory.values())
    return total_value

def generate_inventory_report():
    """Generate inventory report."""
    inventory = load_inventory()
    
    if not inventory:
        print("No inventory data.")
        return
    
    total_items = len(inventory)
    total_value = get_inventory_value()
    low_stock = check_low_stock()
    
    print("\n" + "="*60)
    print("INVENTORY REPORT")
    print("="*60)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total items tracked: {total_items}")
    print(f"Total inventory value: ${total_value:.2f}")
    print(f"Items at/below reorder point: {len(low_stock)}")
    print()
    
    print("All Items:")
    print("-"*60)
    for name, item in inventory.items():
        status = "✓" if item['current_quantity'] > item['reorder_point'] else "⚠️"
        print(f"{status} {name:25} {item['current_quantity']:8} {item['unit']:6} ${item['total_cost']:10.2f}")
    
    print()
    display_low_stock_alert()

def menu():
    """Inventory management menu."""
    while True:
        print("\n" + "="*50)
        print("INVENTORY MANAGEMENT")
        print("="*50)
        display_low_stock_alert()
        print("\n1. View inventory")
        print("2. Add item")
        print("3. Update quantity/supplier")
        print("4. Generate report")
        print("5. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            inventory = load_inventory()
            if not inventory:
                print("No inventory items.")
                continue
            
            print("\n" + "="*60)
            print("INVENTORY STATUS")
            print("="*60)
            print(f"{'Item':<25} {'Qty':<12} {'Reorder':<12} {'Status':<10}")
            print("-"*60)
            for name, item in inventory.items():
                status = "✓ OK" if item['current_quantity'] > item['reorder_point'] else "⚠️ LOW"
                print(f"{name:<25} {item['current_quantity']:<12} {item['reorder_point']:<12} {status:<10}")
            print(f"\nTotal Inventory Value: ${get_inventory_value():.2f}")
        
        elif choice == '2':
            add_inventory_item()
        
        elif choice == '3':
            update_inventory()
        
        elif choice == '4':
            generate_inventory_report()
        
        elif choice == '5':
            break
        else:
            print("Invalid choice")
