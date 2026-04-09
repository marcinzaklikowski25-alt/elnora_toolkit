"""Supplier Management Module - Track vendors, pricing, delivery performance."""

import json
from datetime import datetime
from .utils import load_json, save_json

SUPPLIERS_FILE = 'data/suppliers.json'

def load_suppliers():
    """Load suppliers database."""
    return load_json(SUPPLIERS_FILE)

def save_suppliers(suppliers):
    """Save suppliers database."""
    save_json(SUPPLIERS_FILE, suppliers)

def add_supplier():
    """Add a new supplier."""
    suppliers = load_suppliers()
    
    supplier_name = input("Supplier name: ").strip()
    if supplier_name in suppliers:
        print("Supplier already exists.")
        return
    
    supplier = {
        'name': supplier_name,
        'contact_person': input("Contact person: ").strip(),
        'email': input("Email: ").strip(),
        'phone': input("Phone: ").strip(),
        'address': input("Address: ").strip(),
        'ingredients': [],  # List of ingredients they provide
        'payment_terms': input("Payment terms (e.g., Net 30): ").strip(),
        'min_order': float(input("Minimum order value ($): ") or "0"),
        'delivery_time': input("Typical delivery time (days): ").strip(),
        'rating': 5.0,
        'on_time_delivery_rate': 100.0,
        'quality_rating': 5.0,
        'notes': input("Notes: ").strip(),
        'active': True,
        'added_date': datetime.now().strftime('%Y-%m-%d')
    }
    
    suppliers[supplier_name] = supplier
    save_suppliers(suppliers)
    print(f"✓ Added supplier: {supplier_name}")

