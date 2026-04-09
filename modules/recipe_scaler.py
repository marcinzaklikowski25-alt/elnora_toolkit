"""Recipe Scaler Module - Scale recipes up or down."""

import json
from .utils import load_json, save_json
from .file_exporter import save_to_file
from .nutrition_database import get_nutrition_data, display_nutrition_data
from datetime import datetime

RECIPES_FILE = 'data/recipes.json'

def import_bestseller_recipe(recipe_key):
    """Import a recipe from bestsellers database into main recipes."""
    try:
        from .bestsellers_recipes import get_recipe_for_import
        
        result = get_recipe_for_import(recipe_key)
        if not result:
            print("Recipe not found in bestsellers.")
            return False
        
        recipe_name, recipe_data = result
        recipes = load_recipes()
        
        # Check if recipe already exists
        if recipe_name in recipes:
            overwrite = input(f"'{recipe_name}' already exists. Overwrite? (y/n): ").strip().lower()
            if overwrite not in ['y', 'yes']:
                print("Cancelled")
                return False
        
        # Attempt to enrich with nutrition data
        print("\nEnriching with nutrition database...")
        for ingredient in recipe_data['ingredients'].keys():
            nutrition_data = get_nutrition_data(ingredient)
            if nutrition_data:
                recipe_data['ingredients'][ingredient]['nutrition'] = {
                    'calories': nutrition_data.get('calories', 0),
                    'protein': nutrition_data.get('protein', 0),
                    'fat': nutrition_data.get('fat', 0),
                    'carbs': nutrition_data.get('carbs', 0),
                    'fiber': nutrition_data.get('fiber', 0)
                }
        
        recipes[recipe_name] = recipe_data
        save_recipes(recipes)
        print(f"✓ '{recipe_name}' added to your recipes!")
        print(f"  Category: {recipe_data.get('category', 'N/A')}")
        print(f"  Ingredients: {len(recipe_data['ingredients'])}")
        print(f"  Base Price: ${recipe_data.get('base_price', 0):.2f}")
        return True
        
    except Exception as e:
        print(f"Error importing recipe: {e}")
        return False

def browse_and_import_bestsellers():
    """Browse bestsellers and allow user to import recipes."""
    try:
        from .bestsellers_recipes import get_categories, list_by_category, search_recipes, BESTSELLERS_DATABASE
        
        while True:
            print("\n" + "="*60)
            print("IMPORT FROM BESTSELLERS")
            print("="*60)
            print(f"Available bestseller recipes: {len(BESTSELLERS_DATABASE)}")
            print("1. Search bestsellers")
            print("2. Browse by category")
            print("3. Back to main menu")
            
            choice = input("\nSelect: ").strip()
            
            if choice == '1':
                search_term = input("Search recipe: ").strip()
                if not search_term:
                    continue
                
                results = search_recipes(search_term)
                
                if not results:
                    print("No recipes found.")
                    continue
                
                print(f"\nFound {len(results)} recipe(s):")
                for i, (key, data) in enumerate(results, 1):
                    print(f"{i}. {key.replace('_', ' ').title()} - {data.get('description', '')} (${data.get('price', 0):.2f})")
                
                try:
                    sel = int(input("\nSelect recipe to import (or 0 to go back): ")) - 1
                    if sel == -1:
                        continue
                    if 0 <= sel < len(results):
                        key, data = results[sel]
                        
                        print(f"\n{key.replace('_', ' ').upper()}")
                        print(f"Description: {data.get('description', '')}")
                        print(f"Yield: {data.get('yield', '')}")
                        print(f"Price: ${data.get('price', 0):.2f}")
                        print(f"Ingredients: {len(data.get('ingredients', []))}")
                        
                        import_choice = input("\nAdd to my recipes? (y/n): ").strip().lower()
                        if import_choice in ['y', 'yes']:
                            if import_bestseller_recipe(key):
                                print("Recipe imported successfully!")
                except (ValueError, IndexError):
                    print("Invalid selection")
            
            elif choice == '2':
                categories = get_categories()
                print("\nCategories:")
                for i, cat in enumerate(categories, 1):
                    recipes = list_by_category(cat)
                    print(f"{i}. {cat.title()} ({len(recipes)} recipes)")
                
                try:
                    cat_sel = int(input("\nSelect category: ")) - 1
                    if 0 <= cat_sel < len(categories):
                        cat = categories[cat_sel]
                        recipes = list_by_category(cat)
                        
                        print(f"\n{cat.upper()} ({len(recipes)} recipes):")
                        for i, (key, data) in enumerate(recipes, 1):
                            print(f"{i}. {key.replace('_', ' ').title()} - ${data.get('price', 0):.2f}")
                        
                        try:
                            recipe_sel = int(input("\nSelect recipe to import (or 0 to go back): ")) - 1
                            if recipe_sel >= 0 and recipe_sel < len(recipes):
                                key, data = recipes[recipe_sel]
                                
                                print(f"\n{key.replace('_', ' ').upper()}")
                                print(f"Description: {data.get('description', '')}")
                                print(f"Price: ${data.get('price', 0):.2f}")
                                
                                import_choice = input("Add to my recipes? (y/n): ").strip().lower()
                                if import_choice in ['y', 'yes']:
                                    if import_bestseller_recipe(key):
                                        print("Recipe imported successfully!")
                        except (ValueError, IndexError):
                            pass
                except (ValueError, IndexError):
                    print("Invalid selection")
            
            elif choice == '3':
                break
            else:
                print("Invalid choice")
    
    except Exception as e:
        print(f"Error accessing bestsellers: {e}")

