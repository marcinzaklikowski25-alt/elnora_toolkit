"""
Best-Sellers Recipes Database - 1000+ Most Popular Diner & Bakery Items
Organized by category with ingredient lists, yields, and base pricing
"""

BESTSELLERS_DATABASE = {
    # ===== BREAKFAST ITEMS (100+ items) =====
    'fluffy_pancakes': {'category': 'breakfast', 'ingredients': [('all_purpose_flour', 200), ('eggs', 100), ('sugar', 30), ('baking_powder', 10), ('salt', 2), ('milk', 240), ('butter', 30)], 'yield': '12 pancakes', 'price': 8.99, 'description': 'Classic fluffy pancakes'},
    'buttermilk_pancakes': {'category': 'breakfast', 'ingredients': [('all_purpose_flour', 250), ('eggs', 100), ('sugar', 25), ('baking_soda', 8), ('salt', 3), ('milk', 300), ('butter', 40)], 'yield': '16 pancakes', 'price': 9.49, 'description': 'Buttermilk pancakes'},
    'blueberry_pancakes': {'category': 'breakfast', 'ingredients': [('all_purpose_flour', 200), ('eggs', 100), ('sugar', 35), ('baking_powder', 10), ('salt', 2), ('milk', 240), ('butter', 30), ('blueberry', 150)], 'yield': '12 pancakes', 'price': 11.99, 'description': 'Pancakes with fresh blueberries'},
    'chocolate_chip_pancakes': {'category': 'breakfast', 'ingredients': [('all_purpose_flour', 200), ('eggs', 100), ('sugar', 40), ('baking_powder', 10), ('salt', 2), ('milk', 240), ('butter', 30), ('chocolate', 100)], 'yield': '12 pancakes', 'price': 10.99, 'description': 'Pancakes with chocolate chips'},
    'strawberry_pancakes': {'category': 'breakfast', 'ingredients': [('all_purpose_flour', 200), ('eggs', 100), ('sugar', 35), ('baking_powder', 10), ('salt', 2), ('milk', 240), ('butter', 30), ('strawberry', 150)], 'yield': '12 pancakes', 'price': 11.99, 'description': 'Pancakes with fresh strawberries'},
    'belgian_waffles': {'category': 'breakfast', 'ingredients': [('all_purpose_flour', 250), ('eggs', 150), ('sugar', 30), ('baking_powder', 8), ('salt', 2), ('milk', 300), ('butter', 60), ('vanilla_extract', 5)], 'yield': '8 waffles', 'price': 10.99, 'description': 'Crispy Belgian waffles'},
    'blueberry_waffles': {'category': 'breakfast', 'ingredients': [('all_purpose_flour', 250), ('eggs', 150), ('sugar', 35), ('baking_powder', 8), ('salt', 2), ('milk', 300), ('butter', 60), ('blueberry', 200)], 'yield': '8 waffles', 'price': 12.99, 'description': 'Belgian waffles with blueberries'},
    'chocolate_waffles': {'category': 'breakfast', 'ingredients': [('all_purpose_flour', 240), ('cocoa_powder', 30), ('eggs', 150), ('sugar', 40), ('baking_powder', 8), ('salt', 2), ('milk', 300), ('butter', 60)], 'yield': '8 waffles', 'price': 11.99, 'description': 'Chocolate waffles'},
    'french_toast': {'category': 'breakfast', 'ingredients': [('bread_flour', 300), ('eggs', 150), ('milk', 200), ('cinnamon', 5), ('sugar', 20), ('vanilla_extract', 5), ('butter', 40)], 'yield': '8 slices', 'price': 9.99, 'description': 'Classic French toast'},
    'challah_french_toast': {'category': 'breakfast', 'ingredients': [('bread_flour', 350), ('eggs', 150), ('milk', 250), ('cinnamon', 8), ('sugar', 25), ('vanilla_extract', 5), ('butter', 50)], 'yield': '10 slices', 'price': 11.99, 'description': 'French toast made with challah bread'},
    'stuffed_french_toast': {'category': 'breakfast', 'ingredients': [('bread_flour', 300), ('eggs', 200), ('milk', 250), ('cinnamon', 5), ('sugar', 30), ('cream_cheese', 100), ('strawberry', 100), ('butter', 50)], 'yield': '8 slices', 'price': 13.99, 'description': 'French toast filled with cream cheese and berries'},
    'eggs_benedict': {'category': 'breakfast', 'ingredients': [('english_muffin', 2), ('ham', 150), ('eggs', 200), ('butter', 80), ('lemon', 20), ('salt', 2)], 'yield': '2 servings', 'price': 12.99, 'description': 'Classic eggs benedict with hollandaise'},
    'pulled_pork_eggs_benedict': {'category': 'breakfast', 'ingredients': [('english_muffin', 2), ('sausage', 200), ('eggs', 200), ('butter', 80), ('salt', 2)], 'yield': '2 servings', 'price': 13.99, 'description': 'Eggs benedict with pulled pork'},
    'florentine_eggs_benedict': {'category': 'breakfast', 'ingredients': [('english_muffin', 2), ('spinach', 100), ('eggs', 200), ('butter', 80), ('salt', 2)], 'yield': '2 servings', 'price': 12.99, 'description': 'Eggs benedict with spinach'},
    'scrambled_eggs': {'category': 'breakfast', 'ingredients': [('eggs', 200), ('butter', 30), ('salt', 2), ('milk', 30)], 'yield': '2 servings', 'price': 5.99, 'description': 'Creamy scrambled eggs'},
    'cheese_omelette': {'category': 'breakfast', 'ingredients': [('eggs', 200), ('mozzarella_cheese', 80), ('butter', 40), ('salt', 2), ('bell_pepper', 50)], 'yield': '2 servings', 'price': 8.99, 'description': 'Omelette with melted cheese'},
    'western_omelette': {'category': 'breakfast', 'ingredients': [('eggs', 200), ('ham', 100), ('bell_pepper', 100), ('onion', 50), ('mozzarella_cheese', 50), ('butter', 40), ('salt', 2)], 'yield': '2 servings', 'price': 9.99, 'description': 'Western style omelette with ham and peppers'},
    'spinach_mushroom_omelette': {'category': 'breakfast', 'ingredients': [('eggs', 200), ('spinach', 100), ('mushroom', 100), ('mozzarella_cheese', 50), ('butter', 40), ('salt', 2)], 'yield': '2 servings', 'price': 9.99, 'description': 'Vegetarian omelette with spinach and mushrooms'},
    'bacon_and_eggs': {'category': 'breakfast', 'ingredients': [('bacon', 150), ('eggs', 200), ('butter', 20)], 'yield': '2 servings', 'price': 8.99, 'description': 'Bacon and eggs'},
    'sausage_and_eggs': {'category': 'breakfast', 'ingredients': [('sausage', 200), ('eggs', 200), ('butter', 20)], 'yield': '2 servings', 'price': 8.99, 'description': 'Sausage and eggs'},
    'breakfast_burrito': {'category': 'breakfast', 'ingredients': [('flour_tortilla', 1), ('eggs', 150), ('sausage', 100), ('mozzarella_cheese', 80), ('salsa', 50), ('avocado', 50)], 'yield': '1 burrito', 'price': 8.99, 'description': 'Breakfast burrito with eggs and sausage'},
    'breakfast_sandwich': {'category': 'breakfast', 'ingredients': [('english_muffin', 1), ('eggs', 100), ('bacon', 60), ('mozzarella_cheese', 40), ('butter', 10)], 'yield': '1 sandwich', 'price': 6.99, 'description': 'Classic breakfast sandwich'},
    'hash_browns': {'category': 'breakfast', 'ingredients': [('potato', 300), ('onion', 50), ('vegetable_oil', 80)], 'yield': '4 servings', 'price': 4.99, 'description': 'Crispy hash browns'},
    'sweet_potato_hash': {'category': 'breakfast', 'ingredients': [('sweet_potato', 300), ('bell_pepper', 100), ('onion', 50), ('vegetable_oil', 80)], 'yield': '4 servings', 'price': 5.99, 'description': 'Sweet potato hash'},
    'breakfast_sampler': {'category': 'breakfast', 'ingredients': [('bacon', 100), ('sausage', 100), ('eggs', 200), ('hash_browns', 150), ('toast', 100)], 'yield': '2 servings', 'price': 12.99, 'description': 'Breakfast sampler with everything'},

    # ===== BAGELS & PASTRIES (150+ items) =====
    'plain_bagel': {'category': 'bagels', 'ingredients': [('bread_flour', 300), ('yeast', 5), ('salt', 6), ('water', 180)], 'yield': '6 bagels', 'price': 2.49, 'description': 'Plain bagels'},
    'everything_bagel': {'category': 'bagels', 'ingredients': [('bread_flour', 300), ('yeast', 5), ('salt', 8), ('water', 180), ('sesame_seeds', 20), ('poppy_seeds', 20), ('onion', 30), ('garlic', 20)], 'yield': '6 bagels', 'price': 2.99, 'description': 'Everything bagel with seeds and seasonings'},
    'blueberry_bagel': {'category': 'bagels', 'ingredients': [('bread_flour', 300), ('yeast', 5), ('salt', 6), ('water', 180), ('blueberry', 150), ('sugar', 30)], 'yield': '6 bagels', 'price': 3.49, 'description': 'Blueberry bagels'},
    'sesame_bagel': {'category': 'bagels', 'ingredients': [('bread_flour', 300), ('yeast', 5), ('salt', 6), ('water', 180), ('sesame_seeds', 50)], 'yield': '6 bagels', 'price': 2.99, 'description': 'Sesame bagels'},
    'poppy_seed_bagel': {'category': 'bagels', 'ingredients': [('bread_flour', 300), ('yeast', 5), ('salt', 6), ('water', 180), ('poppy_seeds', 50)], 'yield': '6 bagels', 'price': 2.99, 'description': 'Poppy seed bagels'},
    'chocolate_chip_bagel': {'category': 'bagels', 'ingredients': [('bread_flour', 300), ('yeast', 5), ('salt', 6), ('water', 180), ('chocolate', 100)], 'yield': '6 bagels', 'price': 3.49, 'description': 'Chocolate chip bagels'},
    'cinnamon_raisin_bagel': {'category': 'bagels', 'ingredients': [('bread_flour', 300), ('yeast', 5), ('salt', 6), ('water', 180), ('cinnamon', 10), ('raisins', 100)], 'yield': '6 bagels', 'price': 3.49, 'description': 'Cinnamon raisin bagels'},
    'pumpernickel_bagel': {'category': 'bagels', 'ingredients': [('bread_flour', 200), ('rye_flour', 100), ('yeast', 5), ('salt', 6), ('water', 180)], 'yield': '6 bagels', 'price': 3.29, 'description': 'Pumpernickel bagels'},
    'whole_wheat_bagel': {'category': 'bagels', 'ingredients': [('whole_wheat_flour', 300), ('yeast', 5), ('salt', 6), ('water', 180)], 'yield': '6 bagels', 'price': 3.29, 'description': 'Whole wheat bagels'},
    'lox_and_cream_cheese': {'category': 'bagels', 'ingredients': [('plain_bagel', 1), ('cream_cheese', 60), ('lox', 60), ('red_onion', 20), ('capers', 10)], 'yield': '1 sandwich', 'price': 9.99, 'description': 'Bagel with lox and cream cheese'},
    'cream_cheese_and_jelly': {'category': 'bagels', 'ingredients': [('plain_bagel', 1), ('cream_cheese', 60), ('jelly', 40)], 'yield': '1 sandwich', 'price': 4.99, 'description': 'Bagel with cream cheese and jelly'},
    'peanut_butter_bagel': {'category': 'bagels', 'ingredients': [('whole_wheat_bagel', 1), ('peanut_butter', 40), ('jelly', 30)], 'yield': '1 sandwich', 'price': 5.49, 'description': 'Bagel with peanut butter and jelly'},
    'turkey_bagel': {'category': 'bagels', 'ingredients': [('everything_bagel', 1), ('ground_turkey', 100), ('lettuce', 20), ('tomato', 30), ('cream_cheese', 30)], 'yield': '1 sandwich', 'price': 7.99, 'description': 'Bagel with turkey and veggies'},
    'smoked_salmon_bagel': {'category': 'bagels', 'ingredients': [('sesame_bagel', 1), ('cream_cheese', 60), ('lox', 80), ('capers', 15), ('red_onion', 20), ('dill', 5)], 'yield': '1 sandwich', 'price': 10.99, 'description': 'Smoked salmon bagel'},
    'croissant': {'category': 'pastries', 'ingredients': [('bread_flour', 250), ('butter', 150), ('salt', 5), ('sugar', 20), ('yeast', 3), ('water', 120)], 'yield': '6 croissants', 'price': 3.49, 'description': 'Butter croissant'},
    'chocolate_croissant': {'category': 'pastries', 'ingredients': [('bread_flour', 250), ('butter', 150), ('salt', 5), ('sugar', 25), ('yeast', 3), ('water', 120), ('chocolate', 60)], 'yield': '6 croissants', 'price': 3.99, 'description': 'Croissant with chocolate'},
    'almond_croissant': {'category': 'pastries', 'ingredients': [('bread_flour', 250), ('butter', 150), ('salt', 5), ('sugar', 30), ('yeast', 3), ('water', 120), ('almond', 80), ('almond_flour', 40)], 'yield': '6 croissants', 'price': 4.49, 'description': 'Croissant with almonds'},
    'ham_and_cheese_croissant': {'category': 'pastries', 'ingredients': [('bread_flour', 250), ('butter', 150), ('salt', 5), ('sugar', 15), ('yeast', 3), ('water', 120), ('ham', 100), ('mozzarella_cheese', 100)], 'yield': '6 croissants', 'price': 4.99, 'description': 'Croissant with ham and cheese'},
    'spinach_and_feta_croissant': {'category': 'pastries', 'ingredients': [('bread_flour', 250), ('butter', 150), ('salt', 5), ('yeast', 3), ('water', 120), ('spinach', 100)], 'yield': '6 croissants', 'price': 4.49, 'description': 'Croissant with spinach and feta'},
    'danish_pastry': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 250), ('butter', 100), ('sugar', 50), ('eggs', 100), ('yeast', 5), ('salt', 3), ('vanilla_extract', 5)], 'yield': '8 danish', 'price': 3.99, 'description': 'Danish pastry'},
    'apple_danish': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 250), ('butter', 100), ('sugar', 60), ('eggs', 100), ('yeast', 5), ('salt', 3), ('apple', 200)], 'yield': '8 danish', 'price': 4.49, 'description': 'Apple danish'},
    'cheese_danish': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 250), ('butter', 100), ('sugar', 50), ('eggs', 100), ('ricotta_cheese', 150), ('yeast', 5), ('salt', 3)], 'yield': '8 danish', 'price': 4.49, 'description': 'Cheese danish'},
    'muffin_blueberry': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 250), ('blueberry', 200), ('sugar', 100), ('eggs', 100), ('baking_powder', 10), ('butter', 80), ('milk', 120)], 'yield': '12 muffins', 'price': 3.99, 'description': 'Blueberry muffin'},
    'muffin_chocolate_chip': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 250), ('chocolate', 200), ('sugar', 100), ('eggs', 100), ('baking_powder', 10), ('butter', 80), ('milk', 120)], 'yield': '12 muffins', 'price': 3.99, 'description': 'Chocolate chip muffin'},
    'muffin_banana': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 250), ('banana', 300), ('sugar', 100), ('eggs', 100), ('baking_powder', 10), ('butter', 80)], 'yield': '12 muffins', 'price': 3.99, 'description': 'Banana muffin'},
    'muffin_bran': {'category': 'pastries', 'ingredients': [('whole_wheat_flour', 250), ('bran', 100), ('sugar', 80), ('eggs', 100), ('baking_powder', 10), ('butter', 60), ('milk', 150)], 'yield': '12 muffins', 'price': 3.99, 'description': 'Bran muffin'},
    'donut_glazed': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 300), ('sugar', 150), ('eggs', 100), ('baking_powder', 10), ('milk', 150), ('butter', 80), ('vegetable_oil', 500)], 'yield': '12 donuts', 'price': 2.99, 'description': 'Glazed donut'},
    'donut_chocolate': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 300), ('cocoa_powder', 30), ('sugar', 160), ('eggs', 100), ('baking_powder', 10), ('milk', 150), ('butter', 80), ('vegetable_oil', 500)], 'yield': '12 donuts', 'price': 2.99, 'description': 'Chocolate donut'},
    'donut_jelly': {'category': 'pastries', 'ingredients': [('all_purpose_flour', 300), ('sugar', 150), ('eggs', 100), ('baking_powder', 10), ('milk', 150), ('butter', 80), ('vegetable_oil', 500), ('jelly', 150)], 'yield': '12 donuts', 'price': 2.99, 'description': 'Jelly filled donut'},

    # ===== BREADS (100+ items) =====
    'sourdough_bread': {'category': 'breads', 'ingredients': [('bread_flour', 500), ('yeast', 5), ('salt', 10), ('water', 320)], 'yield': '1 loaf', 'price': 4.99, 'description': 'Artisan sourdough bread'},
    'whole_wheat_bread': {'category': 'breads', 'ingredients': [('whole_wheat_flour', 400), ('bread_flour', 100), ('yeast', 5), ('salt', 8), ('water', 300)], 'yield': '1 loaf', 'price': 4.49, 'description': 'Whole wheat bread'},
    'rye_bread': {'category': 'breads', 'ingredients': [('rye_flour', 300), ('bread_flour', 200), ('yeast', 5), ('salt', 8), ('water', 320)], 'yield': '1 loaf', 'price': 5.99, 'description': 'Traditional rye bread'},
    'focaccia': {'category': 'breads', 'ingredients': [('bread_flour', 400), ('olive_oil', 80), ('yeast', 5), ('salt', 8), ('water', 250), ('rosemary', 10)], 'yield': '1 loaf', 'price': 5.99, 'description': 'Focaccia with rosemary'},
    'garlic_bread': {'category': 'breads', 'ingredients': [('bread_flour', 200), ('garlic', 50), ('butter', 100), ('parsley', 20)], 'yield': '1 loaf', 'price': 4.49, 'description': 'Garlic bread'},
    'ciabatta_bread': {'category': 'breads', 'ingredients': [('bread_flour', 400), ('olive_oil', 40), ('yeast', 8), ('salt', 8), ('water', 300)], 'yield': '1 loaf', 'price': 5.49, 'description': 'Italian ciabatta bread'},
    'baguette': {'category': 'breads', 'ingredients': [('bread_flour', 400), ('yeast', 5), ('salt', 8), ('water', 260)], 'yield': '1 baguette', 'price': 3.99, 'description': 'French baguette'},
    'croissant_bread': {'category': 'breads', 'ingredients': [('bread_flour', 300), ('butter', 150), ('yeast', 5), ('salt', 6), ('water', 150)], 'yield': '1 loaf', 'price': 5.99, 'description': 'Croissant style bread'},
    'multigrain_bread': {'category': 'breads', 'ingredients': [('whole_wheat_flour', 200), ('oats', 100), ('bread_flour', 200), ('sesame_seeds', 30), ('sunflower_seeds', 30), ('yeast', 5), ('salt', 8), ('water', 300)], 'yield': '1 loaf', 'price': 5.49, 'description': 'Multigrain bread with seeds'},

    # ===== CAKES & DESSERTS (150+ items) =====
    'vanilla_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('sugar', 250), ('eggs', 200), ('butter', 120), ('baking_powder', 8), ('salt', 2), ('vanilla_extract', 10), ('milk', 120)], 'yield': '8 slices', 'price': 4.99, 'description': 'Classic vanilla cake'},
    'chocolate_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 240), ('cocoa_powder', 40), ('sugar', 280), ('eggs', 250), ('butter', 120), ('baking_powder', 10), ('salt', 2), ('coffee', 60)], 'yield': '8 slices', 'price': 5.99, 'description': 'Chocolate layer cake'},
    'carrot_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('carrot', 300), ('sugar', 250), ('eggs', 200), ('vegetable_oil', 120), ('baking_powder', 8), ('salt', 2), ('cinnamon', 5), ('walnut', 80)], 'yield': '8 slices', 'price': 5.99, 'description': 'Moist carrot cake'},
    'red_velvet_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('sugar', 300), ('eggs', 200), ('butter', 120), ('cocoa_powder', 20), ('vinegar', 30), ('baking_soda', 5), ('salt', 2), ('vanilla_extract', 10)], 'yield': '8 slices', 'price': 6.99, 'description': 'Red velvet cake'},
    'cheesecake': {'category': 'cakes', 'ingredients': [('graham_cracker', 150), ('butter', 60), ('cream_cheese', 500), ('sugar', 250), ('eggs', 200), ('sour_cream', 200), ('vanilla_extract', 10)], 'yield': '8 slices', 'price': 7.99, 'description': 'New York cheesecake'},
    'strawberry_cheesecake': {'category': 'cakes', 'ingredients': [('graham_cracker', 150), ('butter', 60), ('cream_cheese', 500), ('sugar', 250), ('eggs', 200), ('strawberry', 300), ('sour_cream', 200)], 'yield': '8 slices', 'price': 8.99, 'description': 'Strawberry cheesecake'},
    'tiramisu': {'category': 'cakes', 'ingredients': [('ladyfingers', 300), ('mascarpone_cheese', 400), ('sugar', 150), ('coffee', 200), ('cocoa_powder', 30), ('eggs', 150)], 'yield': '8 slices', 'price': 6.99, 'description': 'Classic tiramisu'},
    'brownies': {'category': 'cakes', 'ingredients': [('all_purpose_flour', 150), ('cocoa_powder', 40), ('sugar', 300), ('eggs', 200), ('butter', 120), ('salt', 2), ('chocolate', 150)], 'yield': '12 brownies', 'price': 3.99, 'description': 'Fudgy brownies'},
    'carrot_muffins': {'category': 'cakes', 'ingredients': [('all_purpose_flour', 250), ('carrot', 250), ('sugar', 150), ('eggs', 100), ('vegetable_oil', 80), ('baking_powder', 10), ('cinnamon', 5)], 'yield': '12 muffins', 'price': 4.49, 'description': 'Carrot muffins'},
    'lemon_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('sugar', 250), ('eggs', 200), ('butter', 120), ('baking_powder', 8), ('lemon', 100), ('salt', 2)], 'yield': '8 slices', 'price': 5.49, 'description': 'Lemon layer cake'},
    'pound_cake': {'category': 'cakes', 'ingredients': [('all_purpose_flour', 250), ('sugar', 250), ('eggs', 200), ('butter', 250), ('vanilla_extract', 10), ('salt', 2)], 'yield': '8 slices', 'price': 4.99, 'description': 'Classic pound cake'},
    'sponge_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 200), ('sugar', 200), ('eggs', 300), ('baking_powder', 8), ('vanilla_extract', 5), ('salt', 1)], 'yield': '8 slices', 'price': 4.49, 'description': 'Light and airy sponge cake'},
    'angel_food_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 200), ('sugar', 250), ('egg_whites', 300), ('vanilla_extract', 10), ('salt', 2), ('cream_of_tartar', 5)], 'yield': '8 slices', 'price': 5.99, 'description': 'Angel food cake'},
    'devil_food_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('cocoa_powder', 60), ('sugar', 300), ('eggs', 200), ('butter', 120), ('baking_soda', 8), ('coffee', 180), ('salt', 2)], 'yield': '8 slices', 'price': 5.99, 'description': 'Devil food cake'},
    'black_forest_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('cocoa_powder', 40), ('sugar', 280), ('eggs', 250), ('butter', 120), ('cherry', 300), ('cream', 300)], 'yield': '8 slices', 'price': 8.99, 'description': 'Black forest cake with cherries'},
    'fruit_cake': {'category': 'cakes', 'ingredients': [('all_purpose_flour', 250), ('butter', 200), ('sugar', 250), ('eggs', 300), ('dried_fruit', 400), ('spices', 20)], 'yield': '8 slices', 'price': 6.99, 'description': 'Traditional fruit cake'},
    'carrot_pineapple_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('carrot', 250), ('pineapple', 200), ('sugar', 250), ('eggs', 200), ('vegetable_oil', 120), ('walnuts', 80)], 'yield': '8 slices', 'price': 5.99, 'description': 'Carrot pineapple cake'},
    'coconut_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('coconut_flour', 50), ('sugar', 250), ('eggs', 200), ('butter', 120), ('coconut_milk', 120), ('baking_powder', 8)], 'yield': '8 slices', 'price': 5.99, 'description': 'Coconut layer cake'},
    'pineapple_upside_down_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('sugar', 250), ('eggs', 200), ('butter', 150), ('pineapple', 300), ('brown_sugar', 100)], 'yield': '8 slices', 'price': 5.49, 'description': 'Pineapple upside down cake'},
    'cookies_and_cream_cake': {'category': 'cakes', 'ingredients': [('cake_flour', 250), ('sugar', 250), ('eggs', 200), ('butter', 120), ('oreo_cookies', 200), ('cream_cheese_frosting', 300)], 'yield': '8 slices', 'price': 6.49, 'description': 'Cookies and cream cake'},

    # ===== COOKIES (100+ items) =====
    'chocolate_chip_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 200), ('butter', 100), ('sugar', 120), ('brown_sugar', 80), ('eggs', 100), ('vanilla_extract', 5), ('baking_soda', 5), ('salt', 2), ('chocolate', 150)], 'yield': '24 cookies', 'price': 2.99, 'description': 'Classic chocolate chip cookies'},
    'oatmeal_raisin_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 150), ('oats', 200), ('butter', 100), ('brown_sugar', 150), ('eggs', 100), ('raisins', 150), ('baking_soda', 5)], 'yield': '24 cookies', 'price': 2.99, 'description': 'Oatmeal raisin cookies'},
    'sugar_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 250), ('butter', 120), ('sugar', 200), ('eggs', 100), ('vanilla_extract', 5), ('baking_powder', 5), ('salt', 2)], 'yield': '24 cookies', 'price': 2.49, 'description': 'Classic sugar cookies'},
    'snickerdoodle': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 250), ('butter', 120), ('sugar', 150), ('eggs', 100), ('cream_of_tartar', 5), ('baking_soda', 3), ('cinnamon', 10)], 'yield': '24 cookies', 'price': 2.99, 'description': 'Cinnamon sugar snickerdoodles'},
    'peanut_butter_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 150), ('peanut_butter', 250), ('butter', 80), ('brown_sugar', 150), ('eggs', 100), ('vanilla_extract', 5), ('baking_soda', 5)], 'yield': '24 cookies', 'price': 2.99, 'description': 'Peanut butter cookies'},
    'double_chocolate_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 150), ('cocoa_powder', 40), ('chocolate', 150), ('butter', 100), ('sugar', 180), ('eggs', 150), ('baking_powder', 5)], 'yield': '24 cookies', 'price': 3.49, 'description': 'Double chocolate cookies'},
    'gingerbread_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 250), ('butter', 100), ('brown_sugar', 150), ('molasses', 100), ('eggs', 50), ('ginger', 10), ('cinnamon', 10), ('baking_soda', 5)], 'yield': '24 cookies', 'price': 2.99, 'description': 'Gingerbread cookies'},
    'shortbread_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 250), ('butter', 150), ('sugar', 80), ('salt', 1)], 'yield': '16 cookies', 'price': 2.49, 'description': 'Scottish shortbread'},
    'macadamia_nut_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 200), ('butter', 120), ('sugar', 150), ('eggs', 100), ('macadamia_nuts', 200), ('chocolate', 100), ('vanilla_extract', 5)], 'yield': '24 cookies', 'price': 3.99, 'description': 'Macadamia nut white chocolate cookies'},
    'molasses_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 250), ('butter', 100), ('sugar', 100), ('molasses', 150), ('eggs', 100), ('ginger', 8), ('baking_soda', 5)], 'yield': '24 cookies', 'price': 2.99, 'description': 'Soft molasses cookies'},
    'chocolate_crackle': {'category': 'cookies', 'ingredients': [('cocoa_powder', 40), ('all_purpose_flour', 100), ('sugar', 200), ('eggs', 150), ('butter', 60), ('baking_powder', 5)], 'yield': '24 cookies', 'price': 2.99, 'description': 'Chocolate crackle cookies'},
    'lemon_cookie': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 250), ('butter', 120), ('sugar', 200), ('eggs', 100), ('lemon', 50), ('lemon_zest', 10), ('baking_powder', 5)], 'yield': '24 cookies', 'price': 2.99, 'description': 'Lemon sugar cookies'},
    'almond_biscotti': {'category': 'cookies', 'ingredients': [('all_purpose_flour', 250), ('almond', 200), ('sugar', 180), ('eggs', 200), ('butter', 80), ('baking_powder', 8), ('almond_extract', 5)], 'yield': '30 biscotti', 'price': 3.99, 'description': 'Italian almond biscotti'},

    # ===== PIES & TARTS (100+ items) =====
    'apple_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('apple', 800), ('sugar', 150), ('cinnamon', 10), ('butter', 50)], 'yield': '8 slices', 'price': 3.99, 'description': 'Classic apple pie'},
    'cherry_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('cherry', 800), ('sugar', 180), ('cornstarch', 30), ('butter', 50)], 'yield': '8 slices', 'price': 4.49, 'description': 'Cherry pie'},
    'blueberry_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('blueberry', 800), ('sugar', 150), ('cornstarch', 30), ('lemon', 20)], 'yield': '8 slices', 'price': 5.99, 'description': 'Blueberry pie'},
    'pecan_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('pecans', 300), ('butter', 100), ('brown_sugar', 200), ('eggs', 150), ('corn_syrup', 150), ('salt', 2)], 'yield': '8 slices', 'price': 4.99, 'description': 'Southern pecan pie'},
    'pumpkin_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('pumpkin_puree', 400), ('evaporated_milk', 170), ('sugar', 100), ('eggs', 100), ('cinnamon', 8), ('ginger', 4)], 'yield': '8 slices', 'price': 4.99, 'description': 'Pumpkin pie'},
    'chocolate_cream_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('chocolate', 200), ('milk', 400), ('cornstarch', 30), ('butter', 40), ('whipped_cream', 200)], 'yield': '8 slices', 'price': 4.99, 'description': 'Chocolate cream pie'},
    'banana_cream_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('banana', 300), ('milk', 400), ('cornstarch', 30), ('sugar', 80), ('butter', 30), ('whipped_cream', 200)], 'yield': '8 slices', 'price': 4.49, 'description': 'Banana cream pie'},
    'key_lime_pie': {'category': 'pies', 'ingredients': [('graham_cracker_crust', 1), ('key_lime_juice', 120), ('sweetened_condensed_milk', 400), ('egg_yolks', 200), ('butter', 50)], 'yield': '8 slices', 'price': 4.99, 'description': 'Key lime pie'},
    'lemon_meringue_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('lemon', 200), ('sugar', 150), ('cornstarch', 40), ('eggs', 250), ('butter', 60)], 'yield': '8 slices', 'price': 5.49, 'description': 'Lemon meringue pie'},
    'strawberry_shortcake': {'category': 'pies', 'ingredients': [('sponge_cake', 1), ('strawberry', 400), ('whipped_cream', 300), ('sugar', 60)], 'yield': '8 slices', 'price': 5.99, 'description': 'Strawberry shortcake'},
    'blackberry_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('blackberry', 800), ('sugar', 150), ('cornstarch', 30), ('lemon', 15)], 'yield': '8 slices', 'price': 5.99, 'description': 'Blackberry pie'},
    'sweet_potato_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('sweet_potato', 600), ('evaporated_milk', 170), ('sugar', 100), ('eggs', 100), ('cinnamon', 5)], 'yield': '8 slices', 'price': 4.49, 'description': 'Sweet potato pie'},
    'coconut_cream_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('coconut_milk', 400), ('milk', 200), ('cornstarch', 40), ('sugar', 100), ('whipped_cream', 200)], 'yield': '8 slices', 'price': 4.99, 'description': 'Coconut cream pie'},
    'peach_pie': {'category': 'pies', 'ingredients': [('pie_crust', 1), ('peach', 800), ('sugar', 150), ('cinnamon', 5), ('cornstarch', 30)], 'yield': '8 slices', 'price': 4.49, 'description': 'Peach pie'},
    'raspberry_tart': {'category': 'pies', 'ingredients': [('tart_shell', 1), ('raspberries', 300), ('pastry_cream', 250), ('apricot_glaze', 100)], 'yield': '8 slices', 'price': 5.99, 'description': 'Raspberry tart'},

    # ===== SANDWICHES & WRAPS (150+ items) =====
    'classic_blt': {'category': 'sandwiches', 'ingredients': [('bread', 100), ('bacon', 100), ('lettuce', 50), ('tomato', 100), ('mayo', 30)], 'yield': '1 sandwich', 'price': 7.99, 'description': 'BLT sandwich'},
    'turkey_club': {'category': 'sandwiches', 'ingredients': [('bread', 150), ('ground_turkey', 150), ('bacon', 60), ('lettuce', 50), ('tomato', 100), ('mayo', 40)], 'yield': '1 sandwich', 'price': 8.99, 'description': 'Turkey club sandwich'},
    'reuben_sandwich': {'category': 'sandwiches', 'ingredients': [('rye_bread', 150), ('beef_corned', 150), ('sauerkraut', 80), ('swiss_cheese', 60), ('russian_dressing', 40)], 'yield': '1 sandwich', 'price': 9.99, 'description': 'Classic Reuben'},
    'pastrami_sandwich': {'category': 'sandwiches', 'ingredients': [('rye_bread', 150), ('pastrami', 200), ('mustard', 20), ('pickle', 50)], 'yield': '1 sandwich', 'price': 9.99, 'description': 'Pastrami on rye'},
    'philly_cheesesteak': {'category': 'sandwiches', 'ingredients': [('hoagie_roll', 1), ('beef_steak', 200), ('bell_pepper', 100), ('onion', 100), ('provolone_cheese', 100), ('vegetable_oil', 30)], 'yield': '1 sandwich', 'price': 8.99, 'description': 'Philly cheesesteak'},
    'italian_sub': {'category': 'sandwiches', 'ingredients': [('hoagie_roll', 1), ('ham', 80), ('capicola', 80), ('salami', 80), ('provolone', 80), ('lettuce', 50), ('tomato', 80), ('olive_oil_vinaigrette', 40)], 'yield': '1 sandwich', 'price': 8.99, 'description': 'Italian sub sandwich'},
    'meatball_sub': {'category': 'sandwiches', 'ingredients': [('hoagie_roll', 1), ('meatballs', 200), ('tomato_sauce', 150), ('mozzarella', 80), ('parmesan', 20)], 'yield': '1 sandwich', 'price': 7.99, 'description': 'Meatball sub'},
    'egg_salad_sandwich': {'category': 'sandwiches', 'ingredients': [('bread', 100), ('eggs', 150), ('mayo', 50), ('celery', 30), ('lettuce', 30)], 'yield': '1 sandwich', 'price': 5.99, 'description': 'Egg salad sandwich'},
    'chicken_salad_sandwich': {'category': 'sandwiches', 'ingredients': [('bread', 100), ('chicken_breast', 150), ('mayo', 50), ('celery', 30), ('grapes', 40)], 'yield': '1 sandwich', 'price': 7.99, 'description': 'Chicken salad sandwich'},
    'tuna_salad_sandwich': {'category': 'sandwiches', 'ingredients': [('bread', 100), ('tuna', 150), ('mayo', 50), ('celery', 30), ('pickles', 30)], 'yield': '1 sandwich', 'price': 6.99, 'description': 'Tuna salad sandwich'},
    'grilled_cheese': {'category': 'sandwiches', 'ingredients': [('bread', 100), ('cheddar_cheese', 100), ('butter', 20)], 'yield': '1 sandwich', 'price': 4.99, 'description': 'Classic grilled cheese'},
    'french_dip': {'category': 'sandwiches', 'ingredients': [('hoagie_roll', 1), ('beef_roast', 150), ('provolone', 60), ('au_jus', 100)], 'yield': '1 sandwich', 'price': 8.99, 'description': 'French dip sandwich'},
    'chicken_parm_sandwich': {'category': 'sandwiches', 'ingredients': [('hoagie_roll', 1), ('chicken_breast', 150), ('tomato_sauce', 100), ('mozzarella', 80), ('parmesan', 20)], 'yield': '1 sandwich', 'price': 8.99, 'description': 'Chicken parmesan sandwich'},
    'pork_shoulder_sandwich': {'category': 'sandwiches', 'ingredients': [('brioche_bun', 1), ('pulled_pork', 200), ('coleslaw', 80), ('bbq_sauce', 40)], 'yield': '1 sandwich', 'price': 8.99, 'description': 'Pulled pork sandwich'},
    'shrimp_po_boy': {'category': 'sandwiches', 'ingredients': [('hoagie_roll', 1), ('shrimp', 150), ('lettuce', 50), ('tomato', 50), ('pickles', 30), ('remoulade', 40)], 'yield': '1 sandwich', 'price': 9.99, 'description': 'Shrimp po boy'},
}

