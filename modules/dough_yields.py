"""Dough Yields Module - Calculate dough yields and baker's percentages."""

from .utils import load_json, save_json
from .file_exporter import save_to_file
from datetime import datetime

DOUGH_RECIPES_FILE = 'data/dough_recipes.json'

def load_dough_recipes():
    """Load dough recipes from file."""
    return load_json(DOUGH_RECIPES_FILE)

def save_dough_recipes(recipes):
    """Save dough recipes to file."""
    save_json(DOUGH_RECIPES_FILE, recipes)

def calculate_dough_yield(flour_weight, hydration_percent, salt_percent=2, other_ingredients=None):
    """Calculate total dough yield from flour weight using baker's percentages."""
    if other_ingredients is None:
        other_ingredients = {}
    
    hydration = flour_weight * (hydration_percent / 100)
    salt = flour_weight * (salt_percent / 100)
    
    total_dough = flour_weight + hydration + salt
    
    # Add other ingredients (e.g., yeast, sugar, oil)
    for ingredient, percent in other_ingredients.items():
        amount = flour_weight * (percent / 100)
        total_dough += amount
    
    return {
        'flour': flour_weight,
        'water': hydration,
        'salt': salt,
        'other': other_ingredients,
        'total_dough': total_dough
    }

def calculate_pieces(total_dough, piece_weight):
    """Calculate how many pieces can be made from dough."""
    return int(total_dough / piece_weight)

def calculate_piece_weight(total_dough, num_pieces):
    """Calculate weight per piece."""
    return total_dough / num_pieces

def calculate_baker_percent(ingredient_weight, flour_weight):
    """Calculate baker's percentage."""
    return (ingredient_weight / flour_weight) * 100

def estimate_fermentation_time(dough_type='standard', room_temp=72):
    """Estimate fermentation time based on dough type and temperature."""
    fermentation_times = {
        'sourdough': {'cold': (12, 24), 'room': (8, 12), 'warm': (4, 8)},
        'pan_pizza': {'cold': (24, 48), 'room': (12, 24), 'warm': (6, 12)},
        'neapolitan': {'cold': (24, 48), 'room': (6, 12), 'warm': (3, 6)},
        'focaccia': {'cold': (8, 16), 'room': (2, 4), 'warm': (1, 2)},
        'enriched': {'cold': (6, 12), 'room': (2, 4), 'warm': (1, 2)},
    }
    
    dough_type = dough_type.lower()
    if dough_type not in fermentation_times:
        dough_type = 'standard'
        fermentation_times['standard'] = {'cold': (8, 16), 'room': (2, 4), 'warm': (1, 2)}
    
    if room_temp < 60:
        temp_category = 'cold'
    elif room_temp < 70:
        temp_category = 'room'
    else:
        temp_category = 'warm'
    
    min_time, max_time = fermentation_times[dough_type][temp_category]
    return min_time, max_time

def save_dough_recipe():
    """Save a dough recipe with baker's percentages."""
    recipes = load_dough_recipes()
    
    name = input("Dough recipe name (e.g., Sourdough, Pan Pizza): ").strip()
    if name in recipes:
        print("Recipe already exists.")
        return
    
    print("\nDough Recipe Details:")
    try:
        hydration = float(input("Hydration percentage (65-80 typical): "))
        salt = float(input("Salt percentage (default 2): ") or "2")
        
        recipe = {
            'hydration': hydration,
            'salt': salt,
            'other_ingredients': {},
            'fermentation_type': 'standard',
            'notes': ''
        }
        
        # Optional other ingredients
        print("\nAdd other ingredients (yeast, sugar, oil, etc. - enter 'done' when finished):")
        while True:
            ingredient = input("Ingredient name (or 'done'): ").strip()
            if ingredient.lower() == 'done':
                break
            
            try:
                percent = float(input(f"Percentage of flour (%): "))
                recipe['other_ingredients'][ingredient] = percent
            except ValueError:
                print("Invalid input")
        
        # Fermentation type
        print("\nFermentation types: sourdough, pan_pizza, neapolitan, focaccia, enriched")
        ferm_type = input("Fermentation type (default: standard): ").strip() or "standard"
        recipe['fermentation_type'] = ferm_type
        
        # Notes
        recipe['notes'] = input("Recipe notes (optional): ").strip()
        
        recipes[name] = recipe
        save_dough_recipes(recipes)
        print(f"Saved dough recipe: {name}")
    
    except ValueError:
        print("Invalid input")