def load_recipes():
    """Load recipes from file."""
    return load_json(RECIPES_FILE)

def save_recipes(recipes):
    """Save recipes to file."""
    save_json(RECIPES_FILE, recipes)

def add_recipe():
    """Add a new recipe."""
    recipes = load_recipes()
    
    name = input("Recipe name: ").strip()
    if name in recipes:
        print("Recipe already exists.")
        return
    
    recipe = {'ingredients': {}, 'yield': 0, 'instructions': '', 'nutrition': {}}
    
    # Add ingredients
    print("Add ingredients (enter 'done' when finished):")
    while True:
        ingredient = input("Ingredient name (or 'done'): ").strip()
        if ingredient.lower() == 'done':
            break
        
        try:
            amount = float(input(f"Amount of {ingredient}: "))
            unit = input("Unit (g, ml, cups, etc.): ").strip()
            
            # Try to get nutritional info from database
            nutrition_data = get_nutrition_data(ingredient)
            
            if nutrition_data:
                print(f"\nFound in database: {nutrition_data['description']}")
                display_nutrition_data(ingredient, nutrition_data)
                
                use_db = input("Use these values? (y/n): ").strip().lower()
                if use_db == 'y':
                    nutrition = {
                        'calories': nutrition_data['calories'],
                        'protein': nutrition_data['protein'],
                        'fat': nutrition_data['fat'],
                        'carbs': nutrition_data['carbs'],
                        'fiber': nutrition_data['fiber']
                    }
                else:
                    # Manual entry
                    print(f"\nEnter nutritional values manually for {ingredient}:")
                    calories = float(input("  Calories (kcal): ") or "0")
                    protein = float(input("  Protein (g): ") or "0")
                    fat = float(input("  Fat (g): ") or "0")
                    carbs = float(input("  Carbohydrates (g): ") or "0")
                    fiber = float(input("  Fiber (g): ") or "0")
                    nutrition = {'calories': calories, 'protein': protein, 'fat': fat, 'carbs': carbs, 'fiber': fiber}
            else:
                print(f"\n'{ingredient}' not found in database.")
                manual = input("Enter nutritional values manually? (y/n): ").strip().lower()
                if manual == 'y':
                    calories = float(input("  Calories (kcal): ") or "0")
                    protein = float(input("  Protein (g): ") or "0")
                    fat = float(input("  Fat (g): ") or "0")
                    carbs = float(input("  Carbohydrates (g): ") or "0")
                    fiber = float(input("  Fiber (g): ") or "0")
                    nutrition = {'calories': calories, 'protein': protein, 'fat': fat, 'carbs': carbs, 'fiber': fiber}
                else:
                    nutrition = {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0}
            
            recipe['ingredients'][ingredient] = {
                'amount': amount,
                'unit': unit,
                'nutrition': nutrition
            }
        except ValueError:
            print("Invalid amount")
    
    try:
        recipe['yield'] = float(input("Recipe yield (e.g., 10 pizzas): "))
    except ValueError:
        print("Invalid yield")
    
    recipe['instructions'] = input("Instructions: ").strip()
    
    recipes[name] = recipe
    save_recipes(recipes)
    print(f"Added recipe: {name}")

