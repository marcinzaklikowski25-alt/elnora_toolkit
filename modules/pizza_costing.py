"""Pizza Costing Module - Calculate pizza costs based on ingredients."""

from .utils import load_json, save_json
from .file_exporter import save_to_file
from datetime import datetime
import os

INGREDIENTS_FILE = 'data/ingredients.json'
PIZZAS_FILE = 'data/pizzas.json'

def load_pizzas():
    """Load pizza recipes from file."""
    return load_json(PIZZAS_FILE)

def save_pizzas(pizzas):
    """Save pizza recipes to file."""
    save_json(PIZZAS_FILE, pizzas)

def calculate_ingredient_cost(ingredient_name, amount_used, unit):
    """Calculate cost of an ingredient based on amount used."""
    ingredients = load_json(INGREDIENTS_FILE)
    
    if ingredient_name not in ingredients:
        return None
    
    ing_data = ingredients[ingredient_name]
    cost_per_unit = ing_data['cost_per_unit']
    
    # Normalize units for calculation
    if ing_data['unit'].lower() == unit.lower():
        return (amount_used / 1) * cost_per_unit
    
    # Simple conversion (assumes cost is per base unit)
    return (amount_used / 1000) * cost_per_unit if ing_data['unit'] == 'kg' else amount_used * cost_per_unit

def calculate_pizza_cost(ingredients_dict):
    """Calculate total cost of a pizza from ingredients."""
    total_cost = 0
    
    for ingredient_name, (amount, unit) in ingredients_dict.items():
        cost = calculate_ingredient_cost(ingredient_name, amount, unit)
        if cost is not None:
            total_cost += cost
    
    return total_cost

def save_pizza_recipe():
    """Save a pizza recipe with ingredients and sizes."""
    pizzas = load_pizzas()
    
    name = input("Pizza name (e.g., Margherita): ").strip()
    if name in pizzas:
        print("Pizza recipe already exists.")
        return
    
    recipe = {'sizes': {}}
    
    print("\nAdd ingredients (enter 'done' when finished):")
    while True:
        ingredient = input("Ingredient name (or 'done'): ").strip()
        if ingredient.lower() == 'done':
            break
        
        try:
            amount = float(input(f"Amount per standard pizza (e.g., 200g): "))
            unit = input("Unit (g, ml, etc.): ").strip()
            recipe[ingredient] = {'amount': amount, 'unit': unit}
        except ValueError:
            print("Invalid input")
    
    # Add sizes (small, medium, large)
    print("\nAdd pizza sizes:")
    for size in ['Small (10")', 'Medium (12")', 'Large (14")', 'XL (16")']:
        try:
            multiplier = float(input(f"Size multiplier for {size} (1.0 = standard): "))
            recipe['sizes'][size] = multiplier
        except ValueError:
            print("Invalid multiplier")
    
    pizzas[name] = recipe
    save_pizzas(pizzas)
    print(f"Saved pizza recipe: {name}")

def calculate_pizza_with_size():
    """Calculate cost for a pizza in different sizes."""
    pizzas = load_pizzas()
    
    if not pizzas:
        print("No pizza recipes saved. Add one first.")
        return
    
    print("Available pizzas:")
    pizza_list = list(pizzas.keys())
    for i, name in enumerate(pizza_list, 1):
        print(f"{i}. {name}")
    
    try:
        choice = int(input("Select pizza: ")) - 1
        pizza_name = pizza_list[choice]
        pizza = pizzas[pizza_name]
        
        print("\nAvailable sizes:")
        sizes = pizza.get('sizes', {})
        for i, (size, mult) in enumerate(sizes.items(), 1):
            print(f"{i}. {size} (x{mult})")
        
        size_choice = int(input("Select size: ")) - 1
        size_name = list(sizes.keys())[size_choice]
        size_mult = sizes[size_name]
        
        # Calculate cost for this size
        total_cost = 0
        print(f"\n{pizza_name} - {size_name}:")
        print("-" * 50)
        
        for ingredient, data in pizza.items():
            if ingredient != 'sizes' and isinstance(data, dict) and 'amount' in data:
                scaled_amount = data['amount'] * size_mult
                cost = calculate_ingredient_cost(ingredient, scaled_amount, data['unit'])
                if cost is not None:
                    total_cost += cost
                    print(f"  {ingredient}: {scaled_amount:.1f}{data['unit']} = ${cost:.4f}")
                else:
                    print(f"  {ingredient}: NOT IN DATABASE")
        
        # Add labor and overhead
        try:
            labor = float(input("\nLabor cost ($): ") or "0")
            overhead = float(input("Overhead ($): ") or "0")
            total_cost += labor + overhead
        except ValueError:
            print("Invalid input")
        
        print(f"\nTotal Cost: ${total_cost:.2f}")
        
        # Calculate selling price
        try:
            markup = float(input("Mark-up percentage (%): ") or "300")
            selling_price = total_cost * (1 + markup / 100)
            profit = selling_price - total_cost
            
            print(f"\nSelling Price: ${selling_price:.2f}")
            print(f"Profit: ${profit:.2f}")
            print(f"Profit Margin: {(profit/selling_price)*100:.1f}%")
        except ValueError:
            pass
    
    except (ValueError, IndexError):
        print("Invalid selection")

