"""
Database Migration Script for Elnora Bakery Toolkit
===================================================

This script migrates all data from JSON files to MySQL database.
Run this after setting up the database schema.
"""

import json
import os
from datetime import datetime, date
from modules.database import execute_query, get_db_connection
from modules.utils import load_json
import sys

def migrate_employees():
    """Migrate employees data from JSON to database."""
    print("🔄 Migrating employees...")

    employees = load_json('data/employees.json')
    if not employees:
        print("⚠️  No employees data to migrate")
        return

    migrated_count = 0
    for emp in employees:
        try:
            # Convert date string to date object
            date_added = emp.get('date_added')
            if isinstance(date_added, str):
                try:
                    date_added = datetime.strptime(date_added, '%Y-%m-%d').date()
                except:
                    date_added = date.today()

            query = """
                INSERT INTO employees
                (id, username, full_name, role, email, phone, status, password_hash,
                 rfid_tag, date_added, total_hours)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                username=username  -- Skip duplicates
            """

            params = (
                emp.get('id'),
                emp.get('username'),
                emp.get('full_name', ''),
                emp.get('role', 'server'),
                emp.get('email', ''),
                emp.get('phone', ''),
                emp.get('status', 'active'),
                emp.get('password_hash', ''),
                emp.get('rfid_tag', ''),
                date_added,
                emp.get('total_hours', 0.0)
            )

            execute_query(query, params, fetch=False)
            migrated_count += 1

        except Exception as e:
            print(f"❌ Failed to migrate employee {emp.get('username')}: {e}")

    print(f"✅ Migrated {migrated_count} employees")