def calculate_recipe_nutrition(recipe):
    """Calculate total nutritional values for a recipe."""
    totals = {
        'calories': 0,
        'protein': 0,
        'fat': 0,
        'carbs': 0,
        'fiber': 0
    }
    
    for ingredient, data in recipe['ingredients'].items():
        nutrition = data.get('nutrition', {})
        multiplier = data.get('amount', 1)
        
        totals['calories'] += nutrition.get('calories', 0) * multiplier
        totals['protein'] += nutrition.get('protein', 0) * multiplier
        totals['fat'] += nutrition.get('fat', 0) * multiplier
        totals['carbs'] += nutrition.get('carbs', 0) * multiplier
        totals['fiber'] += nutrition.get('fiber', 0) * multiplier
    
    # Calculate per-serving values
    yield_amount = recipe.get('yield', 1)
    per_serving = {}
    for key in totals:
        per_serving[key] = totals[key] / yield_amount if yield_amount > 0 else 0
    
    return totals, per_serving

def scale_recipe():
    """Scale a recipe."""
    recipes = load_recipes()
    
    if not recipes:
        print("No recipes available.")
        return
    
    print("Available recipes:")
    recipe_list = list(recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        print(f"{i}. {name} (yields {recipes[name]['yield']})")
    
    choice = input("Select recipe to scale: ").strip()
    try:
        idx = int(choice) - 1
        recipe_name = recipe_list[idx]
        recipe = recipes[recipe_name]
        
        try:
            scale_factor = float(input("Scale factor (1.0 = original, 2.0 = double): "))
        except ValueError:
            print("Invalid scale factor")
            return
        
        print(f"\nScaled Recipe: {recipe_name}")
        print(f"Original yield: {recipe['yield']} -> New yield: {recipe['yield'] * scale_factor}")
        print("\nIngredients:")
        for ingredient, data in recipe['ingredients'].items():
            new_amount = data['amount'] * scale_factor
            print(f"  {ingredient}: {new_amount:.2f} {data['unit']}")
        
        print(f"\nInstructions: {recipe['instructions']}")
        
    except (ValueError, IndexError):
        print("Invalid selection")

def edit_recipe():
    """Edit an existing recipe."""
    recipes = load_recipes()
    
    if not recipes:
        print("No recipes available.")
        return
    
    print("Available recipes:")
    recipe_list = list(recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        print(f"{i}. {name}")
    
    try:
        idx = int(input("Select recipe to edit: ")) - 1
        recipe_name = recipe_list[idx]
        recipe = recipes[recipe_name]
        
        print(f"\nEditing: {recipe_name}")
        print("1. Change yield")
        print("2. Change instructions")
        print("3. Add ingredient")
        print("4. Remove ingredient")
        print("5. Edit ingredient amount")
        print("6. Back")
        
        edit_choice = input("Select: ").strip()
        
        if edit_choice == '1':
            try:
                new_yield = float(input("New yield: "))
                recipe['yield'] = new_yield
                print(f"Updated yield to {new_yield}")
            except ValueError:
                print("Invalid yield")
        
        elif edit_choice == '2':
            recipe['instructions'] = input("New instructions: ").strip()
            print("Instructions updated")
        
        elif edit_choice == '3':
            ingredient = input("Ingredient name: ").strip()
            if ingredient in recipe['ingredients']:
                print("Ingredient already exists")
                return
            
            try:
                amount = float(input("Amount: "))
                unit = input("Unit: ").strip()
                
                nutrition_data = get_nutrition_data(ingredient)
                if nutrition_data:
                    print(f"Found in database: {nutrition_data['description']}")
                    use_db = input("Use these values? (y/n): ").strip().lower()
                    if use_db == 'y':
                        nutrition = {
                            'calories': nutrition_data['calories'],
                            'protein': nutrition_data['protein'],
                            'fat': nutrition_data['fat'],
                            'carbs': nutrition_data['carbs'],
                            'fiber': nutrition_data['fiber']
                        }
                    else:
                        nutrition = {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0}
                else:
                    nutrition = {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0}
                
                recipe['ingredients'][ingredient] = {
                    'amount': amount,
                    'unit': unit,
                    'nutrition': nutrition
                }
                print(f"Added {ingredient}")
            except ValueError:
                print("Invalid input")
        
        elif edit_choice == '4':
            if not recipe['ingredients']:
                print("No ingredients to remove")
                return
            
            print("Ingredients:")
            ing_list = list(recipe['ingredients'].keys())
            for i, ing in enumerate(ing_list, 1):
                print(f"{i}. {ing}")
            
            try:
                ing_idx = int(input("Select ingredient to remove: ")) - 1
                removed = ing_list[ing_idx]
                del recipe['ingredients'][removed]
                print(f"Removed {removed}")
            except (ValueError, IndexError):
                print("Invalid selection")
        
        elif edit_choice == '5':
            if not recipe['ingredients']:
                print("No ingredients to edit")
                return
            
            print("Ingredients:")
            ing_list = list(recipe['ingredients'].keys())
            for i, ing in enumerate(ing_list, 1):
                data = recipe['ingredients'][ing]
                print(f"{i}. {ing}: {data['amount']} {data['unit']}")
            
            try:
                ing_idx = int(input("Select ingredient: ")) - 1
                ingredient = ing_list[ing_idx]
                new_amount = float(input(f"New amount for {ingredient}: "))
                recipe['ingredients'][ingredient]['amount'] = new_amount
                print(f"Updated {ingredient}")
            except (ValueError, IndexError):
                print("Invalid input")
        
        save_recipes(recipes)
        print(f"✓ {recipe_name} saved")
    
    except (ValueError, IndexError):
        print("Invalid selection")

def delete_recipe():
    """Delete a recipe."""
    recipes = load_recipes()
    
    if not recipes:
        print("No recipes available.")
        return
    
    print("Available recipes:")
    recipe_list = list(recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        print(f"{i}. {name}")
    
    try:
        idx = int(input("Select recipe to delete: ")) - 1
        recipe_name = recipe_list[idx]
        
        confirm = input(f"Delete '{recipe_name}'? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            del recipes[recipe_name]
            save_recipes(recipes)
            print(f"✓ {recipe_name} deleted")
        else:
            print("Cancelled")
    
    except (ValueError, IndexError):
        print("Invalid selection")

def estimate_fermentation_time(dough_type='standard', room_temp=72):
    """Estimate fermentation time based on dough type and temperature."""
    fermentation_times = {
        'sourdough': {'cold': (12, 24), 'room': (8, 12), 'warm': (4, 8)},
        'pan_pizza': {'cold': (24, 48), 'room': (12, 24), 'warm': (6, 12)},
        'neapolitan': {'cold': (24, 48), 'room': (6, 12), 'warm': (3, 6)},
        'focaccia': {'cold': (8, 16), 'room': (2, 4), 'warm': (1, 2)},
        'enriched': {'cold': (6, 12), 'room': (2, 4), 'warm': (1, 2)},
        'standard': {'cold': (8, 16), 'room': (2, 4), 'warm': (1, 2)},
    }
    
    dough_type = dough_type.lower()
    if dough_type not in fermentation_times:
        dough_type = 'standard'
    
    if room_temp < 60:
        temp_category = 'cold'
    elif room_temp < 70:
        temp_category = 'room'
    else:
        temp_category = 'warm'
    
    min_time, max_time = fermentation_times[dough_type][temp_category]
    return min_time, max_time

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

def scale_dough_to_output():
    """Scale dough recipe to desired total output weight."""
    recipes = load_recipes()
    
    if not recipes:
        print("No recipes available.")
        return
    
    # Find dough recipes
    dough_recipes = {}
    for name, recipe in recipes.items():
        if recipe.get('recipe_type') == 'dough' or any('dough' in ing.lower() for ing in recipe.get('ingredients', {})):
            dough_recipes[name] = recipe
    
    if not dough_recipes:
        print("No dough recipes found. Create a recipe with 'dough' in the name or mark as dough type.")
        return
    
    print("Available dough recipes:")
    recipe_list = list(dough_recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        recipe = dough_recipes[name]
        hydration = "N/A"
        for ing, data in recipe.get('ingredients', {}).items():
            if 'flour' in ing.lower():
                # Try to estimate hydration from water/flour ratio
                water_amt = 0
                flour_amt = data['amount']
                for ing2, data2 in recipe.get('ingredients', {}).items():
                    if 'water' in ing2.lower():
                        water_amt = data2['amount']
                        break
                if flour_amt > 0:
                    hydration = f"{(water_amt/flour_amt)*100:.0f}%"
                break
        print(f"{i}. {name} (Hydration: {hydration})")
    
    try:
        choice = int(input("Select recipe: ")) - 1
        recipe_name = recipe_list[choice]
        recipe = dough_recipes[recipe_name]
        
        try:
            desired_output = float(input("Desired total dough weight (g): "))
        except ValueError:
            print("Invalid weight")
            return
        
        # Extract baker's percentages from recipe
        flour_weight = 0
        hydration_percent = 65  # default
        salt_percent = 2  # default
        other_ingredients = {}
        
        for ingredient, data in recipe.get('ingredients', {}).items():
            ing_lower = ingredient.lower()
            if 'flour' in ing_lower:
                flour_weight = data['amount']
            elif 'water' in ing_lower:
                if flour_weight > 0:
                    hydration_percent = (data['amount'] / flour_weight) * 100
            elif 'salt' in ing_lower:
                if flour_weight > 0:
                    salt_percent = (data['amount'] / flour_weight) * 100
            else:
                if flour_weight > 0:
                    other_ingredients[ingredient] = (data['amount'] / flour_weight) * 100
        
        # Calculate flour weight needed for desired output
        flour_multiplier = 1 + (hydration_percent / 100) + (salt_percent / 100)
        for percent in other_ingredients.values():
            flour_multiplier += (percent / 100)
        
        flour_needed = desired_output / flour_multiplier
        
        result = calculate_dough_yield(flour_needed, hydration_percent, salt_percent, other_ingredients)
        
        print(f"\n{recipe_name} Recipe - {desired_output:.0f}g Total Dough:")
        print("-" * 50)
        print(f"  Flour: {result['flour']:.1f}g (100%)")
        print(f"  Water: {result['water']:.1f}g ({hydration_percent:.0f}%)")
        print(f"  Salt: {result['salt']:.1f}g ({salt_percent:.0f}%)")
        
        for ingredient, percent in other_ingredients.items():
            amount = flour_needed * (percent / 100)
            print(f"  {ingredient}: {amount:.1f}g ({percent:.1f}%)")
        
        print(f"  Total: {result['total_dough']:.1f}g")
        
        # Piece calculations
        try:
            piece_weight = float(input("\nPiece weight (g) for portioning: ") or "0")
            if piece_weight > 0:
                num_pieces = calculate_pieces(result['total_dough'], piece_weight)
                print(f"  Pieces: {num_pieces} pieces at {piece_weight:.0f}g each")
                print(f"  Leftover: {result['total_dough'] - (num_pieces * piece_weight):.1f}g")
        except ValueError:
            pass
        
        # Fermentation estimate
        ferm_type = recipe.get('fermentation_type', 'standard')
        min_time, max_time = estimate_fermentation_time(ferm_type)
        print(f"\nEstimated Fermentation Time: {min_time}-{max_time} hours at room temperature")
        
    except (ValueError, IndexError):
        print("Invalid selection")

def add_pizza_recipe():
    """Add a pizza recipe with size scaling."""
    recipes = load_recipes()
    
    name = input("Pizza name (e.g., Margherita): ").strip()
    if name in recipes:
        print("Recipe already exists.")
        return
    
    recipe = {
        'ingredients': {}, 
        'yield': 1, 
        'instructions': '', 
        'nutrition': {},
        'recipe_type': 'pizza',
        'sizes': {}
    }
    
    # Add ingredients
    print("Add ingredients (enter 'done' when finished):")
    while True:
        ingredient = input("Ingredient name (or 'done'): ").strip()
        if ingredient.lower() == 'done':
            break
        
        try:
            amount = float(input(f"Amount per standard pizza: "))
            unit = input("Unit (g, ml, cups, etc.): ").strip()
            
            # Try to get nutritional info from database
            nutrition_data = get_nutrition_data(ingredient)
            
            if nutrition_data:
                print(f"\nFound in database: {nutrition_data['description']}")
                display_nutrition_data(ingredient, nutrition_data)
                
                use_db = input("Use these values? (y/n): ").strip().lower()
                if use_db == 'y':
                    nutrition = {
                        'calories': nutrition_data['calories'],
                        'protein': nutrition_data['protein'],
                        'fat': nutrition_data['fat'],
                        'carbs': nutrition_data['carbs'],
                        'fiber': nutrition_data['fiber']
                    }
                else:
                    nutrition = {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0}
            else:
                print(f"\n'{ingredient}' not found in database.")
                nutrition = {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0}
            
            recipe['ingredients'][ingredient] = {
                'amount': amount,
                'unit': unit,
                'nutrition': nutrition
            }
        except ValueError:
            print("Invalid amount")
    
    # Add pizza sizes
    print("\nAdd pizza sizes:")
    default_sizes = [
        ("Small (10\")", 0.7),
        ("Medium (12\")", 1.0),
        ("Large (14\")", 1.3),
        ("XL (16\")", 1.6)
    ]
    
    for size_name, default_mult in default_sizes:
        try:
            multiplier = float(input(f"Size multiplier for {size_name} (default {default_mult}): ") or str(default_mult))
            recipe['sizes'][size_name] = multiplier
        except ValueError:
            recipe['sizes'][size_name] = default_mult
    
    recipe['yield'] = 1
    recipe['instructions'] = input("Pizza instructions: ").strip()
    
    recipes[name] = recipe
    save_recipes(recipes)
    print(f"✓ Added pizza recipe: {name}")

def scale_pizza_recipe():
    """Scale a pizza recipe by size."""
    recipes = load_recipes()
    
    # Find pizza recipes
    pizza_recipes = {k: v for k, v in recipes.items() if v.get('recipe_type') == 'pizza'}
    
    if not pizza_recipes:
        print("No pizza recipes found.")
        return
    
    print("Available pizza recipes:")
    pizza_list = list(pizza_recipes.keys())
    for i, name in enumerate(pizza_list, 1):
        sizes = pizza_recipes[name].get('sizes', {})
        size_info = ", ".join([f"{s}({m:.1f}x)" for s, m in sizes.items()])
        print(f"{i}. {name} - Sizes: {size_info}")
    
    try:
        choice = int(input("Select pizza: ")) - 1
        pizza_name = pizza_list[choice]
        recipe = pizza_recipes[pizza_name]
        
        sizes = recipe.get('sizes', {})
        print(f"\nAvailable sizes for {pizza_name}:")
        size_list = list(sizes.items())
        for i, (size_name, mult) in enumerate(size_list, 1):
            print(f"{i}. {size_name} (x{mult:.1f})")
        
        size_choice = int(input("Select size: ")) - 1
        size_name, size_mult = size_list[size_choice]
        
        print(f"\n{pizza_name} - {size_name}:")
        print("-" * 50)
        for ingredient, data in recipe['ingredients'].items():
            scaled_amount = data['amount'] * size_mult
            print(f"  {ingredient}: {scaled_amount:.2f} {data['unit']}")
        
        print(f"\nInstructions: {recipe['instructions']}")
        
        # Calculate cost if ingredients are in database
        try:
            from pizza_costing import calculate_ingredient_cost
            total_cost = 0
            print(f"\nCost Breakdown ({size_name}):")
            for ingredient, data in recipe['ingredients'].items():
                scaled_amount = data['amount'] * size_mult
                cost = calculate_ingredient_cost(ingredient, scaled_amount, data['unit'])
                if cost is not None:
                    total_cost += cost
                    print(f"  {ingredient}: ${cost:.4f}")
                else:
                    print(f"  {ingredient}: NOT IN DATABASE")
            
            if total_cost > 0:
                print(f"  Total Cost: ${total_cost:.2f}")
                
                try:
                    markup = float(input("Mark-up percentage (%): ") or "300")
                    selling_price = total_cost * (1 + markup / 100)
                    profit = selling_price - total_cost
                    
                    print(f"  Selling Price: ${selling_price:.2f}")
                    print(f"  Profit: ${profit:.2f}")
                except ValueError:
                    pass
        except ImportError:
            pass
        
    except (ValueError, IndexError):
        print("Invalid selection")

def view_recipe_nutrition():
    """View detailed nutrition for a specific recipe."""
    recipes = load_recipes()
    
    if not recipes:
        print("No recipes available.")
        return
    
    print("Available recipes:")
    recipe_list = list(recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        print(f"{i}. {name}")
    
    try:
        choice = int(input("Select recipe to view nutrition: ")) - 1
        recipe_name = recipe_list[choice]
        recipe = recipes[recipe_name]
        
        totals, per_serving = calculate_recipe_nutrition(recipe)
        
        print(f"\n{'='*50}")
        print(f"Nutrition for {recipe_name}")
        print(f"{'='*50}\n")
        
        print("Per Serving:")
        print(f"  Calories:        {per_serving['calories']:>8.1f} kcal")
        print(f"  Protein:         {per_serving['protein']:>8.1f} g")
        print(f"  Fat:             {per_serving['fat']:>8.1f} g")
        print(f"  Carbohydrates:   {per_serving['carbs']:>8.1f} g")
        print(f"  Fiber:           {per_serving['fiber']:>8.1f} g")
        
        print(f"\nTotal Recipe ({recipe['yield']} servings):")
        print(f"  Calories:        {totals['calories']:>8.1f} kcal")
        print(f"  Protein:         {totals['protein']:>8.1f} g")
        print(f"  Fat:             {totals['fat']:>8.1f} g")
        print(f"  Carbohydrates:   {totals['carbs']:>8.1f} g")
        print(f"  Fiber:           {totals['fiber']:>8.1f} g")
        
    except (ValueError, IndexError):
        print("Invalid selection")

def search_nutrition_database():
    """Search the nutrition database for ingredients."""
    from nutrition_database import search_ingredients, list_all_ingredients, edit_nutrition_data, NUTRITION_DATABASE
    
    print("\nNutrition Database Search")
    print("1. Search by name")
    print("2. View all ingredients")
    print("3. Back")
    
    choice = input("Select: ").strip()
    
    if choice == '1':
        search_term = input("Search ingredient: ").strip()
        results = search_ingredients(search_term)
        
        if not results:
            print("No ingredients found.")
            return
        
        print(f"\nFound {len(results)} ingredient(s):")
        for i, (key, data) in enumerate(results, 1):
            print(f"{i}. {key.replace('_', ' ').title()}: {data.get('description', '')}")
        
        try:
            sel = int(input("Select ingredient (or 0 to go back): ")) - 1
            if sel == -1:
                return
            key, data = results[sel]
            
            while True:
                display_nutrition_data(key, data)
                action = input("\nOptions: [e]dit, [d]one: ").strip().lower()
                
                if action == 'e':
                    edited = edit_nutrition_data(key, data)
                    if edited:
                        NUTRITION_DATABASE[key] = edited
                elif action == 'd' or action == '':
                    break
        except (ValueError, IndexError):
            print("Invalid selection")
    
    elif choice == '2':
        all_ingredients = list_all_ingredients()
        print(f"\nAll {len(all_ingredients)} ingredients in database:\n")
        for i, (key, data) in enumerate(all_ingredients, 1):
            print(f"{i:3}. {key.replace('_', ' ').title():<30} - {data.get('description', '')}")
        
        try:
            sel = int(input("\nSelect ingredient (or 0 to go back): ")) - 1
            if sel == -1:
                return
            key, data = all_ingredients[sel]
            
            while True:
                display_nutrition_data(key, data)
                action = input("\nOptions: [e]dit, [d]one: ").strip().lower()
                
                if action == 'e':
                    edited = edit_nutrition_data(key, data)
                    if edited:
                        NUTRITION_DATABASE[key] = edited
                elif action == 'd' or action == '':
                    break
        except (ValueError, IndexError):
            print("Invalid selection")

def format_recipe_for_print(recipe_name, recipe, scale_factor=1.0):
    """Format a recipe for printing."""
    output = ""
    output += "=" * 70 + "\n"
    output += f"RECIPE: {recipe_name.upper()}\n"
    output += "=" * 70 + "\n"
    output += f"Yield: {recipe['yield'] * scale_factor} servings\n"
    output += f"Print Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    output += "\n" + "-" * 70 + "\n"
    output += "INGREDIENTS:\n"
    output += "-" * 70 + "\n"
    
    for ingredient, data in recipe['ingredients'].items():
        scaled_amount = data['amount'] * scale_factor
        output += f"  ☐  {ingredient:<40} {scaled_amount:>8.2f} {data['unit']}\n"
    
    # Nutritional Information
    totals, per_serving = calculate_recipe_nutrition(recipe)
    
    output += "\n" + "-" * 70 + "\n"
    output += "NUTRITIONAL INFORMATION (per serving):\n"
    output += "-" * 70 + "\n"
    output += f"  Calories:        {per_serving['calories']:>8.1f} kcal\n"
    output += f"  Protein:         {per_serving['protein']:>8.1f} g\n"
    output += f"  Fat:             {per_serving['fat']:>8.1f} g\n"
    output += f"  Carbohydrates:   {per_serving['carbs']:>8.1f} g\n"
    output += f"  Fiber:           {per_serving['fiber']:>8.1f} g\n"
    output += "\n" + "  TOTAL RECIPE:\n"
    output += f"  Calories:        {totals['calories']:>8.1f} kcal\n"
    output += f"  Protein:         {totals['protein']:>8.1f} g\n"
    output += f"  Fat:             {totals['fat']:>8.1f} g\n"
    output += f"  Carbohydrates:   {totals['carbs']:>8.1f} g\n"
    output += f"  Fiber:           {totals['fiber']:>8.1f} g\n"
    
    output += "\n" + "-" * 70 + "\n"
    output += "INSTRUCTIONS:\n"
    output += "-" * 70 + "\n"
    output += f"{recipe['instructions']}\n"
    output += "\n" + "=" * 70 + "\n"
    output += "NOTES:\n"
    output += "-" * 70 + "\n"
    output += "___________________________________________________________________\n"
    output += "___________________________________________________________________\n"
    output += "___________________________________________________________________\n"
    output += "=" * 70 + "\n"
    
    return output

def print_recipe():
    """Print a recipe."""
    recipes = load_recipes()
    
    if not recipes:
        print("No recipes available.")
        return
    
    print("Available recipes:")
    recipe_list = list(recipes.keys())
    for i, name in enumerate(recipe_list, 1):
        print(f"{i}. {name} (yields {recipes[name]['yield']})")
    
    choice = input("Select recipe to print: ").strip()
    try:
        idx = int(choice) - 1
        recipe_name = recipe_list[idx]
        recipe = recipes[recipe_name]
        
        try:
            scale_factor = float(input("Scale factor (1.0 = original, 2.0 = double) [default 1.0]: ") or "1.0")
        except ValueError:
            scale_factor = 1.0
        
        formatted = format_recipe_for_print(recipe_name, recipe, scale_factor)
        print("\n" + formatted)
        
        # Option to save to file
        save_choice = input("Save to file? (y/n): ").strip().lower()
        if save_choice == 'y':
            filename = f"recipe_{recipe_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            save_to_file(filename, formatted)
    
    except (ValueError, IndexError):
        print("Invalid selection")

def print_all_recipes():
    """Print all recipes to a single file."""
    recipes = load_recipes()
    
    if not recipes:
        print("No recipes to print.")
        return
    
    # Warning confirmation
    print("\n" + "!" * 60)
    print(f"WARNING: You are about to print ALL {len(recipes)} recipes!")
    print("This may be a large document.")
    print("!" * 60)
    
    confirm = input("Are you sure you want to print all recipes? (yes/no): ").strip().lower()
    if confirm not in ['yes', 'y']:
        print("Cancelled.")
        return
    
    output = ""
    output += "=" * 60 + "\n"
    output += "RECIPE COLLECTION\n"
    output += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    output += f"Total Recipes: {len(recipes)}\n"
    output += "=" * 60 + "\n"
    
    for recipe_name, recipe in recipes.items():
        output += "\n" + format_recipe_for_print(recipe_name, recipe, 1.0)
    
    print(output)
    
    save_choice = input("Save to file? (y/n): ").strip().lower()
    if save_choice == 'y':
        filename = f"all_recipes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_to_file(filename, output)
        print(f"\nSaved to {filename}")

def menu():
    """Recipe scaler menu."""
    while True:
        print("\n" + "="*60)
        print("RECIPES - Manage all recipes (pizzas, doughs, general)")
        print("="*60)
        print("Create, edit, scale, and print recipes for:")
        print("• General bakery recipes")
        print("• Pizza recipes (use Batch Costing for production)")
        print("• Dough formulas (use Batch Costing for production)")
        print("• Nutritional analysis and kitchen cards")
        print("-"*60)
        print("1. Add Recipe")
        print("2. Scale Recipe")
        print("3. Edit Recipe")
        print("4. Delete Recipe")
        print("5. View Recipes")
        print("6. View Recipe Nutrition")
        print("7. Search Nutrition Database")
        print("8. Print Recipe")
        print("9. Print All Recipes")
        print("10. Add Pizza Recipe")
        print("11. Scale Pizza Recipe")
        print("12. Scale Dough to Output")
        print("13. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            add_recipe()
        elif choice == '2':
            scale_recipe()
        elif choice == '3':
            edit_recipe()
        elif choice == '4':
            delete_recipe()
        elif choice == '5':
            view_recipes()
        elif choice == '6':
            view_recipe_nutrition()
        elif choice == '7':
            search_nutrition_database()
        elif choice == '8':
            print_recipe()
        elif choice == '9':
            print_all_recipes()
        elif choice == '10':
            add_pizza_recipe()
        elif choice == '11':
            scale_pizza_recipe()
        elif choice == '12':
            scale_dough_to_output()
        elif choice == '13':
            break
        else:
            print("Invalid choice")