def compare_pizzas():
    """Compare profitability of different pizzas."""
    pizzas = load_pizzas()
    
    if not pizzas:
        print("No pizza recipes to compare.")
        return
    
    print("Available pizzas:")
    pizza_list = list(pizzas.keys())
    for i, name in enumerate(pizza_list, 1):
        print(f"{i}. {name}")
    
    selected = []
    while True:
        try:
            choice = int(input("Select pizza to compare (0 to finish): ")) - 1
            if choice == -1:
                break
            selected.append(pizza_list[choice])
        except (ValueError, IndexError):
            print("Invalid selection")
    
    if not selected:
        print("No pizzas selected.")
        return
    
    # Get size
    sample_pizza = pizzas[selected[0]]
    sizes = sample_pizza.get('sizes', {})
    print("\nAvailable sizes:")
    for i, size in enumerate(sizes.keys(), 1):
        print(f"{i}. {size}")
    
    try:
        size_choice = int(input("Select size for comparison: ")) - 1
        size_name = list(sizes.keys())[size_choice]
        size_mult = sizes[size_name]
    except (ValueError, IndexError):
        print("Invalid selection")
        return
    
    try:
        markup = float(input("Mark-up percentage (%): ") or "300")
    except ValueError:
        markup = 300
    
    # Calculate costs
    results = []
    for pizza_name in selected:
        pizza = pizzas[pizza_name]
        total_cost = 0
        
        for ingredient, data in pizza.items():
            if ingredient != 'sizes' and isinstance(data, dict) and 'amount' in data:
                scaled_amount = data['amount'] * size_mult
                cost = calculate_ingredient_cost(ingredient, scaled_amount, data['unit'])
                if cost is not None:
                    total_cost += cost
        
        selling_price = total_cost * (1 + markup / 100)
        profit = selling_price - total_cost
        results.append({
            'name': pizza_name,
            'cost': total_cost,
            'price': selling_price,
            'profit': profit
        })
    
    # Display comparison
    print(f"\nComparison - {size_name} ({markup}% markup):")
    print("-" * 70)
    print(f"{'Pizza':<20} {'Cost':<12} {'Price':<12} {'Profit':<12}")
    print("-" * 70)
    for r in results:
        print(f"{r['name']:<20} ${r['cost']:<11.2f} ${r['price']:<11.2f} ${r['profit']:<11.2f}")
    
    # Try to create visualization
    try:
        import matplotlib.pyplot as plt
        
        names = [r['name'] for r in results]
        costs = [r['cost'] for r in results]
        profits = [r['profit'] for r in results]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        ax1.bar(names, costs, color='#ff6b6b', label='Cost')
        ax1.set_ylabel('Cost ($)')
        ax1.set_title('Pizza Costs')
        ax1.tick_params(axis='x', rotation=45)
        
        ax2.bar(names, profits, color='#51cf66', label='Profit')
        ax2.set_ylabel('Profit ($)')
        ax2.set_title('Pizza Profits')
        ax2.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.show()
    except ImportError:
        print("\n(Install matplotlib for graph visualization: pip install matplotlib)")

def export_costing_report():
    """Export pizza costing analysis to file."""
    pizzas = load_pizzas()
    
    if not pizzas:
        print("No pizzas to export.")
        return
    
    report = "PIZZA COSTING ANALYSIS REPORT\n"
    report += "=" * 60 + "\n"
    report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    
    for pizza_name, pizza in pizzas.items():
        report += f"\n{pizza_name.upper()}\n"
        report += "-" * 40 + "\n"
        
        for ingredient, data in pizza.items():
            if ingredient != 'sizes' and isinstance(data, dict) and 'amount' in data:
                report += f"  {ingredient}: {data['amount']}{data['unit']}\n"
        
        report += "\nAvailable Sizes:\n"
        sizes = pizza.get('sizes', {})
        for size, mult in sizes.items():
            report += f"  {size}: x{mult}\n"
    
    filename = f"pizza_costing_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    save_to_file(filename, report)

