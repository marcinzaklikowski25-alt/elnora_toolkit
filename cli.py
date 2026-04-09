from datetime import datetime
from modules import (
    unit_converter,
    file_exporter,
    ingredient_manager,
    recipe_scaler,
    batch_costing,
    customer_manager,
    employee_manager,
    order_manager,
    nutrition_database,
    schedule_manager,
    utils,
    bestsellers_recipes,
    inventory_manager,
    production_planner,
    analytics_engine,
    supplier_manager,
    waste_tracker,
    quality_control,
    payment_integration,
    loyalty_program,
    marketing_engine,
    backup_restore,
    notifications,
    help_system,
)

def build_menu_items(current_user):
    """Build the main menu items for the current user based on role."""
    role = current_user.get('role', 'employee')
    
    if role in ['admin', 'manager']:
        base_items = [
            ('Recipes', recipe_scaler.menu),
            ('Browse Bestseller Recipes', recipe_scaler.browse_and_import_bestsellers),
            ('Production Planning', production_planner.menu),
            ('Inventory Manager', inventory_manager.menu),
            ('Batch Costing', batch_costing.menu),
            ('Unit Converter', unit_converter.menu),
            ('Orders', order_manager.menu),
            ('Customers', customer_manager.menu),
            ('Employees', lambda: employee_manager.menu(current_user)),
            ('Cleaning & Maintenance', schedule_manager.menu),
            ('Nutrition Database', nutrition_database.menu),
            ('Analytics & Reports', analytics_engine.menu),
            ('Quality Control', quality_control.menu),
            ('Suppliers', supplier_manager.menu),
            ('Waste Tracking', waste_tracker.menu),
            ('Loyalty Program', loyalty_program.menu),
            ('Marketing Tools', marketing_engine.menu),
            ('Payments', payment_integration.menu),
            ('Notifications', notifications.menu),
            ('Backup & Restore', backup_restore.menu),
            ('Help & Documentation', help_system.menu),
        ]
        return base_items

    return [
        ('Recipes', recipe_scaler.menu),
        ('Orders', order_manager.menu),
        ('Customers', customer_manager.menu),
        ('Cleaning & Maintenance', schedule_manager.menu),
        ('Nutrition Database', nutrition_database.menu),
        ('Help & Documentation', help_system.menu),
    ]


def main_menu():
    utils.ensure_directories_and_files()

    current_user = employee_manager.login_prompt()
    if not current_user:
        return

    while True:
        menu_items = build_menu_items(current_user)
        role = current_user.get('role', 'employee')

        print(f"\nELNORA BAKERY OPERATIONS TOOLKIT - Logged in as {current_user.get('full_name')} ({role})")
        print("="*60)
        print(f"💡 Joke of the moment: {utils.get_random_joke()}")
        print("="*60)
        
        # Show alerts if any
        critical_alerts = notifications.get_critical_alerts()
        if critical_alerts:
            print(f"\n🚨 CRITICAL ALERTS ({len(critical_alerts)}):")
            for alert in critical_alerts[:3]:
                print(f"   {alert['message']}")
        
        for index, (label, _) in enumerate(menu_items, start=1):
            print(f"{index}. {label}")
        print(f"{len(menu_items) + 1}. Logout")

        due_tasks = schedule_manager.get_due_tasks()
        if due_tasks:
            print('\n⚠️  Cleaning & Maintenance due today:')
            for task in due_tasks:
                print(f" - {task['schedule_type'].title()} [{task['frequency']}]: {task['task']} (Area: {task['area']})")

        print(f"\nCurrent time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}" )

        choice = input("Select an option: ").strip()
        try:
            choice_index = int(choice) - 1
        except ValueError:
            print("Invalid choice")
            continue

        if choice_index == len(menu_items):
            print("Logging out...")
            current_user = employee_manager.login_prompt()
            if not current_user:
                return
            continue

        if 0 <= choice_index < len(menu_items):
            menu_items[choice_index][1]()
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main_menu()