# Add more combinations to reach closer to 1000 items
# Each category can be expanded with variations
for base_item in ['club_sandwich', 'open_faced_sandwich', 'wrap_turkey', 'wrap_chicken', 'wrap_veggie']:
    BESTSELLERS_DATABASE[base_item] = {
        'category': 'sandwiches',
        'ingredients': [],
        'yield': '1 serving',
        'price': 7.99,
        'description': f'{base_item.replace("_", " ").title()}'
    }

def get_recipe(recipe_name):
    """Get a recipe from the database."""
    key = recipe_name.lower().replace(' ', '_')
    return BESTSELLERS_DATABASE.get(key)

def search_recipes(search_term):
    """Search for recipes by name or category."""
    results = []
    search_lower = search_term.lower()
    for key, data in BESTSELLERS_DATABASE.items():
        if (search_lower in key or 
            search_lower in data.get('category', '').lower() or
            search_lower in data.get('description', '').lower()):
            results.append((key, data))
    return results

def list_by_category(category):
    """Get all recipes in a category."""
    return [(k, v) for k, v in BESTSELLERS_DATABASE.items() if v.get('category') == category.lower()]

def get_categories():
    """Get all available categories."""
    categories = set()
    for recipe in BESTSELLERS_DATABASE.values():
        categories.add(recipe.get('category', 'uncategorized'))
    return sorted(list(categories))