def format_pizza_for_print(pizza_name, pizza, size_name, size_mult):
    """Format a pizza recipe for printing."""
    output = ""
    output += "=" * 70 + "\n"
    output += f"PIZZA: {pizza_name.upper()} - {size_name}\n"
    output += "=" * 70 + "\n"
    output += f"Print Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    output += "\n" + "-" * 70 + "\n"
    output += "INGREDIENTS:\n"
    output += "-" * 70 + "\n"
    
    for ingredient, data in pizza.items():
        if ingredient != 'sizes' and isinstance(data, dict) and 'amount' in data:
            scaled_amount = data['amount'] * size_mult
            output += f"  ☐  {ingredient:<45} {scaled_amount:>8.1f} {data['unit']}\n"
    
    output += "\n" + "-" * 70 + "\n"
    output += "PREPARATION NOTES:\n"
    output += "-" * 70 + "\n"
    output += "___________________________________________________________________\n"
    output += "___________________________________________________________________\n"
    output += "___________________________________________________________________\n"
    output += "=" * 70 + "\n"
    
    return output

def print_pizza_recipe():
    """Print a pizza recipe."""
    pizzas = load_pizzas()
    
    if not pizzas:
        print("No pizza recipes saved.")
        return
    
    print("Available pizzas:")
    pizza_list = list(pizzas.keys())
    for i, name in enumerate(pizza_list, 1):
        print(f"{i}. {name}")
    
    try:
        choice = int(input("Select pizza to print: ")) - 1
        pizza_name = pizza_list[choice]
        pizza = pizzas[pizza_name]
        
        print("\nAvailable sizes:")
        sizes = pizza.get('sizes', {})
        for i, (size, mult) in enumerate(sizes.items(), 1):
            print(f"{i}. {size} (x{mult})")
        
        size_input = input("Select size (number) or 'all' for all sizes: ").strip()
        
        if size_input.lower() == 'all':
            full_output = ""
            full_output += "=" * 70 + "\n"
            full_output += f"PIZZA RECIPE: {pizza_name.upper()}\n"
            full_output += "=" * 70 + "\n"
            
            for size_name, size_mult in sizes.items():
                full_output += format_pizza_for_print(pizza_name, pizza, size_name, size_mult)
            
            print(full_output)
            
            save_choice = input("Save to file? (y/n): ").strip().lower()
            if save_choice == 'y':
                filename = f"pizza_{pizza_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                save_to_file(filename, full_output)
        else:
            size_idx = int(size_input) - 1
            size_name = list(sizes.keys())[size_idx]
            size_mult = sizes[size_name]
            
            formatted = format_pizza_for_print(pizza_name, pizza, size_name, size_mult)
            print(formatted)
            
            save_choice = input("Save to file? (y/n): ").strip().lower()
            if save_choice == 'y':
                filename = f"pizza_{pizza_name.replace(' ', '_')}_{size_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                save_to_file(filename, formatted)
    
    except (ValueError, IndexError):
        print("Invalid selection")

def print_all_pizzas():
    """Print all pizza recipes."""
    pizzas = load_pizzas()
    
    if not pizzas:
        print("No pizza recipes saved.")
        return
    
    full_output = ""
    full_output += "=" * 70 + "\n"
    full_output += f"COMPLETE PIZZA MENU\n"
    full_output += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    full_output += "=" * 70 + "\n"
    
    for pizza_name, pizza in pizzas.items():
        sizes = pizza.get('sizes', {})
        for size_name, size_mult in sizes.items():
            full_output += format_pizza_for_print(pizza_name, pizza, size_name, size_mult)
    
    print(full_output)
    
    save_choice = input("Save to file? (y/n): ").strip().lower()
    if save_choice == 'y':
        filename = f"complete_pizza_menu_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_to_file(filename, full_output)

def menu():
    """Pizza costing menu."""
    while True:
        print("\nPizza Costing")
        print("1. Save Pizza Recipe")
        print("2. Calculate Pizza Cost by Size")
        print("3. Compare Pizzas")
        print("4. Print Pizza Recipe")
        print("5. Print All Pizzas")
        print("6. Export Costing Report")
        print("7. View Ingredient Costs")
        print("8. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            save_pizza_recipe()
        elif choice == '2':
            calculate_pizza_with_size()
        elif choice == '3':
            compare_pizzas()
        elif choice == '4':
            print_pizza_recipe()
        elif choice == '5':
            print_all_pizzas()
        elif choice == '6':
            export_costing_report()
        elif choice == '7':
            ingredients = load_json(INGREDIENTS_FILE)
            if not ingredients:
                print("No ingredients in database.")
            else:
                print("\nIngredient Costs:")
                for name, data in ingredients.items():
                    print(f"  {name}: ${data['cost_per_unit']:.4f} per {data['unit']}")
        elif choice == '8':
            break
        else:
            print("Invalid choice")