def migrate_customers():
    """Migrate customers data from JSON to database."""
    print("🔄 Migrating customers...")

    customers = load_json('data/customers.json')
    if not customers:
        print("⚠️  No customers data to migrate")
        return

    migrated_count = 0
    for cust in customers:
        try:
            # Convert date strings
            dob = cust.get('date_of_birth')
            if isinstance(dob, str) and dob:
                try:
                    dob = datetime.strptime(dob, '%Y-%m-%d').date()
                except:
                    dob = None

            last_visit = cust.get('last_visit')
            if isinstance(last_visit, str) and last_visit:
                try:
                    last_visit = datetime.strptime(last_visit, '%Y-%m-%d').date()
                except:
                    last_visit = None

            query = """
                INSERT INTO customers
                (first_name, last_name, email, phone, address, city, state, zip_code,
                 date_of_birth, loyalty_points, total_spent, last_visit, preferred_contact,
                 marketing_opt_in)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            params = (
                cust.get('first_name', ''),
                cust.get('last_name', ''),
                cust.get('email'),
                cust.get('phone'),
                cust.get('address', ''),
                cust.get('city', ''),
                cust.get('state', ''),
                cust.get('zip_code', ''),
                dob,
                cust.get('loyalty_points', 0),
                cust.get('total_spent', 0.0),
                last_visit,
                cust.get('preferred_contact', 'email'),
                cust.get('marketing_opt_in', True)
            )

            execute_query(query, params, fetch=False)
            migrated_count += 1

        except Exception as e:
            print(f"❌ Failed to migrate customer {cust.get('first_name')} {cust.get('last_name')}: {e}")

    print(f"✅ Migrated {migrated_count} customers")

def migrate_suppliers():
    """Migrate suppliers data from JSON to database."""
    print("🔄 Migrating suppliers...")

    suppliers = load_json('data/suppliers.json')
    if not suppliers:
        print("⚠️  No suppliers data to migrate")
        return

    migrated_count = 0
    for name, data in suppliers.items():
        try:
            query = """
                INSERT INTO suppliers
                (name, contact_person, email, phone, address, payment_terms,
                 delivery_days, rating, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            params = (
                name,
                data.get('contact_person', ''),
                data.get('email', ''),
                data.get('phone', ''),
                data.get('address', ''),
                data.get('payment_terms', ''),
                data.get('delivery_days', ''),
                data.get('rating', 0.0),
                data.get('status', 'active')
            )

            execute_query(query, params, fetch=False)
            migrated_count += 1

        except Exception as e:
            print(f"❌ Failed to migrate supplier {name}: {e}")

    print(f"✅ Migrated {migrated_count} suppliers")

def migrate_ingredients():
    """Migrate ingredients data from JSON to database."""
    print("🔄 Migrating ingredients...")

    ingredients = load_json('data/ingredients.json')
    if not ingredients:
        print("⚠️  No ingredients data to migrate")
        return

    migrated_count = 0
    for name, data in ingredients.items():
        try:
            # Get supplier ID if supplier exists
            supplier_id = None
            if data.get('supplier'):
                supplier_result = execute_query(
                    "SELECT id FROM suppliers WHERE name = %s",
                    (data['supplier'],)
                )
                if supplier_result:
                    supplier_id = supplier_result[0]['id']

            query = """
                INSERT INTO ingredients
                (name, category, unit, cost_per_unit, supplier_id, minimum_stock,
                 maximum_stock, shelf_life_days, storage_requirements, allergens,
                 nutrition_calories, nutrition_protein, nutrition_fat,
                 nutrition_carbs, nutrition_fiber)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            nutrition = data.get('nutrition', {})

            params = (
                name,
                data.get('category', ''),
                data.get('unit', 'g'),
                data.get('cost_per_unit', 0.0),
                supplier_id,
                data.get('minimum_stock', 0.0),
                data.get('maximum_stock', 0.0),
                data.get('shelf_life_days'),
                data.get('storage_requirements', ''),
                data.get('allergens', ''),
                nutrition.get('calories', 0.0),
                nutrition.get('protein', 0.0),
                nutrition.get('fat', 0.0),
                nutrition.get('carbs', 0.0),
                nutrition.get('fiber', 0.0)
            )

            execute_query(query, params, fetch=False)
            migrated_count += 1

        except Exception as e:
            print(f"❌ Failed to migrate ingredient {name}: {e}")

    print(f"✅ Migrated {migrated_count} ingredients")

def migrate_inventory():
    """Migrate inventory data from JSON to database."""
    print("🔄 Migrating inventory...")

    inventory = load_json('data/inventory.json')
    if not inventory:
        print("⚠️  No inventory data to migrate")
        return

    migrated_count = 0
    for ingredient_name, batches in inventory.items():
        try:
            # Get ingredient ID
            ingredient_result = execute_query(
                "SELECT id FROM ingredients WHERE name = %s",
                (ingredient_name,)
            )
            if not ingredient_result:
                print(f"⚠️  Skipping inventory for unknown ingredient: {ingredient_name}")
                continue

            ingredient_id = ingredient_result[0]['id']

            for batch in batches:
                # Get supplier ID if supplier exists
                supplier_id = None
                if batch.get('supplier'):
                    supplier_result = execute_query(
                        "SELECT id FROM suppliers WHERE name = %s",
                        (batch['supplier'],)
                    )
                    if supplier_result:
                        supplier_id = supplier_result[0]['id']

                # Convert dates
                expiry_date = batch.get('expiry_date')
                if isinstance(expiry_date, str) and expiry_date:
                    try:
                        expiry_date = datetime.strptime(expiry_date, '%Y-%m-%d').date()
                    except:
                        expiry_date = None

                purchase_date = batch.get('purchase_date')
                if isinstance(purchase_date, str) and purchase_date:
                    try:
                        purchase_date = datetime.strptime(purchase_date, '%Y-%m-%d').date()
                    except:
                        purchase_date = None

                query = """
                    INSERT INTO inventory
                    (ingredient_id, quantity, unit, location, batch_number,
                     expiry_date, purchase_date, purchase_price, supplier_id, status)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """

                params = (
                    ingredient_id,
                    batch.get('quantity', 0.0),
                    batch.get('unit', 'g'),
                    batch.get('location', ''),
                    batch.get('batch_number', ''),
                    expiry_date,
                    purchase_date,
                    batch.get('purchase_price', 0.0),
                    supplier_id,
                    batch.get('status', 'available')
                )

                execute_query(query, params, fetch=False)
                migrated_count += 1

        except Exception as e:
            print(f"❌ Failed to migrate inventory for {ingredient_name}: {e}")

    print(f"✅ Migrated {migrated_count} inventory items")

def migrate_recipes():
    """Migrate recipes data from JSON to database."""
    print("🔄 Migrating recipes...")

    recipes = load_json('data/recipes.json')
    if not recipes:
        print("⚠️  No recipes data to migrate")
        return

    migrated_count = 0
    for name, data in recipes.items():
        try:
            query = """
                INSERT INTO recipes
                (name, description, category, yield_quantity, yield_unit,
                 preparation_time, cooking_time, instructions, base_price,
                 source, is_active)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            params = (
                name,
                data.get('description', ''),
                data.get('category', ''),
                data.get('yield', 1),
                'servings',  # Default unit
                data.get('prep_time'),
                data.get('cook_time'),
                data.get('instructions', ''),
                data.get('base_price', 0.0),
                data.get('source', 'manual'),
                True  # Assume active
            )

            recipe_id = execute_query(query, params, fetch=False)

            # Get the inserted recipe ID
            recipe_result = execute_query(
                "SELECT id FROM recipes WHERE name = %s",
                (name,)
            )
            if recipe_result:
                recipe_id = recipe_result[0]['id']

                # Migrate recipe ingredients
                ingredients = data.get('ingredients', {})
                for ingredient_name, ingredient_data in ingredients.items():
                    try:
                        # Get ingredient ID
                        ingredient_result = execute_query(
                            "SELECT id FROM ingredients WHERE name = %s",
                            (ingredient_name,)
                        )
                        if ingredient_result:
                            ingredient_id = ingredient_result[0]['id']

                            ingredient_query = """
                                INSERT INTO recipe_ingredients
                                (recipe_id, ingredient_id, amount, unit)
                                VALUES (%s, %s, %s, %s)
                            """

                            ingredient_params = (
                                recipe_id,
                                ingredient_id,
                                ingredient_data.get('amount', 0.0),
                                ingredient_data.get('unit', 'g')
                            )

                            execute_query(ingredient_query, ingredient_params, fetch=False)

                    except Exception as e:
                        print(f"⚠️  Failed to migrate ingredient {ingredient_name} for recipe {name}: {e}")

            migrated_count += 1

        except Exception as e:
            print(f"❌ Failed to migrate recipe {name}: {e}")

    print(f"✅ Migrated {migrated_count} recipes")

def migrate_orders():
    """Migrate orders data from JSON to database."""
    print("🔄 Migrating orders...")

    orders = load_json('data/orders.json')
    if not orders:
        print("⚠️  No orders data to migrate")
        return

    migrated_count = 0
    for order in orders:
        try:
            # Get customer and employee IDs
            customer_id = None
            if order.get('customer_id'):
                customer_result = execute_query(
                    "SELECT id FROM customers WHERE id = %s",
                    (order['customer_id'],)
                )
                if customer_result:
                    customer_id = customer_result[0]['id']

            employee_id = None
            if order.get('employee_id'):
                employee_result = execute_query(
                    "SELECT id FROM employees WHERE id = %s",
                    (order['employee_id'],)
                )
                if employee_result:
                    employee_id = employee_result[0]['id']

            # Convert dates
            order_date = order.get('order_date')
            if isinstance(order_date, str) and order_date:
                try:
                    order_date = datetime.strptime(order_date, '%Y-%m-%d %H:%M:%S')
                except:
                    order_date = datetime.now()

            query = """
                INSERT INTO orders
                (order_number, customer_id, employee_id, order_type, status,
                 table_number, delivery_address, subtotal, tax_amount,
                 discount_amount, total_amount, order_date, notes)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            params = (
                order.get('order_number', f"ORD-{order.get('id', migrated_count+1):04d}"),
                customer_id,
                employee_id,
                order.get('order_type', 'dine_in'),
                order.get('status', 'completed'),
                order.get('table_number'),
                order.get('delivery_address'),
                order.get('subtotal', 0.0),
                order.get('tax_amount', 0.0),
                order.get('discount_amount', 0.0),
                order.get('total_amount', 0.0),
                order_date,
                order.get('notes', '')
            )

            execute_query(query, params, fetch=False)
            migrated_count += 1

        except Exception as e:
            print(f"❌ Failed to migrate order {order.get('id')}: {e}")

    print(f"✅ Migrated {migrated_count} orders")

def migrate_production_schedule():
    """Migrate production schedule data from JSON to database."""
    print("🔄 Migrating production schedule...")

    schedule = load_json('data/production_schedule.json')
    if not schedule:
        print("⚠️  No production schedule data to migrate")
        return

    migrated_count = 0
    for recipe_name, dates in schedule.items():
        try:
            # Get recipe ID
            recipe_result = execute_query(
                "SELECT id FROM recipes WHERE name = %s",
                (recipe_name,)
            )
            if not recipe_result:
                print(f"⚠️  Skipping schedule for unknown recipe: {recipe_name}")
                continue

            recipe_id = recipe_result[0]['id']

            for date_str, data in dates.items():
                try:
                    schedule_date = datetime.strptime(date_str, '%Y-%m-%d').date()

                    query = """
                        INSERT INTO production_schedule
                        (recipe_id, scheduled_date, quantity, status, notes)
                        VALUES (%s, %s, %s, %s, %s)
                    """

                    params = (
                        recipe_id,
                        schedule_date,
                        data.get('quantity', 1),
                        data.get('status', 'scheduled'),
                        data.get('notes', '')
                    )

                    execute_query(query, params, fetch=False)
                    migrated_count += 1

                except Exception as e:
                    print(f"⚠️  Failed to migrate schedule for {recipe_name} on {date_str}: {e}")

        except Exception as e:
            print(f"❌ Failed to migrate schedule for recipe {recipe_name}: {e}")

    print(f"✅ Migrated {migrated_count} production schedule items")

def migrate_batch_history():
    """Migrate batch history data from JSON to database."""
    print("🔄 Migrating batch history...")

    batches = load_json('data/batch_history.json')
    if not batches:
        print("⚠️  No batch history data to migrate")
        return

    migrated_count = 0
    for batch in batches:
        try:
            # Get recipe ID
            recipe_id = None
            if batch.get('recipe'):
                recipe_result = execute_query(
                    "SELECT id FROM recipes WHERE name = %s",
                    (batch['recipe'],)
                )
                if recipe_result:
                    recipe_id = recipe_result[0]['id']

            # Get employee ID
            produced_by = None
            if batch.get('produced_by'):
                employee_result = execute_query(
                    "SELECT id FROM employees WHERE username = %s",
                    (batch['produced_by'],)
                )
                if employee_result:
                    produced_by = employee_result[0]['id']

            # Convert date
            production_date = batch.get('production_date')
            if isinstance(production_date, str) and production_date:
                try:
                    production_date = datetime.strptime(production_date, '%Y-%m-%d').date()
                except:
                    production_date = date.today()

            query = """
                INSERT INTO batch_history
                (recipe_id, batch_number, production_date, quantity_produced,
                 quantity_wasted, cost_of_ingredients, labor_cost, overhead_cost,
                 total_cost, cost_per_unit, produced_by, quality_rating, notes)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            params = (
                recipe_id,
                batch.get('batch_number'),
                production_date,
                batch.get('quantity_produced', 0),
                batch.get('quantity_wasted', 0),
                batch.get('cost_of_ingredients', 0.0),
                batch.get('labor_cost', 0.0),
                batch.get('overhead_cost', 0.0),
                batch.get('total_cost', 0.0),
                batch.get('cost_per_unit', 0.0),
                produced_by,
                batch.get('quality_rating'),
                batch.get('notes', '')
            )

            execute_query(query, params, fetch=False)
            migrated_count += 1

        except Exception as e:
            print(f"❌ Failed to migrate batch {batch.get('batch_number')}: {e}")

    print(f"✅ Migrated {migrated_count} batch history items")

def migrate_loyalty_program():
    """Migrate loyalty program data from JSON to database."""
    print("🔄 Migrating loyalty program...")

    loyalty = load_json('data/loyalty_program.json')
    if not loyalty:
        print("⚠️  No loyalty program data to migrate")
        return

    # Migrate members
    members = loyalty.get('members', {})
    migrated_members = 0
    for card_number, member_data in members.items():
        try:
            # Get customer ID
            customer_id = None
            if member_data.get('customer_id'):
                customer_result = execute_query(
                    "SELECT id FROM customers WHERE id = %s",
                    (member_data['customer_id'],)
                )
                if customer_result:
                    customer_id = customer_result[0]['id']

            if not customer_id:
                continue  # Skip if no customer found

            query = """
                INSERT INTO loyalty_members
                (customer_id, card_number, points_balance, tier, join_date, status)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            join_date = member_data.get('join_date')
            if isinstance(join_date, str) and join_date:
                try:
                    join_date = datetime.strptime(join_date, '%Y-%m-%d').date()
                except:
                    join_date = date.today()

            params = (
                customer_id,
                card_number,
                member_data.get('points', 0),
                member_data.get('tier', 'bronze'),
                join_date,
                member_data.get('status', 'active')
            )

            execute_query(query, params, fetch=False)
            migrated_members += 1

        except Exception as e:
            print(f"❌ Failed to migrate loyalty member {card_number}: {e}")

    # Migrate transactions
    transactions = loyalty.get('transactions', [])
    migrated_transactions = 0
    for transaction in transactions:
        try:
            # Get member ID
            member_result = execute_query(
                "SELECT id FROM loyalty_members WHERE card_number = %s",
                (transaction.get('card_number'),)
            )
            if not member_result:
                continue

            member_id = member_result[0]['id']

            query = """
                INSERT INTO loyalty_transactions
                (member_id, transaction_type, points, description, transaction_date)
                VALUES (%s, %s, %s, %s, %s)
            """

            transaction_date = transaction.get('date')
            if isinstance(transaction_date, str) and transaction_date:
                try:
                    transaction_date = datetime.strptime(transaction_date, '%Y-%m-%d %H:%M:%S')
                except:
                    transaction_date = datetime.now()

            params = (
                member_id,
                transaction.get('type', 'earn'),
                transaction.get('points', 0),
                transaction.get('description', ''),
                transaction_date
            )

            execute_query(query, params, fetch=False)
            migrated_transactions += 1

        except Exception as e:
            print(f"❌ Failed to migrate loyalty transaction: {e}")

    print(f"✅ Migrated {migrated_members} loyalty members and {migrated_transactions} transactions")

def run_migration():
    """Run the complete migration process."""
    print("🚀 Starting database migration from JSON files to MySQL...")
    print("=" * 60)

    try:
        # Run all migrations
        migrate_employees()
        migrate_customers()
        migrate_suppliers()
        migrate_ingredients()
        migrate_inventory()
        migrate_recipes()
        migrate_orders()
        migrate_production_schedule()
        migrate_batch_history()
        migrate_loyalty_program()

        print("=" * 60)
        print("✅ Database migration completed successfully!")
        print("📝 Note: You can now update your application modules to use database queries instead of JSON files.")

    except Exception as e:
        print(f"❌ Migration failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_migration()