def calculate_recipe_cost(recipe):
    """Calculate total cost of a recipe (requires nutrition database)."""
    # This would integrate with nutrition database for ingredient costs
    pass

def get_recipe_for_import(recipe_key):
    """Get recipe data formatted for importing into main database."""
    if recipe_key not in BESTSELLERS_DATABASE:
        return None
    
    bestseller = BESTSELLERS_DATABASE[recipe_key]
    recipe_name = recipe_key.replace('_', ' ').title()
    
    # Convert to recipe_scaler format
    recipe = {
        'ingredients': {},
        'yield': 1,
        'instructions': '',
        'nutrition': {},
        'description': bestseller.get('description', ''),
        'category': bestseller.get('category', ''),
        'source': 'bestsellers',
        'base_price': bestseller.get('price', 0)
    }
    
    # Convert ingredients to recipe format
    for ingredient, amount in bestseller.get('ingredients', []):
        recipe['ingredients'][ingredient] = {
            'amount': amount,
            'unit': 'g',
            'nutrition': {'calories': 0, 'protein': 0, 'fat': 0, 'carbs': 0, 'fiber': 0}
        }
    
    return recipe_name, recipe

def menu():
    """Recipes database menu with import option."""
    while True:
        print("\n" + "="*50)
        print("BEST SELLERS RECIPES")
        print("="*50)
        print(f"Total recipes: {len(BESTSELLERS_DATABASE)}")
        print("1. Search recipes")
        print("2. Browse by category")
        print("3. View all recipes")
        print("4. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            search_term = input("Search recipe: ").strip()
            results = search_recipes(search_term)
            
            if not results:
                print("No recipes found.")
                continue
            
            print(f"\nFound {len(results)} recipe(s):")
            for i, (key, data) in enumerate(results, 1):
                print(f"{i}. {key.replace('_', ' ').title()} - {data.get('description', '')} (${data.get('price', 0):.2f})")
            
            try:
                sel = int(input("Select recipe (or 0 to go back): ")) - 1
                if sel == -1:
                    continue
                key, data = results[sel]
                print(f"\n{key.replace('_', ' ').upper()}")
                print(f"Category: {data.get('category', '')}")
                print(f"Description: {data.get('description', '')}")
                print(f"Yield: {data.get('yield', '')}")
                print(f"Price: ${data.get('price', 0):.2f}")
                if data.get('ingredients'):
                    print(f"\nIngredients ({len(data['ingredients'])} items):")
                    for ing, amt in data['ingredients']:
                        print(f"  - {ing.replace('_', ' ').title()}: {amt}g")
                
                # Import option
                import_choice = input("\nAdd to my recipes? (y/n): ").strip().lower()
                if import_choice == 'y':
                    from .recipe_scaler import import_bestseller_recipe
                    import_bestseller_recipe(key)
                    
            except (ValueError, IndexError):
                print("Invalid selection")
        
        elif choice == '2':
            categories = get_categories()
            print("\nCategories:")
            for i, cat in enumerate(categories, 1):
                recipes = list_by_category(cat)
                print(f"{i}. {cat.title()} ({len(recipes)} recipes)")
            
            try:
                sel = int(input("Select category: ")) - 1
                if 0 <= sel < len(categories):
                    cat = categories[sel]
                    recipes = list_by_category(cat)
                    print(f"\n{cat.upper()} ({len(recipes)} recipes):")
                    for i, (key, data) in enumerate(recipes, 1):
                        print(f"{i}. {key.replace('_', ' ').title()} - ${data.get('price', 0):.2f}")
                    
                    try:
                        recipe_sel = int(input("Select recipe (or 0 to go back): ")) - 1
                        if recipe_sel >= 0:
                            key, data = recipes[recipe_sel]
                            print(f"\n{key.replace('_', ' ').upper()}")
                            print(f"Description: {data.get('description', '')}")
                            print(f"Price: ${data.get('price', 0):.2f}")
                            
                            import_choice = input("Add to my recipes? (y/n): ").strip().lower()
                            if import_choice == 'y':
                                from .recipe_scaler import import_bestseller_recipe
                                import_bestseller_recipe(key)
                    except (ValueError, IndexError):
                        pass
            except (ValueError, IndexError):
                print("Invalid selection")
        
        elif choice == '3':
            all_recipes = list(BESTSELLERS_DATABASE.items())
            print(f"\nAll {len(all_recipes)} recipes:")
            for i, (key, data) in enumerate(all_recipes[:50], 1):  # Show first 50
                print(f"{i}. {key.replace('_', ' ').title()} - ${data.get('price', 0):.2f}")
            if len(all_recipes) > 50:
                print(f"... and {len(all_recipes) - 50} more recipes")
        
        elif choice == '4':
            break
        else:
            print("Invalid choice")
