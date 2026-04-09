"""
Employee Manager Module - Database Version
==========================================

Manage employee accounts, access, and time clock using MySQL database.
This is an updated version of employee_manager.py that uses database queries
instead of JSON file operations.
"""

import hashlib
from datetime import datetime, date
from getpass import getpass
from modules.database import execute_query
from modules.performance import (
    get_employee_by_username, get_employee_by_id, get_all_employees,
    invalidate_employee_cache, monitored_query
)

ROLES = ['admin', 'manager', 'employee']
ACCESS_CONTROL = {
    'admin': [
        'recipes',
        'batch_costing',
        'ingredient_manager',
        'unit_converter',
        'customer_manager',
        'order_manager',
        'nutrition_database',
        'employee_manager',
        'schedule_manager',
        'analytics_engine',
        'production_planner',
        'inventory_manager',
        'supplier_manager',
        'waste_tracker',
        'quality_control',
        'payment_integration',
        'loyalty_program',
        'marketing_engine',
        'notifications',
        'backup_restore',
        'help_system'
    ],
    'manager': [
        'recipes',
        'batch_costing',
        'ingredient_manager',
        'unit_converter',
        'customer_manager',
        'order_manager',
        'nutrition_database',
        'employee_manager',
        'schedule_manager',
        'analytics_engine',
        'production_planner',
        'inventory_manager',
        'supplier_manager',
        'waste_tracker',
        'quality_control',
        'payment_integration',
        'loyalty_program',
        'marketing_engine',
        'notifications',
        'backup_restore',
        'help_system'
    ],
    'employee': [
        'recipes',
        'customer_manager',
        'order_manager',
        'nutrition_database',
        'employee_manager',
        'schedule_manager',
        'help_system'
    ]
}

def hash_password(password):
    """Hash a password using SHA-256."""
    if password is None:
        return None
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def verify_password(stored_hash, password):
    """Verify a plain password against a stored hash."""
    return stored_hash == hash_password(password)

@monitored_query
def find_employee_by_rfid(rfid_tag):
    """Find an employee by RFID tag."""
    query = "SELECT * FROM employees WHERE rfid_tag = %s AND status = 'active'"
    result = execute_query(query, (rfid_tag.strip(),))
    return result[0] if result else None

@monitored_query
def can_access_module(employee, module_name):
    """Check if an employee can access a specific module."""
    if not employee:
        return False

    role = employee.get('role', 'employee')
    if role not in ACCESS_CONTROL:
        return False

    return module_name in ACCESS_CONTROL[role]

@monitored_query
def get_admin_employee():
    """Return the first admin employee if one exists."""
    query = "SELECT * FROM employees WHERE role = 'admin' AND status = 'active' LIMIT 1"
    result = execute_query(query)
    return result[0] if result else None

