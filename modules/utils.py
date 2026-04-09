import os
import json
import random

def ensure_directories_and_files():
    """Create necessary directories and data files if they don't exist."""
    directories = ['data', 'exports', 'backups']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    # Initialize data files if they don't exist
    data_files = {
        'data/recipes.json': {},
        'data/ingredients.json': {},
        'data/customers.json': [],
        'data/orders.json': [],
        'data/employees.json': [],
        'data/schedules.json': {
            'cleaning': {
                'daily': [],
                'weekly': [],
                'monthly': [],
                'yearly': []
            },
            'maintenance': {
                'daily': [],
                'weekly': [],
                'monthly': [],
                'yearly': []
            }
        },
        'data/pizzas.json': {},
        'data/dough_recipes.json': {},
        'data/batch_history.json': [],
        'data/jokes.json': [
            "Why did the baker go to therapy? Because he kneaded it.",
            "What do you call a sad loaf of bread? A melancholy.",
            "I donut know what I’d do without you.",
            "Life is what you bake of it.",
            "What do bakeries use to clean? Flour power.",
            "If at first you don’t succeed, bake, bake again.",
            "You can’t have your cake and eat it too, but you can eat your cake and still smile.",
            "What do you call a bakery that only makes bagels? A hole business.",
            "A bread joke? It’s on a roll.",
            "Baking is a piece of cake when you know how.",
            "Don’t loaf around — the oven’s hot.",
            "I’m on a roll. Literally."
        ],        'data/inventory.json': {},
        'data/production_schedule.json': {},
        'data/suppliers.json': {},
        'data/waste_tracking.json': {'waste_incidents': []},
        'data/quality_control.json': {},
        'data/payments.json': {'transactions': []},
        'data/loyalty_program.json': {'members': {}, 'transactions': [], 'redemptions': []},
        'data/marketing_campaigns.json': {'promo_codes': {}, 'campaigns': {}},
        'data/analytics.json': {},
        'data/notifications.json': {'notifications': []},    }
    
    for file_path, default_content in data_files.items():
        if not os.path.exists(file_path):
            with open(file_path, 'w') as f:
                json.dump(default_content, f, indent=4)

def load_json(file_path):
    """Load JSON data from file."""
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            return json.load(f)
    return {} if 'recipes' in file_path or 'ingredients' in file_path else []

def save_json(file_path, data):
    """Save JSON data to file."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)

def format_currency(value):
    """Format value as currency."""
    return f"${value:.2f}"

def format_weight(value, unit='g'):
    """Format weight with unit."""
    return f"{value:.2f} {unit}"


def load_jokes():
    """Load stored jokes from the jokes data file."""
    jokes = load_json('data/jokes.json')
    if isinstance(jokes, list):
        return jokes
    return []


def get_random_joke():
    """Return a random bakery joke or a fallback if none are available."""
    jokes = load_jokes()
    if jokes:
        return random.choice(jokes)
    return "Here's a baked-in joke: life is what you bake of it."