def scale_dough_to_output():
    """Scale dough recipe to desired total output weight."""
    recipes = load_dough_recipes()
    
    if not recipes:
        print("No dough recipes saved.")
        return
    
    print("Available dough recipes:")
    recipe_list = list(recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        recipe = recipes[name]
        print(f"{i}. {name} (Hydration: {recipe['hydration']}%)")
    
    try:
        choice = int(input("Select recipe: ")) - 1
        recipe_name = recipe_list[choice]
        recipe = recipes[recipe_name]
        
        try:
            desired_output = float(input("Desired total dough weight (g): "))
        except ValueError:
            print("Invalid weight")
            return
        
        # Calculate flour weight needed
        # Formula: flour + (flour * hydration%) + (flour * salt%) + other = desired_output
        flour_multiplier = 1 + (recipe['hydration'] / 100) + (recipe['salt'] / 100)
        for percent in recipe['other_ingredients'].values():
            flour_multiplier += (percent / 100)
        
        flour_needed = desired_output / flour_multiplier
        
        result = calculate_dough_yield(flour_needed, recipe['hydration'], recipe['salt'], 
                                       recipe['other_ingredients'])
        
        print(f"\n{recipe_name} Recipe - {desired_output:.0f}g Total Dough:")
        print("-" * 50)
        print(f"  Flour: {result['flour']:.1f}g (100%)")
        print(f"  Water: {result['water']:.1f}g ({recipe['hydration']}%)")
        print(f"  Salt: {result['salt']:.1f}g ({recipe['salt']}%)")
        
        for ingredient, percent in recipe['other_ingredients'].items():
            amount = flour_needed * (percent / 100)
            print(f"  {ingredient}: {amount:.1f}g ({percent}%)")
        
        print(f"  Total: {result['total_dough']:.1f}g")
        
        # Estimate fermentation time
        min_time, max_time = estimate_fermentation_time(recipe['fermentation_type'])
        print(f"\nEstimated Fermentation Time: {min_time}-{max_time} hours at room temperature")
        print(f"Notes: {recipe['notes']}")
        
    except (ValueError, IndexError):
        print("Invalid selection")

def format_dough_for_print(recipe_name, recipe, flour_weight=500):
    """Format dough recipe for printing."""
    result = calculate_dough_yield(flour_weight, recipe['hydration'], recipe['salt'],
                                  recipe['other_ingredients'])
    
    output = ""
    output += "=" * 70 + "\n"
    output += f"DOUGH RECIPE: {recipe_name.upper()}\n"
    output += "=" * 70 + "\n"
    output += f"Print Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    output += f"Fermentation Type: {recipe['fermentation_type']}\n\n"
    
    output += "-" * 70 + "\n"
    output += "INGREDIENTS (Baker's Percentages):\n"
    output += "-" * 70 + "\n"
    output += f"  ☐  Flour                          {result['flour']:>8.1f}g (100%)\n"
    output += f"  ☐  Water                          {result['water']:>8.1f}g ({recipe['hydration']}%)\n"
    output += f"  ☐  Salt                           {result['salt']:>8.1f}g ({recipe['salt']}%)\n"
    
    for ingredient, percent in recipe['other_ingredients'].items():
        amount = flour_weight * (percent / 100)
        output += f"  ☐  {ingredient:<30} {amount:>8.1f}g ({percent}%)\n"
    
    output += "-" * 70 + "\n"
    output += f"TOTAL DOUGH WEIGHT: {result['total_dough']:.1f}g\n"
    output += "-" * 70 + "\n\n"
    
    # Fermentation info
    min_time, max_time = estimate_fermentation_time(recipe['fermentation_type'])
    output += "FERMENTATION:\n"
    output += "-" * 70 + "\n"
    output += f"  Type: {recipe['fermentation_type']}\n"
    output += f"  Estimated Time: {min_time}-{max_time} hours (at room temperature)\n"
    output += f"  Room Temp: ___°F/°C\n"
    output += f"  Actual Time: ___ hours\n\n"
    
    output += "INSTRUCTIONS:\n"
    output += "-" * 70 + "\n"
    output += "  1. Mix dry ingredients\n"
    output += "  2. Add water gradually\n"
    output += "  3. Knead until smooth\n"
    output += "  4. Let rise at room temperature\n"
    output += "  5. Pre-shape and final proof\n"
    output += "  6. Bake or use as required\n\n"
    
    output += "NOTES:\n"
    output += "-" * 70 + "\n"
    output += f"  {recipe['notes']}\n"
    output += "  ___________________________________________________________________\n"
    output += "  ___________________________________________________________________\n"
    output += "=" * 70 + "\n"
    
    return output

def print_dough_recipe():
    """Print a dough recipe."""
    recipes = load_dough_recipes()
    
    if not recipes:
        print("No dough recipes saved.")
        return
    
    print("Available dough recipes:")
    recipe_list = list(recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        recipe = recipes[name]
        print(f"{i}. {name} (Hydration: {recipe['hydration']}%)")
    
    try:
        choice = int(input("Select recipe to print: ")) - 1
        recipe_name = recipe_list[choice]
        recipe = recipes[recipe_name]
        
        try:
            flour_weight = float(input("Flour weight for recipe (default 500g): ") or "500")
        except ValueError:
            flour_weight = 500
        
        formatted = format_dough_for_print(recipe_name, recipe, flour_weight)
        print(formatted)
        
        save_choice = input("Save to file? (y/n): ").strip().lower()
        if save_choice == 'y':
            filename = f"dough_{recipe_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            save_to_file(filename, formatted)
    
    except (ValueError, IndexError):
        print("Invalid selection")

def print_all_doughs():
    """Print all dough recipes."""
    recipes = load_dough_recipes()
    
    if not recipes:
        print("No dough recipes saved.")
        return
    
    output = ""
    output += "=" * 70 + "\n"
    output += "DOUGH RECIPE COLLECTION\n"
    output += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    output += "=" * 70 + "\n\n"
    
    for recipe_name, recipe in recipes.items():
        output += format_dough_for_print(recipe_name, recipe, 500)
        output += "\n"
    
    print(output)
    
    save_choice = input("Save to file? (y/n): ").strip().lower()
    if save_choice == 'y':
        filename = f"all_dough_recipes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_to_file(filename, output)

def menu():
    """Dough yields menu."""
    while True:
        print("\nDough Yield Calculator")
        print("1. Calculate Total Dough Yield")
        print("2. Calculate Number of Pieces")
        print("3. Calculate Weight Per Piece")
        print("4. Calculate Baker's Percentage")
        print("5. Save Dough Recipe")
        print("6. Scale Recipe by Output Weight")
        print("7. Print Dough Recipe")
        print("8. Print All Dough Recipes")
        print("9. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            try:
                flour = float(input("Flour weight (g): "))
                hydration = float(input("Hydration (%): "))
                salt = float(input("Salt (%, default 2): ") or "2")
                
                result = calculate_dough_yield(flour, hydration, salt)
                print(f"\nDough Composition:")
                print(f"  Flour: {result['flour']:.2f}g")
                print(f"  Water: {result['water']:.2f}g ({hydration}%)")
                print(f"  Salt: {result['salt']:.2f}g ({salt}%)")
                print(f"  Total Dough: {result['total_dough']:.2f}g")
            except ValueError:
                print("Invalid input")
        
        elif choice == '2':
            try:
                total = float(input("Total dough weight (g): "))
                piece = float(input("Weight per piece (g): "))
                
                num_pieces = calculate_pieces(total, piece)
                print(f"\nYou can make {num_pieces} pieces of {piece}g each")
                print(f"Leftover: {total - (num_pieces * piece):.2f}g")
            except ValueError:
                print("Invalid input")
        
        elif choice == '3':
            try:
                total = float(input("Total dough weight (g): "))
                num = int(input("Number of pieces: "))
                
                weight = calculate_piece_weight(total, num)
                print(f"\nEach piece should weigh: {weight:.2f}g")
            except ValueError:
                print("Invalid input")
        
        elif choice == '4':
            try:
                ingredient = float(input("Ingredient weight (g): "))
                flour = float(input("Flour weight (g): "))
                
                percent = calculate_baker_percent(ingredient, flour)
                print(f"\nBaker's Percentage: {percent:.1f}%")
            except ValueError:
                print("Invalid input")
        
        elif choice == '5':
            save_dough_recipe()
        
        elif choice == '6':
            scale_dough_to_output()
        
        elif choice == '7':
            print_dough_recipe()
        
        elif choice == '8':
            print_all_doughs()
        
        elif choice == '9':
            break
        else:
            print("Invalid choice")