def initial_admin_setup():
    """Create an initial admin account only if NO admin accounts exist."""
    # Check if any admin account exists
    admin_check = execute_query(
        "SELECT COUNT(*) as admin_count FROM employees WHERE role = 'admin'",
        fetch=False
    )

    if admin_check and admin_check[0]['admin_count'] > 0:
        return

    # Only create default admin/admin if NO admin accounts exist at all
    print("No admin accounts found. Creating default admin account.")
    print("⚠️  SECURITY NOTICE: Change the default password after first login!")

    query = """
        INSERT INTO employees
        (username, full_name, role, status, password_hash, date_added)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    params = (
        'admin',
        'System Administrator',
        'admin',
        'active',
        hash_password('admin'),
        date.today()
    )

    execute_query(query, params, fetch=False)
    invalidate_employee_cache()  # Clear cache after adding admin

    print("Default admin account created: admin/admin")
    print("🔐 IMPORTANT: Please change the default password immediately after login!")

def check_default_admin_security():
    """Check if default admin credentials are still in use and warn."""
    query = """
        SELECT id FROM employees
        WHERE username = 'admin' AND role = 'admin'
        AND password_hash = %s
    """
    result = execute_query(query, (hash_password('admin'),))

    if result:
        print("\n" + "!"*60)
        print("🔐 SECURITY WARNING:")
        print("The default admin/admin account is still active!")
        print("Please change the password immediately for security.")
        print("Go to Employee Management → Change Password to update it.")
        print("!"*60 + "\n")

def login_prompt():
    """Prompt for login before granting access."""
    initial_admin_setup()
    check_default_admin_security()

    print("\nELNORA BAKERY - Employee Login")
    print("--------------------------------")

    attempts = 0
    while True:
        if attempts >= 5:
            print("Too many failed login attempts. Exiting.")
            return None

        identifier = input("Username or RFID (format rfid:TAG): ").strip()
        if not identifier:
            print("Username or RFID is required.")
            attempts += 1
            continue

        if identifier.lower().startswith('rfid:'):
            tag = identifier.split(':', 1)[1].strip()
            employee = find_employee_by_rfid(tag)
            if not employee:
                print("RFID tag not recognized.")
                attempts += 1
                continue

            print(f"Welcome {employee.get('full_name')}!")
            return employee

        username = identifier
        password = getpass("Password: ")
        employee = get_employee_by_username(username)

        if not employee:
            print("User not found.")
            attempts += 1
            continue

        if employee.get('status') != 'active':
            print("Employee account is not active.")
            attempts += 1
            continue

        if verify_password(employee.get('password_hash', ''), password):
            print(f"Welcome {employee.get('full_name')}!")
            return employee

        print("Invalid password.")
        attempts += 1

    return None

def view_employees():
    """View all employee accounts."""
    employees = get_all_employees()
    if not employees:
        print("No employees found.")
        return

    print("\nEmployee List")
    print("-" * 80)
    print("<8")
    for emp in employees:
        rfid = emp.get('rfid_tag', 'N/A') or 'N/A'
        print("<8")
    print("-" * 80)

def add_employee():
    """Add a new employee account."""
    username = input("Username: ").strip()
    if not username:
        print("Username is required.")
        return

    # Check if username already exists
    existing = get_employee_by_username(username)
    if existing:
        print("That username is already taken.")
        return

    full_name = input("Full name: ").strip() or username
    print("Roles: 1. admin  2. manager  3. employee")
    role_choice = input("Role [3]: ").strip() or '3'
    try:
        role = ROLES[int(role_choice) - 1]
    except (ValueError, IndexError):
        role = 'employee'

    email = input("Email (optional): ").strip()
    phone = input("Phone (optional): ").strip()
    rfid_tag = input("RFID tag (optional): ").strip()

    while True:
        password = getpass("Password: ")
        confirm = getpass("Confirm password: ")
        if password == confirm and password:
            break
        print("Passwords do not match or are empty. Please try again.")

    query = """
        INSERT INTO employees
        (username, full_name, role, email, phone, status, password_hash,
         rfid_tag, date_added, total_hours)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    params = (
        username,
        full_name,
        role,
        email,
        phone,
        'active',
        hash_password(password),
        rfid_tag,
        date.today(),
        0.0
    )

    execute_query(query, params, fetch=False)
    invalidate_employee_cache()  # Clear cache after adding employee

    print(f"✓ Added employee: {full_name} ({role})")

def edit_employee():
    """Edit an existing employee account."""
    employees = get_all_employees()
    if not employees:
        print("No employees found.")
        return

    view_employees()
    try:
        emp_id = int(input("Enter employee ID to edit: "))
    except ValueError:
        print("Invalid ID.")
        return

    employee = get_employee_by_id(emp_id)
    if not employee:
        print("Employee not found.")
        return

    print("Press Enter to keep current value.")
    username = input(f"Username [{employee['username']}]: ").strip() or employee['username']
    full_name = input(f"Full name [{employee['full_name']}]: ").strip() or employee['full_name']
    print("Roles: 1. admin  2. manager  3. employee")
    role_choice = input(f"Role [{employee['role']}]: ").strip()
    if role_choice:
        try:
            role = ROLES[int(role_choice) - 1]
        except (ValueError, IndexError):
            print("Invalid role choice. Keeping current role.")
            role = employee['role']
    else:
        role = employee['role']

    email = input(f"Email [{employee.get('email', '')}]: ").strip() or employee.get('email', '')
    phone = input(f"Phone [{employee.get('phone', '')}]: ").strip() or employee.get('phone', '')
    rfid_tag = input(f"RFID tag [{employee.get('rfid_tag', '')}]: ").strip() or employee.get('rfid_tag', '')

    status = input(f"Status (active/inactive) [{employee['status']}]: ").strip().lower()
    if status not in ['active', 'inactive']:
        status = employee['status']

    change_password = input("Change password? (y/n): ").strip().lower()
    password_hash = employee['password_hash']
    if change_password == 'y':
        while True:
            password = getpass("New password: ")
            confirm = getpass("Confirm new password: ")
            if password == confirm and password:
                password_hash = hash_password(password)
                break
            print("Passwords do not match or are empty. Please try again.")

    query = """
        UPDATE employees
        SET username = %s, full_name = %s, role = %s, email = %s, phone = %s,
            rfid_tag = %s, status = %s, password_hash = %s, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """

    params = (
        username, full_name, role, email, phone, rfid_tag,
        status, password_hash, emp_id
    )

    execute_query(query, params, fetch=False)
    invalidate_employee_cache()  # Clear cache after updating employee

    print(f"✓ Updated employee: {full_name}")

