"""Unit Converter Module - Convert between different measurement units."""

from .utils import load_json, save_json
from datetime import datetime
import json

CONVERSIONS_FILE = 'data/custom_conversions.json'
FAVORITES_FILE = 'data/favorite_conversions.json'

# Standard conversion factors
STANDARD_CONVERSIONS = {
    # Weight
    'g_to_oz': 0.035274,
    'oz_to_g': 28.3495,
    'lb_to_kg': 0.453592,
    'kg_to_lb': 2.20462,
    'lb_to_g': 453.592,
    'g_to_lb': 0.00220462,
    'kg_to_g': 1000,
    'g_to_kg': 0.001,
    # Volume
    'ml_to_oz_fl': 0.033814,
    'oz_fl_to_ml': 29.5735,
    'cup_to_ml': 236.588,
    'ml_to_cup': 0.00423344,
    'tbsp_to_ml': 14.7868,
    'ml_to_tbsp': 0.067628,
    'tsp_to_ml': 4.92892,
    'ml_to_tsp': 0.202884,
    'l_to_ml': 1000,
    'ml_to_l': 0.001,
    'cup_to_oz_fl': 8,
    'oz_fl_to_cup': 0.125,
    'tbsp_to_tsp': 3,
    'tsp_to_tbsp': 0.333333,
}

# Ingredient-specific volume-to-weight conversions (dry goods)
INGREDIENT_CONVERSIONS = {
    'flour_all_purpose': {'cup_to_g': 120, 'tbsp_to_g': 7.5},
    'flour_bread': {'cup_to_g': 130, 'tbsp_to_g': 8.1},
    'flour_cake': {'cup_to_g': 110, 'tbsp_to_g': 6.9},
    'sugar_granulated': {'cup_to_g': 200, 'tbsp_to_g': 12.5},
    'sugar_brown': {'cup_to_g': 220, 'tbsp_to_g': 14},
    'sugar_powdered': {'cup_to_g': 120, 'tbsp_to_g': 7.5},
    'butter': {'cup_to_g': 225, 'tbsp_to_g': 14},
    'honey': {'cup_to_g': 340, 'tbsp_to_g': 21},
    'water': {'cup_to_ml': 240, 'tbsp_to_ml': 15},
    'milk': {'cup_to_ml': 240, 'tbsp_to_ml': 15},
    'oil': {'cup_to_g': 200, 'tbsp_to_g': 12.5},
    'baking_powder': {'tsp_to_g': 5, 'tbsp_to_g': 14},
    'baking_soda': {'tsp_to_g': 5, 'tbsp_to_g': 14},
    'salt': {'tsp_to_g': 6, 'tbsp_to_g': 18},
    'cocoa_powder': {'tbsp_to_g': 7, 'cup_to_g': 100},
    'chocolate_chips': {'cup_to_g': 175, 'tbsp_to_g': 11},
}

def load_custom_conversions():
    """Load custom conversions."""
    return load_json(CONVERSIONS_FILE)

def save_custom_conversions(conversions):
    """Save custom conversions."""
    save_json(CONVERSIONS_FILE, conversions)

def load_favorites():
    """Load favorite conversions."""
    return load_json(FAVORITES_FILE)

def save_favorites(favorites):
    """Save favorite conversions."""
    save_json(FAVORITES_FILE, favorites)

def convert_temperature(value, from_unit, to_unit):
    """Convert temperature."""
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()
    
    if from_unit == 'c' and to_unit == 'f':
        return (value * 9/5) + 32
    elif from_unit == 'f' and to_unit == 'c':
        return (value - 32) * 5/9
    elif from_unit == to_unit:
        return value
    return None

def convert_standard(value, from_unit, to_unit):
    """Convert using standard conversions."""
    key = f"{from_unit}_{to_unit}".lower()
    if key in STANDARD_CONVERSIONS:
        return value * STANDARD_CONVERSIONS[key]
    # Try reverse conversion
    reverse_key = f"{to_unit}_{from_unit}".lower()
    if reverse_key in STANDARD_CONVERSIONS:
        return value / STANDARD_CONVERSIONS[reverse_key]
    return None

