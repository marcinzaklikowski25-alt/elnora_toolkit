"""File Exporter Module - Export data to text files."""

import os
from datetime import datetime

def save_to_file(filename, content, folder='exports'):
    """Save content to a text file."""
    os.makedirs(folder, exist_ok=True)
    file_path = os.path.join(folder, filename)
    
    with open(file_path, 'w') as f:
        f.write(content)
    
    print(f"Saved to {file_path}")
    return file_path

def export_recipe(recipe_name, ingredients, instructions):
    """Export recipe to file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"recipe_{recipe_name}_{timestamp}.txt"
    
    content = f"Recipe: {recipe_name}\n"
    content += "=" * 50 + "\n\n"
    content += "Ingredients:\n"
    for ing in ingredients:
        content += f"  - {ing}\n"
    content += f"\nInstructions:\n{instructions}\n"
    
    return save_to_file(filename, content)

def export_costing(name, items, total):
    """Export costing calculation to file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"costing_{name}_{timestamp}.txt"
    
    content = f"Costing Report: {name}\n"
    content += "=" * 50 + "\n"
    content += f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    
    for item, qty, cost in items:
        content += f"{item}: {qty} x ${cost:.2f}\n"
    
    content += f"\nTotal: ${total:.2f}\n"
    
    return save_to_file(filename, content)

def export_order(order_data):
    """Export order to file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"order_{order_data.get('customer', 'unknown')}_{timestamp}.txt"
    
    content = f"Order for {order_data.get('customer', 'N/A')}\n"
    content += "=" * 50 + "\n"
    content += f"Date: {order_data.get('date', 'N/A')}\n\n"
    
    content += "Items:\n"
    for item in order_data.get('items', []):
        content += f"  {item}\n"
    
    content += f"\nTotal: ${order_data.get('total', 0):.2f}\n"
    content += f"Signature: {order_data.get('signature', '_' * 30)}\n"
    
    return save_to_file(filename, content)

def menu():
    """File exporter menu."""
    print("File Exporter - Use from other modules to export data.")