def remove_employee():
    """Remove an employee account."""
    employees = get_all_employees()
    if not employees:
        print("No employees found.")
        return

    view_employees()
    try:
        emp_id = int(input("Enter employee ID to remove: "))
    except ValueError:
        print("Invalid ID.")
        return

    employee = get_employee_by_id(emp_id)
    if not employee:
        print("Employee not found.")
        return

    if employee['role'] == 'admin':
        print("Cannot remove an admin account.")
        return

    confirm = input(f"Confirm removal of {employee['full_name']}? (yes/no): ").strip().lower()
    if confirm in ['yes', 'y']:
        query = "DELETE FROM employees WHERE id = %s"
        execute_query(query, (emp_id,), fetch=False)
        invalidate_employee_cache()  # Clear cache after removing employee
        print("Employee removed.")
    else:
        print("Cancelled.")

def search_employees():
    """Search employees by name, username, role, or RFID."""
    query_input = input("Search employees: ").strip()
    if not query_input:
        return

    search_query = """
        SELECT * FROM employees
        WHERE username LIKE %s OR full_name LIKE %s OR role LIKE %s OR rfid_tag LIKE %s
        ORDER BY full_name
    """

    search_param = f"%{query_input}%"
    matches = execute_query(search_query, (search_param, search_param, search_param, search_param))

    if not matches:
        print("No matching employees found.")
        return

    print("\nSearch Results")
    print("-" * 80)
    print("<8")
    for emp in matches:
        rfid = emp.get('rfid_tag', 'N/A') or 'N/A'
        print("<8")

    return matches

@monitored_query
def get_employee_timesheets(employee_id):
    """Get timesheets for a specific employee."""
    query = """
        SELECT * FROM timesheets
        WHERE employee_id = %s
        ORDER BY clock_in DESC
    """
    return execute_query(query, (employee_id,))

def clock_in():
    """Record clock-in time for an employee."""
    identifier = input("Employee username or RFID (rfid:TAGSAMPLE): ").strip()
    employee = None

    if identifier.lower().startswith('rfid:'):
        employee = find_employee_by_rfid(identifier.split(':', 1)[1].strip())
    else:
        employee = get_employee_by_username(identifier)

    if not employee:
        print("Employee not found.")
        return

    if employee.get('status') != 'active':
        print("Employee account is not active.")
        return

    # Check if already clocked in (no clock_out for latest entry)
    last_entry_query = """
        SELECT id FROM timesheets
        WHERE employee_id = %s AND clock_out IS NULL
        ORDER BY clock_in DESC LIMIT 1
    """
    last_entry = execute_query(last_entry_query, (employee['id'],))

    if last_entry:
        print("Employee is already clocked in.")
        return

    note = input("Clock-in note (optional): ").strip()

    query = """
        INSERT INTO timesheets (employee_id, clock_in, note)
        VALUES (%s, %s, %s)
    """

    execute_query(query, (employee['id'], datetime.now(), note), fetch=False)

    print(f"{employee['full_name']} clocked in at {datetime.now().strftime('%Y-%m-%d %I:%M %p')}")

def clock_out():
    """Record clock-out time for an employee."""
    identifier = input("Employee username or RFID (rfid:TAGSAMPLE): ").strip()
    employee = None

    if identifier.lower().startswith('rfid:'):
        employee = find_employee_by_rfid(identifier.split(':', 1)[1].strip())
    else:
        employee = get_employee_by_username(identifier)

    if not employee:
        print("Employee not found.")
        return

    if employee.get('status') != 'active':
        print("Employee account is not active.")
        return

    # Find the latest clock-in entry without clock-out
    last_entry_query = """
        SELECT id, clock_in FROM timesheets
        WHERE employee_id = %s AND clock_out IS NULL
        ORDER BY clock_in DESC LIMIT 1
    """
    last_entry = execute_query(last_entry_query, (employee['id'],))

    if not last_entry:
        print("Employee has not clocked in.")
        return

    entry_id = last_entry[0]['id']
    clock_in_time = last_entry[0]['clock_in']
    clock_out_time = datetime.now()

    # Calculate duration
    duration = clock_out_time - clock_in_time
    duration_hours = round(duration.total_seconds() / 3600, 2)

    # Update the timesheet entry
    update_query = """
        UPDATE timesheets
        SET clock_out = %s, total_hours = %s
        WHERE id = %s
    """
    execute_query(update_query, (clock_out_time, duration_hours, entry_id), fetch=False)

    # Update employee's total hours
    update_employee_query = """
        UPDATE employees
        SET total_hours = total_hours + %s, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """
    execute_query(update_employee_query, (duration_hours, employee['id']), fetch=False)

    invalidate_employee_cache()  # Clear cache after updating hours

    print(f"{employee['full_name']} clocked out at {clock_out_time.strftime('%Y-%m-%d %I:%M %p')}")
    print(f"Session duration: {duration_hours:.2f} hours")