def convert_ingredient(value, from_unit, to_unit, ingredient):
    """Convert ingredient-specific volume to weight."""
    ingredient = ingredient.lower().replace(' ', '_')
    
    if ingredient not in INGREDIENT_CONVERSIONS:
        return None
    
    ing_data = INGREDIENT_CONVERSIONS[ingredient]
    key = f"{from_unit}_to_{to_unit}"
    
    if key in ing_data:
        return value * ing_data[key]
    
    # Try to find reverse
    reverse_key = f"{to_unit}_to_{from_unit}"
    if reverse_key in ing_data:
        return value / ing_data[reverse_key]
    
    return None

def baker_percentage_to_weights(flour_weight, percentages_dict):
    """Convert baker's percentages to weights. percentages_dict = {'salt': 2, 'water': 65}"""
    weights = {'flour': flour_weight}
    for ingredient, percentage in percentages_dict.items():
        weights[ingredient] = (flour_weight * percentage) / 100
    return weights

def weights_to_baker_percentage(flour_weight, weights_dict):
    """Convert weights to baker's percentages. weights_dict = {'salt': weight, 'water': weight}"""
    percentages = {}
    for ingredient, weight in weights_dict.items():
        if ingredient.lower() != 'flour':
            percentages[ingredient] = (weight / flour_weight) * 100
    return percentages

def bulk_convert(values_list, from_unit, to_unit):
    """Convert multiple values at once."""
    results = []
    for val in values_list:
        result = convert_standard(val, from_unit, to_unit)
        if result is not None:
            results.append(result)
    return results

def add_custom_conversion():
    """Add a custom conversion."""
    conversions = load_custom_conversions()
    
    name = input("Conversion name (e.g., 'cups_to_grams'): ").strip()
    if name in conversions:
        print("Conversion already exists.")
        return
    
    try:
        factor = float(input("Conversion factor: "))
        from_unit = input("From unit: ").strip()
        to_unit = input("To unit: ").strip()
        description = input("Description (optional): ").strip()
        
        conversions[name] = {
            'factor': factor,
            'from_unit': from_unit,
            'to_unit': to_unit,
            'description': description,
            'date_added': datetime.now().strftime('%Y-%m-%d')
        }
        
        save_custom_conversions(conversions)
        print(f"✓ Added custom conversion: {name}")
    except ValueError:
        print("Invalid input")

def view_custom_conversions():
    """View all custom conversions."""
    conversions = load_custom_conversions()
    
    if not conversions:
        print("No custom conversions saved.")
        return
    
    print("\nCustom Conversions:")
    print("-" * 70)
    for name, data in conversions.items():
        print(f"  {name}: 1 {data['from_unit']} = {data['factor']} {data['to_unit']}")
        if data.get('description'):
            print(f"    {data['description']}")

def add_favorite():
    """Add a conversion to favorites."""
    favorites = load_favorites()
    
    print("\nFavorite Conversions:")
    print("1. Temperature (°C ↔ °F)")
    print("2. Weight (g ↔ oz, lb ↔ kg)")
    print("3. Volume (ml ↔ cups, tsp)")
    print("4. Custom/Ingredient")
    
    choice = input("Select conversion type: ").strip()
    
    name = input("Favorite name (e.g., 'Oven Temp'): ").strip()
    
    if name in favorites:
        print("Already saved.")
        return
    
    try:
        value = float(input("Default value: "))
        from_unit = input("From unit: ").strip()
        to_unit = input("To unit: ").strip()
        
        favorites[name] = {
            'value': value,
            'from_unit': from_unit,
            'to_unit': to_unit,
            'type': choice,
            'date_added': datetime.now().strftime('%Y-%m-%d')
        }
        
        save_favorites(favorites)
        print(f"✓ Added favorite: {name}")
    except ValueError:
        print("Invalid input")

