"""Ingredient Manager Module - Manage ingredients and their costs."""

import json
import os
from .utils import load_json, save_json
from .file_exporter import save_to_file
from datetime import datetime

INGREDIENTS_FILE = 'data/ingredients.json'

# Default categories for ingredients
CATEGORIES = ['Flour', 'Sugar', 'Spices', 'Dairy', 'Fats/Oils', 'Leavening', 'Fruits', 'Nuts', 'Chocolate', 'Other']

def load_ingredients():
    """Load ingredients from file."""
    return load_json(INGREDIENTS_FILE)

def save_ingredients(ingredients):
    """Save ingredients to file."""
    save_json(INGREDIENTS_FILE, ingredients)

def add_ingredient():
    """Add a new ingredient."""
    ingredients = load_ingredients()
    
    name = input("Ingredient name: ").strip()
    if name in ingredients:
        print("Ingredient already exists.")
        return
    
    print("\nCategories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"{i}. {cat}")
    try:
        cat_choice = int(input("Select category (or 0 for 'Other'): ")) - 1
        category = CATEGORIES[cat_choice] if cat_choice >= 0 else 'Other'
    except (ValueError, IndexError):
        category = 'Other'
    
    try:
        cost_per_unit = float(input("Cost per unit (e.g., per 1kg): "))
        unit = input("Unit (g, kg, ml, l, cups, etc.): ").strip()
        supplier = input("Supplier (optional): ").strip()
        
        min_qty = input("Minimum reorder quantity (optional): ").strip()
        min_qty = float(min_qty) if min_qty else 0
        
        shelf_life = input("Shelf life in days (optional): ").strip()
        shelf_life = int(shelf_life) if shelf_life else None
        
        ingredients[name] = {
            'cost_per_unit': cost_per_unit,
            'unit': unit,
            'category': category,
            'supplier': supplier,
            'min_quantity': min_qty,
            'shelf_life_days': shelf_life,
            'date_added': datetime.now().strftime('%Y-%m-%d'),
            'cost_history': [
                {
                    'cost': cost_per_unit,
                    'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
            ]
        }
        
        save_ingredients(ingredients)
        print(f"✓ Added {name}")
    except ValueError:
        print("Invalid input")

def update_ingredient():
    """Update ingredient details."""
    ingredients = load_ingredients()
    
    if not ingredients:
        print("No ingredients in database.")
        return
    
    # Search or list
    search = input("Search ingredient (or press Enter to see all): ").strip()
    results = {k: v for k, v in ingredients.items() if search.lower() in k.lower()} if search else ingredients
    
    if not results:
        print("No ingredients found.")
        return
    
    print("\nAvailable ingredients:")
    result_list = list(results.items())
    for i, (name, data) in enumerate(result_list, 1):
        print(f"{i}. {name}: ${data['cost_per_unit']}/{data['unit']} ({data.get('category', 'Other')})")
    
    try:
        idx = int(input("Select ingredient to update: ")) - 1
        name, data = result_list[idx]
        
        print(f"\nUpdating: {name}")
        print("1. Cost per unit")
        print("2. Unit type")
        print("3. Supplier")
        print("4. Minimum quantity")
        print("5. Shelf life")
        print("6. Category")
        
        update_choice = input("What to update: ").strip()
        
        if update_choice == '1':
            new_cost = float(input("New cost: "))
            data['cost_history'].append({
                'cost': new_cost,
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
            data['cost_per_unit'] = new_cost
            print(f"✓ Updated cost to ${new_cost}")
        elif update_choice == '2':
            data['unit'] = input("New unit: ").strip()
            print(f"✓ Updated unit")
        elif update_choice == '3':
            data['supplier'] = input("New supplier: ").strip()
            print(f"✓ Updated supplier")
        elif update_choice == '4':
            data['min_quantity'] = float(input("New minimum quantity: "))
            print(f"✓ Updated minimum quantity")
        elif update_choice == '5':
            shelf = input("New shelf life (days): ").strip()
            data['shelf_life_days'] = int(shelf) if shelf else None
            print(f"✓ Updated shelf life")
        elif update_choice == '6':
            print("Categories:")
            for i, cat in enumerate(CATEGORIES, 1):
                print(f"{i}. {cat}")
            cat_choice = int(input("Select category: ")) - 1
            data['category'] = CATEGORIES[cat_choice]
            print(f"✓ Updated category")
        
        save_ingredients(ingredients)
    except (ValueError, IndexError):
        print("Invalid selection")

def view_ingredients():
    """View all ingredients with filtering."""
    ingredients = load_ingredients()
    
    if not ingredients:
        print("No ingredients in database.")
        return
    
    print("\nView Options:")
    print("1. View all")
    print("2. View by category")
    print("3. View low stock items")
    print("4. View cost history for an ingredient")
    
    choice = input("Select: ").strip()
    
    if choice == '1':
        print("\n" + "=" * 80)
        print("INGREDIENT DATABASE")
        print("=" * 80)
        for category in CATEGORIES:
            cat_items = {k: v for k, v in ingredients.items() if v.get('category', 'Other') == category}
            if cat_items:
                print(f"\n{category}:")
                print("-" * 80)
                for name, data in cat_items.items():
                    status = "⚠ LOW STOCK" if data['min_quantity'] > 0 else ""
                    print(f"  {name:<25} ${data['cost_per_unit']:>8.2f}/{data['unit']:<6} "
                          f"(Min: {data.get('min_quantity', 0)}) {status}")
                    if data.get('supplier'):
                        print(f"    Supplier: {data['supplier']}")
    
    elif choice == '2':
        print("\nCategories:")
        for i, cat in enumerate(CATEGORIES, 1):
            count = sum(1 for v in ingredients.values() if v.get('category', 'Other') == cat)
            print(f"{i}. {cat} ({count})")
        
        try:
            cat_choice = int(input("Select category: ")) - 1
            category = CATEGORIES[cat_choice]
            cat_items = {k: v for k, v in ingredients.items() if v.get('category', 'Other') == category}
            
            if cat_items:
                print(f"\n{category}:")
                print("-" * 60)
                for name, data in cat_items.items():
                    print(f"  {name}: ${data['cost_per_unit']}/{data['unit']}")
            else:
                print(f"No ingredients in {category}")
        except (ValueError, IndexError):
            print("Invalid selection")
    
    elif choice == '3':
        low_stock = {k: v for k, v in ingredients.items() if v.get('min_quantity', 0) > 0}
        if low_stock:
            print("\n⚠ LOW STOCK ITEMS:")
            print("-" * 60)
            for name, data in low_stock.items():
                print(f"  {name}: Minimum {data['min_quantity']} {data['unit']} ({data.get('category', 'Other')})")
        else:
            print("No low stock alerts")
    
    elif choice == '4':
        search = input("Ingredient name: ").strip()
        matching = {k: v for k, v in ingredients.items() if search.lower() in k.lower()}
        
        if not matching:
            print("Not found")
            return
        
        if len(matching) == 1:
            name, data = list(matching.items())[0]
        else:
            print("Found multiple:")
            items = list(matching.items())
            for i, (n, _) in enumerate(items, 1):
                print(f"{i}. {n}")
            try:
                idx = int(input("Select: ")) - 1
                name, data = items[idx]
            except (ValueError, IndexError):
                print("Invalid selection")
                return
        
        print(f"\nCost History for {name}:")
        print("-" * 50)
        for entry in data.get('cost_history', []):
            print(f"  ${entry['cost']:.2f} - {entry['date']}")
        print(f"\nCurrent: ${data['cost_per_unit']:.2f}/{data['unit']}")

def delete_ingredient():
    """Delete an ingredient."""
    ingredients = load_ingredients()
    
    if not ingredients:
        print("No ingredients to delete.")
        return
    
    search = input("Search ingredient (or press Enter to see all): ").strip()
    results = {k: v for k, v in ingredients.items() if search.lower() in k.lower()} if search else ingredients
    
    if not results:
        print("Not found")
        return
    
    print("\nAvailable ingredients:")
    result_list = list(results.items())
    for i, (name, _) in enumerate(result_list, 1):
        print(f"{i}. {name}")
    
    try:
        idx = int(input("Select ingredient to delete: ")) - 1
        name = result_list[idx][0]
        
        confirm = input(f"Delete '{name}'? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            del ingredients[name]
            save_ingredients(ingredients)
            print(f"✓ Deleted {name}")
    except (ValueError, IndexError):
        print("Invalid selection")

def search_ingredients():
    """Search for ingredients."""
    ingredients = load_ingredients()
    
    if not ingredients:
        print("No ingredients in database.")
        return
    
    search_term = input("Search: ").strip().lower()
    results = {k: v for k, v in ingredients.items() if search_term in k.lower()}
    
    if not results:
        print("No results found")
        return
    
    print(f"\nFound {len(results)} result(s):")
    print("-" * 60)
    for name, data in results.items():
        print(f"  {name:<20} ${data['cost_per_unit']:>8.2f}/{data['unit']:<6} ({data.get('category', 'Other')})")

def export_ingredients():
    """Export ingredient database to file."""
    ingredients = load_ingredients()
    
    if not ingredients:
        print("No ingredients to export.")
        return
    
    report = "INGREDIENT DATABASE REPORT\n"
    report += "=" * 80 + "\n"
    report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    report += f"Total Ingredients: {len(ingredients)}\n"
    report += "=" * 80 + "\n\n"
    
    for category in CATEGORIES:
        cat_items = {k: v for k, v in ingredients.items() if v.get('category', 'Other') == category}
        if cat_items:
            report += f"{category}\n"
            report += "-" * 80 + "\n"
            for name, data in cat_items.items():
                report += f"  {name:<25} ${data['cost_per_unit']:>8.2f}/{data['unit']:<6}\n"
                if data.get('supplier'):
                    report += f"    Supplier: {data['supplier']}\n"
                if data.get('min_quantity'):
                    report += f"    Minimum: {data['min_quantity']} {data['unit']}\n"
                if data.get('shelf_life_days'):
                    report += f"    Shelf Life: {data['shelf_life_days']} days\n"
            report += "\n"
    
    filename = f"ingredient_database_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    save_to_file(filename, report)

def menu():
    """Ingredient manager menu."""
    while True:
        print("\nIngredient Manager")
        print("1. Add Ingredient")
        print("2. Update Ingredient")
        print("3. View Ingredients")
        print("4. Search Ingredient")
        print("5. Delete Ingredient")
        print("6. Export Report")
        print("7. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            add_ingredient()
        elif choice == '2':
            update_ingredient()
        elif choice == '3':
            view_ingredients()
        elif choice == '4':
            search_ingredients()
        elif choice == '5':
            delete_ingredient()
        elif choice == '6':
            export_ingredients()
        elif choice == '7':
            break
        else:
            print("Invalid choice")
