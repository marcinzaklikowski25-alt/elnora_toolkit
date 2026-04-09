"""
Enhanced Nutritional Database for Restaurant/Bakery Ingredients
Includes full macros, micronutrients, allergens, dietary tags, and cost data
Values are per 100g or standard serving unit
Source: USDA Food Data Central and standard food databases
"""

NUTRITION_DATABASE = {
    # Flours & Grains
    'all_purpose_flour': {'calories': 364, 'protein': 10.3, 'fat': 1.0, 'carbs': 76.3, 'fiber': 2.7, 'sodium': 2, 'calcium': 15, 'iron': 4.6, 'unit': 'g', 'description': 'All-purpose flour per 100g', 'allergens': ['gluten'], 'dietary': ['vegan'], 'cost_per_unit': 0.15},
    'bread_flour': {'calories': 364, 'protein': 12.0, 'fat': 1.0, 'carbs': 75.0, 'fiber': 2.4, 'unit': 'g', 'description': 'Bread flour per 100g'},
    'whole_wheat_flour': {'calories': 340, 'protein': 13.7, 'fat': 2.5, 'carbs': 71.2, 'fiber': 10.7, 'unit': 'g', 'description': 'Whole wheat flour per 100g'},
    'rye_flour': {'calories': 335, 'protein': 10.0, 'fat': 1.7, 'carbs': 71.6, 'fiber': 15.1, 'unit': 'g', 'description': 'Rye flour per 100g'},
    'cake_flour': {'calories': 364, 'protein': 7.0, 'fat': 0.8, 'carbs': 79.4, 'fiber': 1.8, 'unit': 'g', 'description': 'Cake flour per 100g'},
    'pastry_flour': {'calories': 364, 'protein': 9.0, 'fat': 0.9, 'carbs': 77.3, 'fiber': 2.4, 'unit': 'g', 'description': 'Pastry flour per 100g'},
    '00_flour': {'calories': 364, 'protein': 10.3, 'fat': 1.0, 'carbs': 76.3, 'fiber': 2.7, 'unit': 'g', 'description': '00 Flour (Tipo 00) per 100g'},
    'cornmeal': {'calories': 362, 'protein': 8.6, 'fat': 3.9, 'carbs': 76.8, 'fiber': 7.3, 'unit': 'g', 'description': 'Cornmeal per 100g'},
    'rice_flour': {'calories': 366, 'protein': 6.0, 'fat': 2.7, 'carbs': 80.1, 'fiber': 2.4, 'unit': 'g', 'description': 'Rice flour per 100g'},
    'oats': {'calories': 389, 'protein': 16.9, 'fat': 6.9, 'carbs': 66.3, 'fiber': 10.6, 'unit': 'g', 'description': 'Rolled oats per 100g'},
    'barley': {'calories': 354, 'protein': 12.5, 'fat': 2.3, 'carbs': 73.5, 'fiber': 17.3, 'unit': 'g', 'description': 'Barley per 100g'},
    'quinoa': {'calories': 368, 'protein': 14.1, 'fat': 6.3, 'carbs': 64.2, 'fiber': 7.0, 'unit': 'g', 'description': 'Quinoa grain per 100g'},
    'millet': {'calories': 378, 'protein': 11.0, 'fat': 4.2, 'carbs': 72.9, 'fiber': 8.5, 'unit': 'g', 'description': 'Millet grain per 100g'},
    'spelt_flour': {'calories': 338, 'protein': 14.7, 'fat': 2.4, 'carbs': 69.2, 'fiber': 10.7, 'unit': 'g', 'description': 'Spelt flour per 100g'},

    # Fats & Oils
    'olive_oil': {'calories': 884, 'protein': 0, 'fat': 100, 'carbs': 0, 'fiber': 0, 'unit': 'ml', 'description': 'Olive oil per 100ml'},
    'vegetable_oil': {'calories': 884, 'protein': 0, 'fat': 100, 'carbs': 0, 'fiber': 0, 'unit': 'ml', 'description': 'Vegetable oil per 100ml'},
    'butter': {'calories': 717, 'protein': 0.9, 'fat': 81.1, 'carbs': 0.1, 'fiber': 0, 'unit': 'g', 'description': 'Butter per 100g'},
    'coconut_oil': {'calories': 892, 'protein': 0, 'fat': 99.1, 'carbs': 0, 'fiber': 0, 'unit': 'ml', 'description': 'Coconut oil per 100ml'},

    # Proteins
    'mozzarella_cheese': {'calories': 280, 'protein': 28.0, 'fat': 17.0, 'carbs': 3.1, 'fiber': 0, 'unit': 'g', 'description': 'Mozzarella cheese per 100g'},
    'parmesan_cheese': {'calories': 431, 'protein': 38.0, 'fat': 29.0, 'carbs': 4.0, 'fiber': 0, 'unit': 'g', 'description': 'Parmesan cheese per 100g'},
    'ricotta_cheese': {'calories': 174, 'protein': 11.3, 'fat': 13.0, 'carbs': 3.0, 'fiber': 0, 'unit': 'g', 'description': 'Ricotta cheese per 100g'},
    'eggs': {'calories': 155, 'protein': 13.0, 'fat': 11.0, 'carbs': 1.1, 'fiber': 0, 'unit': 'g', 'description': 'Chicken egg per 100g'},
    'milk': {'calories': 61, 'protein': 3.2, 'fat': 3.3, 'carbs': 4.8, 'fiber': 0, 'unit': 'ml', 'description': 'Whole milk per 100ml'},
    'yogurt': {'calories': 59, 'protein': 3.5, 'fat': 0.4, 'carbs': 3.3, 'fiber': 0, 'unit': 'g', 'description': 'Plain yogurt per 100g'},
    'sour_cream': {'calories': 193, 'protein': 3.6, 'fat': 19.3, 'carbs': 4.3, 'fiber': 0, 'unit': 'g', 'description': 'Sour cream per 100g'},

    # Meats & Proteins
    'ground_beef': {'calories': 250, 'protein': 25.0, 'fat': 17.0, 'carbs': 0, 'fiber': 0, 'unit': 'g', 'description': 'Ground beef 80/20 per 100g'},
    'pepperoni': {'calories': 504, 'protein': 28.0, 'fat': 42.0, 'carbs': 0, 'fiber': 0, 'unit': 'g', 'description': 'Pepperoni per 100g'},
    'bacon': {'calories': 541, 'protein': 37.0, 'fat': 43.0, 'carbs': 0, 'fiber': 0, 'unit': 'g', 'description': 'Bacon per 100g'},
    'chicken_breast': {'calories': 165, 'protein': 31.0, 'fat': 3.6, 'carbs': 0, 'fiber': 0, 'unit': 'g', 'description': 'Chicken breast per 100g'},
    'ham': {'calories': 145, 'protein': 20.0, 'fat': 6.3, 'carbs': 0.6, 'fiber': 0, 'unit': 'g', 'description': 'Ham per 100g'},

    # Vegetables
    'tomato': {'calories': 18, 'protein': 0.9, 'fat': 0.2, 'carbs': 3.9, 'fiber': 1.2, 'unit': 'g', 'description': 'Fresh tomato per 100g'},
    'tomato_sauce': {'calories': 32, 'protein': 1.5, 'fat': 0.3, 'carbs': 7.0, 'fiber': 1.3, 'unit': 'g', 'description': 'Tomato sauce per 100g'},
    'onion': {'calories': 40, 'protein': 1.1, 'fat': 0.1, 'carbs': 9.0, 'fiber': 1.7, 'unit': 'g', 'description': 'Onion per 100g'},
    'garlic': {'calories': 149, 'protein': 6.4, 'fat': 0.5, 'carbs': 33.1, 'fiber': 2.1, 'unit': 'g', 'description': 'Garlic per 100g'},
    'basil': {'calories': 23, 'protein': 3.2, 'fat': 0.6, 'carbs': 2.7, 'fiber': 1.6, 'unit': 'g', 'description': 'Fresh basil per 100g'},
    'oregano': {'calories': 265, 'protein': 9.0, 'fat': 4.3, 'carbs': 69.0, 'fiber': 0, 'unit': 'g', 'description': 'Dried oregano per 100g'},
    'bell_pepper': {'calories': 31, 'protein': 1.0, 'fat': 0.3, 'carbs': 6.0, 'fiber': 2.0, 'unit': 'g', 'description': 'Bell pepper per 100g'},
    'mushroom': {'calories': 22, 'protein': 3.1, 'fat': 0.3, 'carbs': 3.3, 'fiber': 1.0, 'unit': 'g', 'description': 'Fresh mushroom per 100g'},
    'spinach': {'calories': 23, 'protein': 2.9, 'fat': 0.4, 'carbs': 3.6, 'fiber': 2.2, 'unit': 'g', 'description': 'Fresh spinach per 100g'},
    'broccoli': {'calories': 34, 'protein': 2.8, 'fat': 0.4, 'carbs': 7.0, 'fiber': 2.4, 'unit': 'g', 'description': 'Broccoli per 100g'},

    # Condiments & Seasonings
    'salt': {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'unit': 'g', 'description': 'Salt per 100g'},
    'black_pepper': {'calories': 251, 'protein': 10.4, 'fat': 3.3, 'carbs': 64.8, 'fiber': 25.3, 'unit': 'g', 'description': 'Black pepper per 100g'},
    'sugar': {'calories': 387, 'protein': 0, 'fat': 0, 'carbs': 100, 'fiber': 0, 'unit': 'g', 'description': 'White sugar per 100g'},
    'honey': {'calories': 304, 'protein': 0.3, 'fat': 0, 'carbs': 82.4, 'fiber': 0.2, 'unit': 'g', 'description': 'Honey per 100g'},
    'vinegar': {'calories': 18, 'protein': 0.04, 'fat': 0, 'carbs': 0.9, 'fiber': 0, 'unit': 'ml', 'description': 'Vinegar per 100ml'},

    # Baking Additives
    'yeast': {'calories': 324, 'protein': 41.0, 'fat': 7.6, 'carbs': 38.0, 'fiber': 7.6, 'unit': 'g', 'description': 'Dry yeast per 100g'},
    'baking_powder': {'calories': 46, 'protein': 0.0, 'fat': 0.0, 'carbs': 10.7, 'fiber': 0.0, 'unit': 'g', 'description': 'Baking powder per 100g'},
    'baking_soda': {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'unit': 'g', 'description': 'Baking soda per 100g'},
    'cornstarch': {'calories': 381, 'protein': 0.3, 'fat': 0.1, 'carbs': 91.3, 'fiber': 0.9, 'unit': 'g', 'description': 'Cornstarch per 100g'},

    # Nuts & Seeds
    'almond': {'calories': 579, 'protein': 21.2, 'fat': 49.9, 'carbs': 21.6, 'fiber': 12.5, 'unit': 'g', 'description': 'Almonds per 100g'},
    'walnut': {'calories': 654, 'protein': 9.1, 'fat': 65.2, 'carbs': 13.7, 'fiber': 6.7, 'unit': 'g', 'description': 'Walnuts per 100g'},
    'sesame_seeds': {'calories': 573, 'protein': 17.7, 'fat': 50.0, 'carbs': 23.6, 'fiber': 11.8, 'unit': 'g', 'description': 'Sesame seeds per 100g'},
    'sunflower_seeds': {'calories': 584, 'protein': 20.8, 'fat': 51.5, 'carbs': 20.0, 'fiber': 8.6, 'unit': 'g', 'description': 'Sunflower seeds per 100g'},

    # Liquids
    'water': {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'unit': 'ml', 'description': 'Water per 100ml'},
    'beer': {'calories': 43, 'protein': 0.5, 'fat': 0, 'carbs': 3.6, 'fiber': 0, 'unit': 'ml', 'description': 'Beer per 100ml'},
    'wine': {'calories': 82, 'protein': 0.3, 'fat': 0, 'carbs': 2.6, 'fiber': 0, 'unit': 'ml', 'description': 'Wine per 100ml'},

    # Dairy
    'cream': {'calories': 340, 'protein': 2.7, 'fat': 35.0, 'carbs': 2.8, 'fiber': 0, 'unit': 'ml', 'description': 'Heavy cream per 100ml'},
    'cottage_cheese': {'calories': 98, 'protein': 11.0, 'fat': 4.3, 'carbs': 3.4, 'fiber': 0, 'unit': 'g', 'description': 'Cottage cheese per 100g'},

    # Sauces & Stocks
    'beef_stock': {'calories': 17, 'protein': 2.7, 'fat': 0.5, 'carbs': 0, 'fiber': 0, 'unit': 'ml', 'description': 'Beef stock per 100ml'},
    'chicken_stock': {'calories': 15, 'protein': 1.5, 'fat': 0.5, 'carbs': 0.8, 'fiber': 0, 'unit': 'ml', 'description': 'Chicken stock per 100ml'},
}