def view_favorites():
    """View and use favorite conversions."""
    favorites = load_favorites()
    
    if not favorites:
        print("No favorite conversions saved.")
        return
    
    print("\nFavorite Conversions:")
    fav_list = list(favorites.items())
    for i, (name, data) in enumerate(fav_list, 1):
        print(f"{i}. {name} ({data['value']} {data['from_unit']} → {data['to_unit']})")
    
    try:
        idx = int(input("Select favorite (or 0 to go back): ")) - 1
        if idx == -1:
            return
        
        name, data = fav_list[idx]
        
        val = float(input(f"Enter {data['from_unit']} (default {data['value']}): ") or str(data['value']))
        
        if data['type'] == '1':
            result = convert_temperature(val, data['from_unit'], data['to_unit'])
        else:
            result = convert_standard(val, data['from_unit'], data['to_unit'])
        
        if result:
            print(f"\n{val} {data['from_unit']} = {result:.4f} {data['to_unit']}")
        else:
            print("Conversion failed")
    except (ValueError, IndexError):
        print("Invalid selection")

def flexible_convert():
    """Flexible any-to-any converter."""
    try:
        value = float(input("Enter value: "))
        from_unit = input("From unit: ").strip()
        to_unit = input("To unit: ").strip()
        
        # Try standard conversion
        result = convert_standard(value, from_unit, to_unit)
        if result:
            print(f"\n{value} {from_unit} = {result:.4f} {to_unit}")
            
            # Offer to save as favorite
            save_fav = input("Save as favorite? (y/n): ").strip().lower()
            if save_fav == 'y':
                favorites = load_favorites()
                fav_name = input("Favorite name: ").strip()
                favorites[fav_name] = {
                    'value': value,
                    'from_unit': from_unit,
                    'to_unit': to_unit,
                    'type': 'custom',
                    'date_added': datetime.now().strftime('%Y-%m-%d')
                }
                save_favorites(favorites)
                print(f"✓ Saved as favorite")
            return
        
        # Try temperature
        if from_unit.lower() in ['c', 'f'] and to_unit.lower() in ['c', 'f']:
            result = convert_temperature(value, from_unit, to_unit)
            if result:
                print(f"\n{value}°{from_unit.upper()} = {result:.2f}°{to_unit.upper()}")
                return
        
        print("❌ Conversion not found in database")
        print("Would you like to add this as a custom conversion? (y/n)")
        if input().strip().lower() == 'y':
            add_custom_conversion()
    
    except ValueError:
        print("Invalid input")

def ingredient_convert():
    """Convert ingredient-specific measurements."""
    print("\nAvailable Ingredients:")
    ing_list = list(INGREDIENT_CONVERSIONS.keys())
    for i, ing in enumerate(ing_list, 1):
        print(f"{i}. {ing.replace('_', ' ').title()}")
    
    try:
        ing_idx = int(input("Select ingredient: ")) - 1
        ingredient = ing_list[ing_idx]
        
        print(f"\nConversions available for {ingredient.replace('_', ' ')}:")
        data = INGREDIENT_CONVERSIONS[ingredient]
        conversions = list(data.keys())
        for i, conv in enumerate(conversions, 1):
            print(f"{i}. {conv.replace('_to_', ' → ')}")
        
        conv_idx = int(input("Select conversion: ")) - 1
        conversion = conversions[conv_idx]
        from_u, to_u = conversion.split('_to_')
        
        value = float(input(f"Enter {from_u}: "))
        result = convert_ingredient(value, from_u, to_u, ingredient)
        
        if result:
            print(f"\n{value} {from_u} {ingredient.replace('_', ' ')} = {result:.2f} {to_u}")
        else:
            print("Conversion failed")
    except (ValueError, IndexError):
        print("Invalid selection")

