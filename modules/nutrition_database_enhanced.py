"""
Enhanced Nutritional Database for Restaurant/Bakery Ingredients
Includes full macros, micronutrients, allergens, dietary tags, and cost data
Values are per 100g or standard serving unit
Source: USDA Food Data Central and standard food databases
"""

NUTRITION_DATABASE = {
    # ===== FLOURS & GRAINS =====
    'all_purpose_flour': {'calories': 364, 'protein': 10.3, 'fat': 1.0, 'carbs': 76.3, 'fiber': 2.7, 'sodium': 2, 'calcium': 15, 'iron': 4.6, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'All-purpose flour per 100g', 'allergens': ['gluten'], 'dietary': ['vegan', 'vegetarian'], 'cost': 0.15},
    'bread_flour': {'calories': 364, 'protein': 12.0, 'fat': 1.0, 'carbs': 75.0, 'fiber': 2.4, 'sodium': 2, 'calcium': 16, 'iron': 5.0, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Bread flour per 100g', 'allergens': ['gluten'], 'dietary': ['vegan', 'vegetarian'], 'cost': 0.18},
    'whole_wheat_flour': {'calories': 340, 'protein': 13.7, 'fat': 2.5, 'carbs': 71.2, 'fiber': 10.7, 'sodium': 2, 'calcium': 34, 'iron': 3.3, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Whole wheat flour per 100g', 'allergens': ['gluten'], 'dietary': ['vegan', 'vegetarian'], 'cost': 0.22},
    'rye_flour': {'calories': 335, 'protein': 10.0, 'fat': 1.7, 'carbs': 71.6, 'fiber': 15.1, 'sodium': 2, 'calcium': 20, 'iron': 2.7, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Rye flour per 100g', 'allergens': ['gluten'], 'dietary': ['vegan', 'vegetarian'], 'cost': 0.35},
    'cake_flour': {'calories': 364, 'protein': 7.0, 'fat': 0.8, 'carbs': 79.4, 'fiber': 1.8, 'sodium': 2, 'calcium': 14, 'iron': 4.3, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Cake flour per 100g', 'allergens': ['gluten'], 'dietary': ['vegan', 'vegetarian'], 'cost': 0.20},
    'pastry_flour': {'calories': 364, 'protein': 9.0, 'fat': 0.9, 'carbs': 77.3, 'fiber': 2.4, 'sodium': 2, 'calcium': 15, 'iron': 4.5, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Pastry flour per 100g', 'allergens': ['gluten'], 'dietary': ['vegan', 'vegetarian'], 'cost': 0.20},
    'almond_flour': {'calories': 579, 'protein': 21.2, 'fat': 49.9, 'carbs': 21.6, 'fiber': 12.5, 'sodium': 11, 'calcium': 264, 'iron': 3.7, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Almond flour per 100g', 'allergens': ['tree_nuts'], 'dietary': ['gluten-free', 'vegan', 'keto'], 'cost': 1.50},
    'coconut_flour': {'calories': 354, 'protein': 9.6, 'fat': 9.3, 'carbs': 65.2, 'fiber': 38.7, 'sodium': 10, 'calcium': 112, 'iron': 3.6, 'vit_c': 2.0, 'vit_d': 0, 'unit': 'g', 'description': 'Coconut flour per 100g', 'allergens': [], 'dietary': ['gluten-free', 'vegan', 'keto'], 'cost': 1.20},
    'cornmeal': {'calories': 362, 'protein': 8.6, 'fat': 3.9, 'carbs': 76.8, 'fiber': 7.3, 'sodium': 6, 'calcium': 11, 'iron': 4.6, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Cornmeal per 100g', 'allergens': [], 'dietary': ['gluten-free', 'vegan'], 'cost': 0.25},
    'rice_flour': {'calories': 366, 'protein': 6.0, 'fat': 2.7, 'carbs': 80.1, 'fiber': 2.4, 'sodium': 0, 'calcium': 10, 'iron': 0.4, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Rice flour per 100g', 'allergens': [], 'dietary': ['gluten-free', 'vegan'], 'cost': 0.40},
    'oats': {'calories': 389, 'protein': 16.9, 'fat': 6.9, 'carbs': 66.3, 'fiber': 10.6, 'sodium': 2, 'calcium': 54, 'iron': 4.3, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Rolled oats per 100g', 'allergens': ['gluten'], 'dietary': ['vegan'], 'cost': 0.45},
    'spelt_flour': {'calories': 338, 'protein': 14.7, 'fat': 2.4, 'carbs': 69.2, 'fiber': 10.7, 'sodium': 3, 'calcium': 43, 'iron': 2.7, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Spelt flour per 100g', 'allergens': ['gluten'], 'dietary': ['vegan'], 'cost': 0.80},

    # ===== FATS & OILS =====
    'olive_oil': {'calories': 884, 'protein': 0, 'fat': 100, 'carbs': 0, 'fiber': 0, 'sodium': 2, 'calcium': 1, 'iron': 0.1, 'vit_c': 0, 'vit_d': 0, 'unit': 'ml', 'description': 'Olive oil per 100ml', 'allergens': [], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 1.50},
    'vegetable_oil': {'calories': 884, 'protein': 0, 'fat': 100, 'carbs': 0, 'fiber': 0, 'sodium': 0, 'calcium': 0, 'iron': 0, 'vit_c': 0, 'vit_d': 0, 'unit': 'ml', 'description': 'Vegetable oil per 100ml', 'allergens': [], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 0.80},
    'butter': {'calories': 717, 'protein': 0.9, 'fat': 81.1, 'carbs': 0.1, 'fiber': 0, 'sodium': 714, 'calcium': 24, 'iron': 0.2, 'vit_c': 0, 'vit_d': 1.5, 'unit': 'g', 'description': 'Butter per 100g', 'allergens': ['dairy'], 'dietary': ['gluten-free', 'keto'], 'cost': 0.85},
    'coconut_oil': {'calories': 892, 'protein': 0, 'fat': 99.1, 'carbs': 0, 'fiber': 0, 'sodium': 0, 'calcium': 0, 'iron': 0, 'vit_c': 0, 'vit_d': 0, 'unit': 'ml', 'description': 'Coconut oil per 100ml', 'allergens': [], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 1.80},
    'ghee': {'calories': 900, 'protein': 0, 'fat': 99.5, 'carbs': 0, 'fiber': 0, 'sodium': 50, 'calcium': 5, 'iron': 0, 'vit_c': 0, 'vit_d': 1.0, 'unit': 'g', 'description': 'Ghee per 100g', 'allergens': ['dairy'], 'dietary': ['gluten-free', 'keto'], 'cost': 2.00},

    # ===== PROTEINS & DAIRY =====
    'mozzarella_cheese': {'calories': 280, 'protein': 28.0, 'fat': 17.0, 'carbs': 3.1, 'fiber': 0, 'sodium': 505, 'calcium': 505, 'iron': 0.2, 'vit_c': 0, 'vit_d': 0.6, 'unit': 'g', 'description': 'Mozzarella cheese per 100g', 'allergens': ['dairy', 'milk'], 'dietary': ['gluten-free', 'keto'], 'cost': 2.50},
    'parmesan_cheese': {'calories': 431, 'protein': 38.0, 'fat': 29.0, 'carbs': 4.0, 'fiber': 0, 'sodium': 450, 'calcium': 1099, 'iron': 0.7, 'vit_c': 0, 'vit_d': 1.4, 'unit': 'g', 'description': 'Parmesan cheese per 100g', 'allergens': ['dairy', 'milk'], 'dietary': ['gluten-free', 'keto'], 'cost': 3.50},
    'ricotta_cheese': {'calories': 174, 'protein': 11.3, 'fat': 13.0, 'carbs': 3.0, 'fiber': 0, 'sodium': 70, 'calcium': 207, 'iron': 0.3, 'vit_c': 0, 'vit_d': 0.3, 'unit': 'g', 'description': 'Ricotta cheese per 100g', 'allergens': ['dairy', 'milk'], 'dietary': ['gluten-free', 'keto'], 'cost': 1.80},
    'eggs': {'calories': 155, 'protein': 13.0, 'fat': 11.0, 'carbs': 1.1, 'fiber': 0, 'sodium': 124, 'calcium': 56, 'iron': 1.2, 'vit_c': 0, 'vit_d': 2.0, 'unit': 'g', 'description': 'Chicken egg per 100g', 'allergens': ['eggs'], 'dietary': ['gluten-free', 'keto'], 'cost': 0.25},
    'whole_milk': {'calories': 61, 'protein': 3.2, 'fat': 3.3, 'carbs': 4.8, 'fiber': 0, 'sodium': 50, 'calcium': 113, 'iron': 0.1, 'vit_c': 1.3, 'vit_d': 0.5, 'unit': 'ml', 'description': 'Whole milk per 100ml', 'allergens': ['dairy', 'milk'], 'dietary': ['gluten-free'], 'cost': 0.12},
    'greek_yogurt': {'calories': 59, 'protein': 10.2, 'fat': 0.4, 'carbs': 3.3, 'fiber': 0, 'sodium': 75, 'calcium': 127, 'iron': 0.1, 'vit_c': 0.5, 'vit_d': 0.4, 'unit': 'g', 'description': 'Greek yogurt per 100g', 'allergens': ['dairy', 'milk'], 'dietary': ['gluten-free', 'keto'], 'cost': 0.40},
    'heavy_cream': {'calories': 340, 'protein': 2.7, 'fat': 35.0, 'carbs': 2.8, 'fiber': 0, 'sodium': 60, 'calcium': 100, 'iron': 0.1, 'vit_c': 1.5, 'vit_d': 2.0, 'unit': 'ml', 'description': 'Heavy cream per 100ml', 'allergens': ['dairy', 'milk'], 'dietary': ['gluten-free', 'keto'], 'cost': 0.75},

    # ===== MEATS & PROTEINS =====
    'ground_beef': {'calories': 250, 'protein': 25.0, 'fat': 17.0, 'carbs': 0, 'fiber': 0, 'sodium': 75, 'calcium': 12, 'iron': 2.6, 'vit_c': 0, 'vit_d': 0.1, 'unit': 'g', 'description': 'Ground beef 80/20 per 100g', 'allergens': [], 'dietary': ['gluten-free', 'keto'], 'cost': 5.50},
    'chicken_breast': {'calories': 165, 'protein': 31.0, 'fat': 3.6, 'carbs': 0, 'fiber': 0, 'sodium': 74, 'calcium': 15, 'iron': 0.3, 'vit_c': 0, 'vit_d': 0.1, 'unit': 'g', 'description': 'Chicken breast per 100g', 'allergens': [], 'dietary': ['gluten-free', 'keto'], 'cost': 4.00},
    'bacon': {'calories': 541, 'protein': 37.0, 'fat': 43.0, 'carbs': 0, 'fiber': 0, 'sodium': 1021, 'calcium': 8, 'iron': 0.8, 'vit_c': 0, 'vit_d': 0.1, 'unit': 'g', 'description': 'Bacon per 100g', 'allergens': [], 'dietary': ['gluten-free', 'keto'], 'cost': 7.50},
    'ham': {'calories': 145, 'protein': 20.0, 'fat': 6.3, 'carbs': 0.6, 'fiber': 0, 'sodium': 1009, 'calcium': 6, 'iron': 0.6, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Ham per 100g', 'allergens': ['soy'], 'dietary': ['gluten-free', 'keto'], 'cost': 4.50},
    'sausage': {'calories': 301, 'protein': 28.0, 'fat': 21.0, 'carbs': 0.4, 'fiber': 0, 'sodium': 750, 'calcium': 12, 'iron': 1.3, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Sausage per 100g', 'allergens': [], 'dietary': ['gluten-free', 'keto'], 'cost': 6.00},
    'ground_turkey': {'calories': 189, 'protein': 29.0, 'fat': 8.0, 'carbs': 0, 'fiber': 0, 'sodium': 75, 'calcium': 15, 'iron': 1.3, 'vit_c': 0, 'vit_d': 0.1, 'unit': 'g', 'description': 'Ground turkey per 100g', 'allergens': [], 'dietary': ['gluten-free', 'keto'], 'cost': 4.25},

    # ===== VEGETABLES =====
    'tomato': {'calories': 18, 'protein': 0.9, 'fat': 0.2, 'carbs': 3.9, 'fiber': 1.2, 'sodium': 12, 'calcium': 12, 'iron': 0.3, 'vit_c': 13.7, 'vit_d': 0, 'unit': 'g', 'description': 'Fresh tomato per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 0.50},
    'tomato_sauce': {'calories': 32, 'protein': 1.5, 'fat': 0.3, 'carbs': 7.0, 'fiber': 1.3, 'sodium': 400, 'calcium': 15, 'iron': 0.4, 'vit_c': 6.0, 'vit_d': 0, 'unit': 'g', 'description': 'Tomato sauce per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.30},
    'onion': {'calories': 40, 'protein': 1.1, 'fat': 0.1, 'carbs': 9.0, 'fiber': 1.7, 'sodium': 4, 'calcium': 23, 'iron': 0.2, 'vit_c': 7.4, 'vit_d': 0, 'unit': 'g', 'description': 'Onion per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 0.35},
    'garlic': {'calories': 149, 'protein': 6.4, 'fat': 0.5, 'carbs': 33.1, 'fiber': 2.1, 'sodium': 17, 'calcium': 181, 'iron': 1.7, 'vit_c': 31.2, 'vit_d': 0, 'unit': 'g', 'description': 'Garlic per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 1.00},
    'bell_pepper': {'calories': 31, 'protein': 1.0, 'fat': 0.3, 'carbs': 6.0, 'fiber': 2.0, 'sodium': 2, 'calcium': 11, 'iron': 0.3, 'vit_c': 80.4, 'vit_d': 0, 'unit': 'g', 'description': 'Bell pepper per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.60},
    'mushroom': {'calories': 22, 'protein': 3.1, 'fat': 0.3, 'carbs': 3.3, 'fiber': 1.0, 'sodium': 5, 'calcium': 3, 'iron': 0.5, 'vit_c': 2.8, 'vit_d': 0.2, 'unit': 'g', 'description': 'Fresh mushroom per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 1.20},
    'spinach': {'calories': 23, 'protein': 2.9, 'fat': 0.4, 'carbs': 3.6, 'fiber': 2.2, 'sodium': 71, 'calcium': 99, 'iron': 2.7, 'vit_c': 8.4, 'vit_d': 0, 'unit': 'g', 'description': 'Fresh spinach per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 1.50},
    'broccoli': {'calories': 34, 'protein': 2.8, 'fat': 0.4, 'carbs': 7.0, 'fiber': 2.4, 'sodium': 64, 'calcium': 47, 'iron': 0.7, 'vit_c': 89.2, 'vit_d': 0, 'unit': 'g', 'description': 'Broccoli per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.80},
    'carrot': {'calories': 41, 'protein': 0.9, 'fat': 0.2, 'carbs': 10.0, 'fiber': 2.8, 'sodium': 69, 'calcium': 33, 'iron': 0.3, 'vit_c': 5.5, 'vit_d': 0, 'unit': 'g', 'description': 'Carrot per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.30},
    'lettuce': {'calories': 15, 'protein': 1.2, 'fat': 0.3, 'carbs': 2.9, 'fiber': 1.3, 'sodium': 4, 'calcium': 36, 'iron': 0.4, 'vit_c': 3.7, 'vit_d': 0, 'unit': 'g', 'description': 'Lettuce per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.40},
    'cucumber': {'calories': 16, 'protein': 0.7, 'fat': 0.1, 'carbs': 3.6, 'fiber': 0.5, 'sodium': 2, 'calcium': 16, 'iron': 0.3, 'vit_c': 2.8, 'vit_d': 0, 'unit': 'g', 'description': 'Cucumber per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.35},
    'potato': {'calories': 77, 'protein': 2.1, 'fat': 0.1, 'carbs': 17.5, 'fiber': 2.1, 'sodium': 6, 'calcium': 12, 'iron': 0.8, 'vit_c': 19.7, 'vit_d': 0, 'unit': 'g', 'description': 'Potato per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.25},

    # ===== FRUITS & BERRIES =====
    'apple': {'calories': 52, 'protein': 0.3, 'fat': 0.2, 'carbs': 13.8, 'fiber': 2.4, 'sodium': 2, 'calcium': 5, 'iron': 0.1, 'vit_c': 4.6, 'vit_d': 0, 'unit': 'g', 'description': 'Apple per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.60},
    'banana': {'calories': 89, 'protein': 1.1, 'fat': 0.3, 'carbs': 23.0, 'fiber': 2.6, 'sodium': 1, 'calcium': 5, 'iron': 0.3, 'vit_c': 8.7, 'vit_d': 0, 'unit': 'g', 'description': 'Banana per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.35},
    'strawberry': {'calories': 32, 'protein': 0.8, 'fat': 0.3, 'carbs': 7.7, 'fiber': 2.0, 'sodium': 2, 'calcium': 16, 'iron': 0.4, 'vit_c': 58.8, 'vit_d': 0, 'unit': 'g', 'description': 'Strawberry per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 2.50},
    'blueberry': {'calories': 57, 'protein': 0.7, 'fat': 0.3, 'carbs': 14.5, 'fiber': 2.4, 'sodium': 1, 'calcium': 6, 'iron': 0.3, 'vit_c': 9.7, 'vit_d': 0, 'unit': 'g', 'description': 'Blueberry per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 3.50},
    'orange': {'calories': 47, 'protein': 0.9, 'fat': 0.1, 'carbs': 11.8, 'fiber': 2.4, 'sodium': 1, 'calcium': 40, 'iron': 0.1, 'vit_c': 53.2, 'vit_d': 0, 'unit': 'g', 'description': 'Orange per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.50},
    'lemon': {'calories': 29, 'protein': 1.1, 'fat': 0.3, 'carbs': 9.3, 'fiber': 2.8, 'sodium': 6, 'calcium': 26, 'iron': 0.6, 'vit_c': 53.0, 'vit_d': 0, 'unit': 'g', 'description': 'Lemon per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.40},
    'chocolate': {'calories': 535, 'protein': 4.9, 'fat': 30.5, 'carbs': 57.9, 'fiber': 3.3, 'sodium': 6, 'calcium': 12, 'iron': 67.4, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Dark chocolate 70% per 100g', 'allergens': ['tree_nuts'], 'dietary': ['vegan', 'gluten-free'], 'cost': 2.80},
    'cocoa_powder': {'calories': 230, 'protein': 12.3, 'fat': 12.0, 'carbs': 47.5, 'fiber': 37.0, 'sodium': 12, 'calcium': 12, 'iron': 3.8, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Unsweetened cocoa powder per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 1.50},

    # ===== NUTS & SEEDS =====
    'almond': {'calories': 579, 'protein': 21.2, 'fat': 49.9, 'carbs': 21.6, 'fiber': 12.5, 'sodium': 1, 'calcium': 264, 'iron': 3.7, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Almonds per 100g', 'allergens': ['tree_nuts'], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 4.50},
    'walnut': {'calories': 654, 'protein': 9.1, 'fat': 65.2, 'carbs': 13.7, 'fiber': 6.7, 'sodium': 2, 'calcium': 98, 'iron': 2.9, 'vit_c': 1.3, 'vit_d': 0, 'unit': 'g', 'description': 'Walnuts per 100g', 'allergens': ['tree_nuts'], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 5.00},
    'peanut': {'calories': 567, 'protein': 25.8, 'fat': 49.2, 'carbs': 16.1, 'fiber': 8.6, 'sodium': 7, 'calcium': 92, 'iron': 1.6, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Peanuts per 100g', 'allergens': ['peanuts'], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 2.50},
    'peanut_butter': {'calories': 588, 'protein': 25.0, 'fat': 50.0, 'carbs': 20.0, 'fiber': 6.0, 'sodium': 450, 'calcium': 49, 'iron': 1.6, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Peanut butter per 100g', 'allergens': ['peanuts'], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 2.00},
    'sesame_seeds': {'calories': 573, 'protein': 17.7, 'fat': 50.0, 'carbs': 23.6, 'fiber': 11.8, 'sodium': 75, 'calcium': 975, 'iron': 14.6, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Sesame seeds per 100g', 'allergens': ['sesame'], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 3.50},

    # ===== SEASONINGS & SPICES =====
    'salt': {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'sodium': 38758, 'calcium': 1260, 'iron': 0.1, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Salt per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.05},
    'black_pepper': {'calories': 251, 'protein': 10.4, 'fat': 3.3, 'carbs': 64.8, 'fiber': 25.3, 'sodium': 20, 'calcium': 443, 'iron': 9.7, 'vit_c': 21.0, 'vit_d': 0, 'unit': 'g', 'description': 'Black pepper per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.50},
    'cinnamon': {'calories': 247, 'protein': 3.9, 'fat': 3.2, 'carbs': 80.6, 'fiber': 53.1, 'sodium': 10, 'calcium': 1002, 'iron': 8.3, 'vit_c': 3.8, 'vit_d': 0, 'unit': 'g', 'description': 'Cinnamon per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 1.00},
    'vanilla_extract': {'calories': 288, 'protein': 0.1, 'fat': 0.1, 'carbs': 11.0, 'fiber': 0, 'sodium': 2, 'calcium': 2, 'iron': 0.1, 'vit_c': 0, 'vit_d': 0, 'unit': 'ml', 'description': 'Vanilla extract per 100ml', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 5.00},
    'baking_powder': {'calories': 46, 'protein': 0.0, 'fat': 0.0, 'carbs': 10.7, 'fiber': 0.0, 'sodium': 13500, 'calcium': 0, 'iron': 0, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Baking powder per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.30},
    'baking_soda': {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'sodium': 27360, 'calcium': 0, 'iron': 0, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Baking soda per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.20},

    # ===== CONDIMENTS =====
    'honey': {'calories': 304, 'protein': 0.3, 'fat': 0, 'carbs': 82.4, 'fiber': 0.2, 'sodium': 4, 'calcium': 6, 'iron': 0.4, 'vit_c': 0.5, 'vit_d': 0, 'unit': 'g', 'description': 'Honey per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.50},
    'sugar': {'calories': 387, 'protein': 0, 'fat': 0, 'carbs': 100, 'fiber': 0, 'sodium': 1, 'calcium': 1, 'iron': 0, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'White sugar per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.15},
    'maple_syrup': {'calories': 260, 'protein': 0, 'fat': 0.1, 'carbs': 67.0, 'fiber': 0, 'sodium': 12, 'calcium': 102, 'iron': 2.4, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Maple syrup per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 1.20},
    'agave_nectar': {'calories': 310, 'protein': 0.1, 'fat': 0, 'carbs': 76.0, 'fiber': 0, 'sodium': 4, 'calcium': 1, 'iron': 0.6, 'vit_c': 0, 'vit_d': 0, 'unit': 'g', 'description': 'Agave nectar per 100g', 'allergens': [], 'dietary': ['vegan', 'gluten-free'], 'cost': 0.80},

    # ===== WATER & BEVERAGES =====
    'water': {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0, 'sodium': 0, 'calcium': 0, 'iron': 0, 'vit_c': 0, 'vit_d': 0, 'unit': 'ml', 'description': 'Water per 100ml', 'allergens': [], 'dietary': ['vegan', 'gluten-free', 'keto'], 'cost': 0.01},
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

def get_ingredients_by_dietary(dietary_tag):
    """Get all ingredients suitable for a dietary restriction."""
    results = []
    for key, data in NUTRITION_DATABASE.items():
        if dietary_tag.lower() in [d.lower() for d in data.get('dietary', [])]:
            results.append((key, data))
    return results

def display_nutrition_data(ingredient_name, data, multiplier=1.0):
    """Display nutrition data for an ingredient with full details."""
    print(f"\n{'='*50}")
    print(f"{ingredient_name.upper()}")
    print(f"{'='*50}")
    print(f"Description: {data.get('description', 'N/A')}")
    print(f"\n--- MACRONUTRIENTS ---")
    print(f"  Calories:    {data.get('calories', 0) * multiplier:.1f} kcal")
    print(f"  Protein:     {data.get('protein', 0) * multiplier:.1f} g")
    print(f"  Fat:         {data.get('fat', 0) * multiplier:.1f} g")
    print(f"  Carbs:       {data.get('carbs', 0) * multiplier:.1f} g")
    print(f"  Fiber:       {data.get('fiber', 0) * multiplier:.1f} g")
    
    print(f"\n--- MICRONUTRIENTS ---")
    print(f"  Sodium:      {data.get('sodium', 0) * multiplier:.0f} mg")
    print(f"  Calcium:     {data.get('calcium', 0) * multiplier:.0f} mg")
    print(f"  Iron:        {data.get('iron', 0) * multiplier:.1f} mg")
    print(f"  Vitamin C:   {data.get('vit_c', 0) * multiplier:.1f} mg")
    print(f"  Vitamin D:   {data.get('vit_d', 0) * multiplier:.1f} μg")
    
    allergens = data.get('allergens', [])
    if allergens:
        print(f"\n--- ALLERGENS ---")
        print(f"  {', '.join(allergens)}")
    
    dietary = data.get('dietary', [])
    if dietary:
        print(f"\n--- DIETARY SUITABLE FOR ---")
        print(f"  {', '.join(dietary)}")
    
    cost = data.get('cost', 0)
    unit = data.get('unit', 'g')
    print(f"\n--- COST ---")
    print(f"  ${cost:.2f} per {unit if unit != 'g' else '100g'}")

def calculate_macros(ingredients):
    """Calculate total macros for a list of ingredients with amounts."""
    totals = {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0}
    for ingredient, amount in ingredients:
        data = get_nutrition_data(ingredient)
        if data:
            multiplier = amount / 100.0
            for key in totals:
                totals[key] += data.get(key, 0) * multiplier
    return totals

def macro_ratio(ingredients):
    """Calculate macro ratio percentages."""
    macros = calculate_macros(ingredients)
    total_cals = macros['calories']
    if total_cals == 0:
        return {}
    return {
        'protein_pct': (macros['protein'] * 4) / total_cals * 100,
        'fat_pct': (macros['fat'] * 9) / total_cals * 100,
        'carbs_pct': (macros['carbs'] * 4) / total_cals * 100,
    }

def menu():
    """Nutrition Database menu."""
    while True:
        print("\n" + "="*50)
        print("NUTRITION DATABASE")
        print("="*50)
        print("1. Search by ingredient name")
        print("2. View all ingredients")
        print("3. Filter by dietary tag (vegan, gluten-free, keto, etc.)")
        print("4. Compare ingredients")
        print("5. Back")
        
        choice = input("\nSelect: ").strip()
        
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
                display_nutrition_data(key, data)
            except (ValueError, IndexError):
                print("Invalid selection")
        
        elif choice == '2':
            all_ingredients = list_all_ingredients()
            print(f"\nAll {len(all_ingredients)} ingredients in database:\n")
            for i, (key, data) in enumerate(all_ingredients, 1):
                cost = data.get('cost', 0)
                unit = data.get('unit', 'g')
                print(f"{i:3}. {key.replace('_', ' ').title():<30} - ${cost:.2f}/{unit}")
            
            try:
                sel = int(input("\nSelect ingredient (or 0 to go back): ")) - 1
                if sel == -1:
                    continue
                key, data = all_ingredients[sel]
                display_nutrition_data(key, data)
            except (ValueError, IndexError):
                print("Invalid selection")
        
        elif choice == '3':
            print("\nDietary tags: vegan, vegetarian, gluten-free, keto, dairy-free")
            tag = input("Enter dietary tag: ").strip().lower()
            results = get_ingredients_by_dietary(tag)
            
            if not results:
                print(f"No ingredients found for '{tag}'")
                continue
            
            print(f"\nFound {len(results)} ingredient(s) suitable for {tag}:")
            for i, (key, data) in enumerate(results, 1):
                print(f"{i}. {key.replace('_', ' ').title()}")
        
        elif choice == '4':
            ing1 = input("First ingredient: ").strip()
            ing2 = input("Second ingredient: ").strip()
            
            data1 = get_nutrition_data(ing1)
            data2 = get_nutrition_data(ing2)
            
            if not data1 or not data2:
                print("One or both ingredients not found")
                continue
            
            print(f"\n{'Nutrient':<15} {ing1.title():<20} {ing2.title():<20}")
            print("-" * 55)
            for nutrient in ['calories', 'protein', 'fat', 'carbs', 'fiber']:
                print(f"{nutrient.title():<15} {data1.get(nutrient, 0):<20.1f} {data2.get(nutrient, 0):<20.1f}")
        
        elif choice == '5':
            break
        else:
            print("Invalid choice")