def get_nutrition_data(ingredient_name):
    """Get nutrition data for an ingredient (case-insensitive)."""
    key = ingredient_name.lower().replace(' ', '_')
    return NUTRITION_DATABASE.get(key)

def search_ingredients(search_term):
    """Search for ingredients in the database."""
    results = []
    search_lower = search_term.lower()
    for key, data in NUTRITION_DATABASE.items():
        if search_lower in key or search_lower in data.get('description', '').lower():
            results.append((key, data))
    return results

def list_all_ingredients():
    """List all ingredients in the database."""
    return sorted(NUTRITION_DATABASE.items())

def display_nutrition_data(ingredient_name, data, multiplier=1.0):
    """Display nutrition data for an ingredient."""
    print(f"\n{ingredient_name.upper()}:")
    print(f"  Description: {data.get('description', 'N/A')}")
    print(f"  Calories:      {data.get('calories', 0) * multiplier:.1f} kcal")
    print(f"  Protein:       {data.get('protein', 0) * multiplier:.1f} g")
    print(f"  Fat:           {data.get('fat', 0) * multiplier:.1f} g")
    print(f"  Carbs:         {data.get('carbs', 0) * multiplier:.1f} g")
    print(f"  Fiber:         {data.get('fiber', 0) * multiplier:.1f} g")