def baker_percentage_menu():
    """Baker's percentage converter."""
    print("\nBaker's Percentage Converter")
    print("1. Convert baker's percentages to weights")
    print("2. Convert recipe weights to baker's percentages")
    print("3. Back")
    
    choice = input("Select: ").strip()
    
    if choice == '1':
        try:
            flour_g = float(input("Flour weight (grams): "))
            print("Enter percentages (e.g., water 65, salt 2). Type 'done' when finished:")
            
            percentages = {}
            while True:
                ingredient = input("Ingredient: ").strip()
                if ingredient.lower() == 'done':
                    break
                pct = float(input(f"Percentage for {ingredient}: "))
                percentages[ingredient] = pct
            
            results = baker_percentage_to_weights(flour_g, percentages)
            
            print(f"\nWith {flour_g}g flour:")
            for ingredient, weight in results.items():
                print(f"  {ingredient}: {weight:.2f}g")
        except ValueError:
            print("Invalid input")
    
    elif choice == '2':
        try:
            flour_g = float(input("Flour weight (grams): "))
            weights = {}
            
            print("Enter weights (type 'done' when finished):")
            while True:
                ingredient = input("Ingredient: ").strip()
                if ingredient.lower() == 'done':
                    break
                weight = float(input(f"Weight of {ingredient} (grams): "))
                weights[ingredient] = weight
            
            percentages = weights_to_baker_percentage(flour_g, weights)
            
            print(f"\nBaker's Percentages (flour = 100%):")
            for ingredient, pct in percentages.items():
                print(f"  {ingredient}: {pct:.1f}%")
        except ValueError:
            print("Invalid input")

def menu():
    """Unit converter menu."""
    while True:
        print("\n" + "="*60)
        print("UNIT CONVERTER")
        print("="*60)
        print("1. Flexible Converter (any unit)")
        print("2. Temperature (°C ↔ °F)")
        print("3. Weight (g, oz, lb, kg)")
        print("4. Volume (ml, cups, tbsp, tsp)")
        print("5. Ingredient-Specific (cups/tbsp to grams)")
        print("6. Baker's Percentage Converter")
        print("7. Bulk Convert Multiple Values")
        print("8. Favorites")
        print("9. Custom Conversions")
        print("10. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            flexible_convert()
        
        elif choice == '2':
            try:
                temp = float(input("Enter temperature: "))
                unit_from = input("From (C/F): ").strip().lower()
                unit_to = input("To (C/F): ").strip().lower()
                result = convert_temperature(temp, unit_from, unit_to)
                if result:
                    print(f"\n{temp}°{unit_from.upper()} = {result:.2f}°{unit_to.upper()}")
            except ValueError:
                print("Invalid input")
        
        elif choice == '3':
            try:
                val = float(input("Enter value: "))
                from_u = input("From (g/oz/lb/kg): ").strip().lower()
                to_u = input("To (g/oz/lb/kg): ").strip().lower()
                result = convert_standard(val, from_u, to_u)
                if result:
                    print(f"\n{val} {from_u} = {result:.4f} {to_u}")
            except ValueError:
                print("Invalid input")
        
        elif choice == '4':
            try:
                val = float(input("Enter value: "))
                from_u = input("From (ml/cup/tbsp/tsp): ").strip().lower()
                to_u = input("To (ml/cup/tbsp/tsp): ").strip().lower()
                result = convert_standard(val, from_u, to_u)
                if result:
                    print(f"\n{val} {from_u} = {result:.4f} {to_u}")
            except ValueError:
                print("Invalid input")
        
        elif choice == '5':
            ingredient_convert()
        
        elif choice == '6':
            baker_percentage_menu()
        
        elif choice == '7':
            try:
                values_input = input("Enter values (comma-separated): ").strip()
                values = [float(v.strip()) for v in values_input.split(',')]
                from_u = input("From unit: ").strip().lower()
                to_u = input("To unit: ").strip().lower()
                
                results = bulk_convert(values, from_u, to_u)
                print("\nResults:")
                for orig, result in zip(values, results):
                    print(f"  {orig} {from_u} = {result:.4f} {to_u}")
            except ValueError:
                print("Invalid input")
        
        elif choice == '8':
            print("\n1. View Favorites")
            print("2. Add to Favorites")
            fav_choice = input("Select: ").strip()
            if fav_choice == '1':
                view_favorites()
            elif fav_choice == '2':
                add_favorite()
        
        elif choice == '9':
            print("\n1. View Custom Conversions")
            print("2. Add Custom Conversion")
            cust_choice = input("Select: ").strip()
            if cust_choice == '1':
                view_custom_conversions()
            elif cust_choice == '2':
                add_custom_conversion()
        
        elif choice == '10':
            break
        
        else:
            print("Invalid choice")