def view_timesheet():
    """View a specific employee's timesheet."""
    identifier = input("Employee username or RFID (rfid:TAGSAMPLE): ").strip()
    employee = None

    if identifier.lower().startswith('rfid:'):
        employee = find_employee_by_rfid(identifier.split(':', 1)[1].strip())
    else:
        employee = get_employee_by_username(identifier)

    if not employee:
        print("Employee not found.")
        return

    timesheets = get_employee_timesheets(employee['id'])

    print(f"\nTimesheet for {employee['full_name']}")
    print("-" * 100)
    print("<12")
    print("-" * 100)

    total_hours = 0
    for entry in timesheets:
        clock_in = entry['clock_in'].strftime('%Y-%m-%d %I:%M %p') if entry['clock_in'] else 'N/A'
        clock_out = entry['clock_out'].strftime('%Y-%m-%d %I:%M %p') if entry['clock_out'] else 'IN PROGRESS'
        hours = f"{entry.get('total_hours', 0):.2f}"
        total_hours += entry.get('total_hours', 0)
        note = entry.get('note', '') or ''
        print("<12")

    print("-" * 100)
    print(f"Total hours: {total_hours:.2f}")

def change_employee_password():
    """Allow admin to change an employee's password."""
    employees = get_all_employees()

    print("\nChange Employee Password")
    print("Available employees:")
    for emp in employees:
        print(f"ID: {emp.get('id')} | Username: {emp.get('username')} | Name: {emp.get('full_name')} | Role: {emp.get('role')}")

    try:
        emp_id = int(input("Enter employee ID to change password: ").strip())
    except ValueError:
        print("Invalid employee ID.")
        return

    employee = get_employee_by_id(emp_id)
    if not employee:
        print("Employee not found.")
        return

    print(f"Changing password for: {employee.get('full_name')} ({employee.get('username')})")

    while True:
        new_password = getpass("Enter new password: ")
        if not new_password:
            print("Password cannot be empty.")
            continue

        confirm_password = getpass("Confirm new password: ")
        if new_password != confirm_password:
            print("Passwords do not match. Please try again.")
            continue

        break

    query = """
        UPDATE employees
        SET password_hash = %s, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """

    execute_query(query, (hash_password(new_password), emp_id), fetch=False)
    invalidate_employee_cache()  # Clear cache after password change

    print("Password changed successfully.")

def menu(current_user=None):
    """Employee manager menu."""
    while True:
        print("\nEmployee Management")
        print("1. View Employees")
        print("2. Add Employee")
        print("3. Edit Employee")
        print("4. Remove Employee")
        print("5. Change Password")
        print("6. Search Employees")
        print("7. Clock In")
        print("8. Clock Out")
        print("9. View Timesheet")
        print("10. Back")

        choice = input("Select: ").strip()
        if choice == '1':
            view_employees()
        elif choice == '2':
            if current_user and current_user.get('role') == 'admin':
                add_employee()
            else:
                print("Only admin may add employees.")
        elif choice == '3':
            if current_user and current_user.get('role') == 'admin':
                edit_employee()
            else:
                print("Only admin may edit employee accounts.")
        elif choice == '4':
            if current_user and current_user.get('role') == 'admin':
                remove_employee()
            else:
                print("Only admin may remove employees.")
        elif choice == '5':
            if current_user and current_user.get('role') == 'admin':
                change_employee_password()
            else:
                print("Only admin may change employee passwords.")
        elif choice == '6':
            search_employees()
        elif choice == '7':
            clock_in()
        elif choice == '8':
            clock_out()
        elif choice == '9':
            view_timesheet()
        elif choice == '10':
            break
        else:
            print("Invalid choice.")