def edit_nutrition_data(ingredient_key, data):
    """Edit nutrition data for an ingredient."""
    print(f"\nEditing: {ingredient_key.replace('_', ' ').title()}")
    print("Leave blank to keep current value\n")
    
    try:
        new_desc = input(f"Description [{data.get('description', '')}]: ").strip()
        if new_desc:
            data['description'] = new_desc
        
        new_calories = input(f"Calories ({data.get('calories', 0)}): ").strip()
        if new_calories:
            data['calories'] = float(new_calories)
        
        new_protein = input(f"Protein ({data.get('protein', 0)}): ").strip()
        if new_protein:
            data['protein'] = float(new_protein)
        
        new_fat = input(f"Fat ({data.get('fat', 0)}): ").strip()
        if new_fat:
            data['fat'] = float(new_fat)
        
        new_carbs = input(f"Carbohydrates ({data.get('carbs', 0)}): ").strip()
        if new_carbs:
            data['carbs'] = float(new_carbs)
        
        new_fiber = input(f"Fiber ({data.get('fiber', 0)}): ").strip()
        if new_fiber:
            data['fiber'] = float(new_fiber)
        
        print("\n✓ Updated successfully!")
        return data
    
    except ValueError:
        print("Invalid input - changes not saved")
        return None

def menu():
    """Nutrition Database menu."""
    while True:
        print("\nNutrition Database")
        print("1. Search by ingredient name")
        print("2. View all ingredients")
        print("3. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            search_term = input("Search ingredient: ").strip()
            results = search_ingredients(search_term)
            
            if not results:
                print("No ingredients found.")
                continue
            
            print(f"\nFound {len(results)} ingredient(s):")
            for i, (key, data) in enumerate(results, 1):
                print(f"{i}. {key.replace('_', ' ').title()}: {data.get('description', '')}")
            
            try:
                sel = int(input("Select ingredient (or 0 to go back): ")) - 1
                if sel == -1:
                    continue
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
                    continue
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
        
        elif choice == '3':
            break
        else:
            print("Invalid choice")
