"""Batch Costing Module - Calculate costs for batch production."""

from .utils import load_json, save_json
from .pizza_costing import calculate_ingredient_cost
from .file_exporter import save_to_file
from datetime import datetime
import json
import os

BATCH_HISTORY_FILE = 'data/batch_history.json'

def load_batch_history():
    """Load batch costing history."""
    return load_json(BATCH_HISTORY_FILE)

def save_batch_history(history):
    """Save batch costing history."""
    save_json(BATCH_HISTORY_FILE, history)

def load_recipe_from_database():
    """Load a recipe from the recipe database."""
    from recipe_scaler import load_recipes
    
    recipes = load_recipes()
    
    if not recipes:
        print("No recipes in database.")
        return None
    
    print("Available recipes:")
    recipe_list = list(recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        print(f"{i}. {name} (yields {recipes[name].get('yield', 'N/A')})")
    
    try:
        choice = int(input("Select recipe: ")) - 1
        recipe_name = recipe_list[choice]
        recipe = recipes[recipe_name]
        
        # Extract ingredients from recipe
        ingredients_dict = {}
        for ingredient, data in recipe.get('ingredients', {}).items():
            ingredients_dict[ingredient] = (data['amount'], data['unit'])
        
        return {
            'name': recipe_name,
            'ingredients': ingredients_dict,
            'recipe_yield': recipe.get('yield', 1)
        }
    
    except (ValueError, IndexError):
        print("Invalid selection")
        return None

def calculate_batch_cost(batch_size, ingredients_dict):
    """Calculate cost for a batch of items."""
    cost_per_item = sum(
        calculate_ingredient_cost(ing, amount, unit) or 0
        for ing, (amount, unit) in ingredients_dict.items()
    )
    
    return {
        'cost_per_item': cost_per_item,
        'batch_size': batch_size,
        'total_batch_cost': cost_per_item * batch_size,
        'cost_per_item_display': f"${cost_per_item:.4f}"
    }

def save_batch_calculation(name, batch_size, cost_per_item, markup):
    """Save batch calculation to history."""
    history = load_batch_history()
    
    unit_price = cost_per_item * (1 + markup / 100)
    total_revenue = unit_price * batch_size
    profit = total_revenue - (cost_per_item * batch_size)
    
    entry = {
        'name': name,
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'batch_size': batch_size,
        'cost_per_item': cost_per_item,
        'total_batch_cost': cost_per_item * batch_size,
        'markup_percent': markup,
        'unit_price': unit_price,
        'total_revenue': total_revenue,
        'profit': profit
    }
    
    history.append(entry)
    save_batch_history(history)
    print("\n✓ Calculation saved to history")

def view_batch_history():
    """View batch costing history."""
    history = load_batch_history()
    
    if not history:
        print("No batch history.")
        return
    
    print(f"\nBatch Costing History ({len(history)} entries):")
    print("-" * 90)
    print(f"{'Date':<20} {'Name':<20} {'Batch':<8} {'Cost/Item':<12} {'Total':<12} {'Profit':<12}")
    print("-" * 90)
    
    for entry in history[-10:]:  # Show last 10
        print(f"{entry['date']:<20} {entry['name']:<20} {entry['batch_size']:<8} "
              f"${entry['cost_per_item']:<11.2f} ${entry['total_batch_cost']:<11.2f} "
              f"${entry['profit']:<11.2f}")
    
    if len(history) > 10:
        print(f"\n... and {len(history) - 10} more entries")

def export_batch_report():
    """Export batch history to file."""
    history = load_batch_history()
    
    if not history:
        print("No history to export.")
        return
    
    report = "BATCH COSTING HISTORY REPORT\n"
    report += "=" * 90 + "\n"
    report += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    report += f"Total Calculations: {len(history)}\n"
    report += "=" * 90 + "\n\n"
    
    report += f"{'Date':<20} {'Name':<20} {'Batch':<8} {'Cost/Item':<12} {'Total Cost':<12} {'Markup':<10} {'Revenue':<12} {'Profit':<12}\n"
    report += "-" * 110 + "\n"
    
    total_profit = 0
    for entry in history:
        report += f"{entry['date']:<20} {entry['name']:<20} {entry['batch_size']:<8} "
        report += f"${entry['cost_per_item']:<11.2f} ${entry['total_batch_cost']:<11.2f} "
        report += f"{entry['markup_percent']:<9.0f}% ${entry['total_revenue']:<11.2f} ${entry['profit']:<11.2f}\n"
        total_profit += entry['profit']
    
    report += "-" * 110 + "\n"
    report += f"TOTAL PROFIT FROM ALL BATCHES: ${total_profit:.2f}\n"
    report += "=" * 90 + "\n"
    
    filename = f"batch_costing_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    save_to_file(filename, report)

def visualize_batch_comparison(batch_sizes, results):
    """Visualize batch size comparison with matplotlib."""
    try:
        import matplotlib.pyplot as plt
        
        sizes_labels = [str(s) for s in batch_sizes]
        costs = [results[s]['cost_per_item'] for s in batch_sizes]
        totals = [results[s]['total_batch_cost'] for s in batch_sizes]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        ax1.bar(sizes_labels, costs, color='#ff6b6b', label='Cost/Item')
        ax1.set_xlabel('Batch Size')
        ax1.set_ylabel('Cost per Item ($)')
        ax1.set_title('Cost Per Item by Batch Size')
        ax1.grid(axis='y', alpha=0.3)
        
        ax2.bar(sizes_labels, totals, color='#4ecdc4', label='Total Batch Cost')
        ax2.set_xlabel('Batch Size')
        ax2.set_ylabel('Total Batch Cost ($)')
        ax2.set_title('Total Batch Cost by Size')
        ax2.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    except ImportError:
        print("\n(Install matplotlib for graph visualization: pip install matplotlib)")

def menu():
    """Batch costing menu."""
    while True:
        print("\n" + "="*60)
        print("BATCH COSTING - Production cost analysis")
        print("="*60)
        print("Calculate costs for batch production using recipes from:")
        print("• Pizza recipes (from Recipes section)")
        print("• Dough formulas (from Recipes section)")
        print("• General recipes (from Recipes section)")
        print("• Profit analysis, history tracking, and reports")
        print("-"*60)
        print("1. Calculate Batch Cost")
        print("2. Compare Batch Sizes")
        print("3. View Batch History")
        print("4. Export Batch Report")
        print("5. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            recipe = load_recipe_from_database()
            if not recipe:
                continue
            
            try:
                batch_size = int(input(f"Batch size (number of {recipe['name']} to produce): "))
            except ValueError:
                print("Invalid batch size")
                continue
            
            result = calculate_batch_cost(batch_size, recipe['ingredients'])
            
            print(f"\nBatch Cost Analysis: {recipe['name']}")
            print(f"  Batch Size: {result['batch_size']} items")
            print(f"  Cost per Item: {result['cost_per_item_display']}")
            print(f"  Total Batch Cost: ${result['total_batch_cost']:.2f}")
            
            try:
                markup = float(input("Mark-up percentage (%): ") or "300")
                unit_price = result['cost_per_item'] * (1 + markup / 100)
                total_revenue = unit_price * batch_size
                profit = total_revenue - result['total_batch_cost']
                
                print(f"\n  Unit Selling Price: ${unit_price:.2f}")
                print(f"  Total Batch Revenue: ${total_revenue:.2f}")
                print(f"  Batch Profit: ${profit:.2f}")
                print(f"  Profit Margin: {(profit/total_revenue)*100:.1f}%")
                
                save_choice = input("Save to history? (y/n): ").strip().lower()
                if save_choice == 'y':
                    save_batch_calculation(recipe['name'], batch_size, result['cost_per_item'], markup)
            except ValueError:
                print("Invalid markup")
        
        elif choice == '2':
            recipe = load_recipe_from_database()
            if not recipe:
                continue
            
            try:
                sizes = input("Batch sizes to compare (comma-separated, e.g., 10,25,50): ").split(',')
                sizes = [int(s.strip()) for s in sizes]
                
                print(f"\nBatch Cost Comparison: {recipe['name']}")
                print("Batch Size | Cost/Item | Total Cost")
                print("-" * 35)
                
                results = {}
                for size in sizes:
                    result = calculate_batch_cost(size, recipe['ingredients'])
                    results[size] = result
                    print(f"{size:10} | ${result['cost_per_item']:8.4f} | ${result['total_batch_cost']:8.2f}")
                
                visualize = input("\nShow graph? (y/n): ").strip().lower()
                if visualize == 'y':
                    visualize_batch_comparison(sizes, results)
            
            except ValueError:
                print("Invalid input")
        
        elif choice == '3':
            view_batch_history()
        
        elif choice == '4':
            export_batch_report()
        
        elif choice == '5':
            break
        else:
            print("Invalid choice")