def update_supplier():
    """Update supplier information."""
    suppliers = load_suppliers()
    
    if not suppliers:
        print("No suppliers.")
        return
    
    print("Suppliers:")
    supplier_list = list(suppliers.keys())
    for i, name in enumerate(supplier_list, 1):
        print(f"{i}. {name}")
    
    try:
        idx = int(input("Select supplier: ")) - 1
        supplier_name = supplier_list[idx]
        supplier = suppliers[supplier_name]
        
        print(f"\n{supplier_name}:")
        print(f"  Contact: {supplier.get('contact_person', '')}")
        print(f"  Email: {supplier.get('email', '')}")
        print(f"  Rating: {supplier.get('rating', 0):.1f}/5.0")
        print("\n1. Update contact info")
        print("2. Update pricing/terms")
        print("3. Rate supplier")
        print("4. View ingredients supplied")
        print("5. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            supplier['contact_person'] = input("Contact person: ").strip() or supplier['contact_person']
            supplier['email'] = input("Email: ").strip() or supplier['email']
            supplier['phone'] = input("Phone: ").strip() or supplier['phone']
            supplier['address'] = input("Address: ").strip() or supplier['address']
            print("✓ Contact info updated")
        
        elif choice == '2':
            supplier['payment_terms'] = input("Payment terms: ").strip() or supplier['payment_terms']
            supplier['min_order'] = float(input("Minimum order ($): ") or supplier['min_order'])
            supplier['delivery_time'] = input("Delivery time (days): ").strip() or supplier['delivery_time']
            print("✓ Pricing/terms updated")
        
        elif choice == '3':
            try:
                on_time = float(input("On-time delivery rate (%): ") or supplier['on_time_delivery_rate'])
                quality = float(input("Quality rating (1-5): ") or supplier['quality_rating'])
                overall = (on_time / 100 * 2.5 + quality * 2.5) / 5  # Weighted
                supplier['on_time_delivery_rate'] = on_time
                supplier['quality_rating'] = quality
                supplier['rating'] = overall
                print(f"✓ Supplier rating updated: {overall:.1f}/5.0")
            except ValueError:
                print("Invalid input")
        
        elif choice == '4':
            if supplier.get('ingredients'):
                print("\nIngredients supplied:")
                for ing in supplier['ingredients']:
                    print(f"  - {ing}")
            else:
                print("No ingredients assigned yet")
        
        save_suppliers(suppliers)
    
    except (ValueError, IndexError):
        print("Invalid selection")

def link_ingredient_to_supplier():
    """Link ingredients to suppliers for procurement."""
    suppliers = load_suppliers()
    
    if not suppliers:
        print("No suppliers.")
        return
    
    ingredient = input("Ingredient name: ").strip()
    
    print("Suppliers:")
    supplier_list = list(suppliers.keys())
    for i, name in enumerate(supplier_list, 1):
        print(f"{i}. {name}")
    
    try:
        idx = int(input("Select supplier: ")) - 1
        supplier_name = supplier_list[idx]
        supplier = suppliers[supplier_name]
        
        if ingredient not in supplier['ingredients']:
            supplier['ingredients'].append(ingredient)
            print(f"✓ Linked {ingredient} to {supplier_name}")
        else:
            print("Already linked")
        
        save_suppliers(suppliers)
    
    except (ValueError, IndexError):
        print("Invalid selection")

def view_supplier_performance():
    """View supplier performance metrics."""
    suppliers = load_suppliers()
    
    print("\n" + "="*70)
    print("SUPPLIER PERFORMANCE SUMMARY")
    print("="*70)
    print(f"{'Supplier':<20} {'Rating':<10} {'On-Time':<12} {'Quality':<10}")
    print("-"*70)
    
    for name, supplier in sorted(suppliers.items(), key=lambda x: x[1].get('rating', 0), reverse=True):
        rating = supplier.get('rating', 0)
        on_time = supplier.get('on_time_delivery_rate', 0)
        quality = supplier.get('quality_rating', 0)
        print(f"{name:<20} {rating:>6.1f}/5.0  {on_time:>6.1f}%    {quality:>6.1f}/5.0")

def generate_procurement_list():
    """Generate procurement recommendations."""
    from .inventory_manager import check_low_stock
    
    suppliers = load_suppliers()
    low_stock = check_low_stock()
    
    if not low_stock:
        print("No items need reordering.")
        return
    
    print("\n" + "="*70)
    print("PROCUREMENT RECOMMENDATIONS")
    print("="*70)
    
    for ingredient, inventory_item in low_stock.items():
        supplier_name = inventory_item.get('supplier', 'Unknown')
        reorder_qty = inventory_item.get('reorder_quantity', 0)
        cost_per_unit = inventory_item.get('cost_per_unit', 0)
        total_cost = reorder_qty * cost_per_unit
        
        print(f"\n{ingredient}:")
        print(f"  Current: {inventory_item['current_quantity']} {inventory_item['unit']}")
        print(f"  Reorder: {reorder_qty} {inventory_item['unit']}")
        print(f"  Est. Cost: ${total_cost:.2f}")
        
        if supplier_name in suppliers:
            supplier = suppliers[supplier_name]
            print(f"  Supplier: {supplier_name}")
            print(f"    Contact: {supplier.get('phone', 'N/A')}")
            print(f"    Rating: {supplier.get('rating', 0):.1f}/5.0")
        else:
            print(f"  Supplier: None assigned")

def menu():
    """Supplier management menu."""
    while True:
        print("\n" + "="*50)
        print("SUPPLIER MANAGEMENT")
        print("="*50)
        print("1. View suppliers")
        print("2. Add supplier")
        print("3. Update supplier")
        print("4. Link ingredient to supplier")
        print("5. Supplier performance")
        print("6. Procurement list")
        print("7. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            suppliers = load_suppliers()
            if not suppliers:
                print("No suppliers.")
                continue
            
            print("\n" + "="*60)
            for name, sup in suppliers.items():
                status = "Active" if sup.get('active') else "Inactive"
                print(f"\n{name} ({status})")
                print(f"  Contact: {sup.get('contact_person', 'N/A')}")
                print(f"  Email: {sup.get('email', 'N/A')}")
                print(f"  Phone: {sup.get('phone', 'N/A')}")
                print(f"  Rating: {sup.get('rating', 0):.1f}/5.0")
                if sup.get('ingredients'):
                    print(f"  Provides: {', '.join(sup['ingredients'][:3])}")
        
        elif choice == '2':
            add_supplier()
        
        elif choice == '3':
            update_supplier()
        
        elif choice == '4':
            link_ingredient_to_supplier()
        
        elif choice == '5':
            view_supplier_performance()
        
        elif choice == '6':
            generate_procurement_list()
        
        elif choice == '7':
            break
        
        else:
            print("Invalid choice")
