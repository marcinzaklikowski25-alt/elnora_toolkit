"""Employee Manager Module - Manage employee accounts, access, and time clock."""

import json
import os
import hashlib
from datetime import datetime
from getpass import getpass
from .utils import load_json, save_json

EMPLOYEES_FILE = 'data/employees.json'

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

def load_employees():
    """Load employees from file."""
    data = load_json(EMPLOYEES_FILE)
    return data if isinstance(data, list) else []

def save_employees(employees):
    """Save employees to file."""
    save_json(EMPLOYEES_FILE, employees)

def hash_password(password):
    """Hash a password using SHA-256."""
    if password is None:
        return None
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def verify_password(stored_hash, password):
    """Verify a plain password against a stored hash."""
    return stored_hash == hash_password(password)

def get_next_employee_id(employees):
    """Generate the next employee ID."""
    if not employees:
        return 1
    return max(emp.get('id', 0) for emp in employees) + 1

def find_employee_by_username(username):
    """Find an employee record by username."""
    employees = load_employees()
    username = username.strip().lower()
    return next((emp for emp in employees if emp.get('username', '').lower() == username), None)

def find_employee_by_rfid(rfid_tag):
    """Find an employee by RFID tag."""
    employees = load_employees()
    tag = rfid_tag.strip().lower()
    return next((emp for emp in employees if emp.get('rfid_tag', '').lower() == tag), None)

def can_access_module(employee, module_name):
    """Check if an employee can access a specific module."""
    if not employee:
        return False
    
    role = employee.get('role', 'employee')
    if role not in ACCESS_CONTROL:
        return False
    
    return module_name in ACCESS_CONTROL[role]

def get_admin_employee():
    """Return the first admin employee if one exists."""
    employees = load_employees()
    return next((emp for emp in employees if emp.get('role') == 'admin'), None)

def initial_admin_setup():
    """Create an initial admin account only if NO admin accounts exist."""
    employees = load_employees()

    # Check if any admin account exists (not just admin/admin)
    admin_exists = any(emp.get('role') == 'admin' for emp in employees)

    if admin_exists:
        return

    # Only create default admin/admin if NO admin accounts exist at all
    print("No admin accounts found. Creating default admin account.")
    print("⚠️  SECURITY NOTICE: Change the default password after first login!")

    employee = {
        'id': get_next_employee_id(employees),
        'username': 'admin',
        'full_name': 'System Administrator',
        'role': 'admin',
        'email': '',
        'phone': '',
        'status': 'active',
        'password_hash': hash_password('admin'),
        'rfid_tag': '',
        'date_added': datetime.now().strftime('%Y-%m-%d'),
        'total_hours': 0.0,
        'timesheets': []
    }

    employees.append(employee)
    save_employees(employees)
    print("Default admin account created: admin/admin")
    print("🔐 IMPORTANT: Please change the default password immediately after login!")

def check_default_admin_security():
    """Check if default admin credentials are still in use and warn."""
    employees = load_employees()
    
    default_admin = next((
        emp for emp in employees 
        if emp.get('username') == 'admin' and emp.get('role') == 'admin'
    ), None)
    
    if default_admin and verify_password(default_admin.get('password_hash', ''), 'admin'):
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

            if employee.get('status') != 'active':
                print("Employee account is not active.")
                attempts += 1
                continue

            print(f"Welcome {employee.get('full_name')}!")
            return employee

        username = identifier
        password = getpass("Password: ")
        employee = find_employee_by_username(username)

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

def can_access_module(employee, module_name):
    """Check whether an employee can access a module."""
    if not employee:
        return False
    role = employee.get('role', 'employee')
    return module_name in ACCESS_CONTROL.get(role, [])

def view_employees():
    """View all employee accounts."""
    employees = load_employees()
    if not employees:
        print("No employees found.")
        return

    print("\nEmployee List")
    print("-" * 60)
    for emp in employees:
        print(f"ID: {emp['id']} | {emp['full_name']} ({emp['username']}) | Role: {emp['role']} | Status: {emp['status']} | RFID: {emp.get('rfid_tag', 'N/A')}")

    print("-" * 60)

def add_employee():
    """Add a new employee account."""
    employees = load_employees()
    username = input("Username: ").strip()
    if not username:
        print("Username is required.")
        return

    if find_employee_by_username(username):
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
    status = 'active'

    while True:
        password = getpass("Password: ")
        confirm = getpass("Confirm password: ")
        if password == confirm and password:
            break
        print("Passwords do not match or are empty. Please try again.")

    employee = {
        'id': get_next_employee_id(employees),
        'username': username,
        'full_name': full_name,
        'role': role,
        'email': email,
        'phone': phone,
        'status': status,
        'password_hash': hash_password(password),
        'rfid_tag': rfid_tag,
        'date_added': datetime.now().strftime('%Y-%m-%d'),
        'total_hours': 0.0,
        'timesheets': []
    }

    employees.append(employee)
    save_employees(employees)
    print(f"✓ Added employee: {full_name} ({role})")

def edit_employee():
    """Edit an existing employee account."""
    employees = load_employees()
    if not employees:
        print("No employees found.")
        return

    view_employees()
    try:
        emp_id = int(input("Enter employee ID to edit: "))
    except ValueError:
        print("Invalid ID.")
        return

    employee = next((e for e in employees if e['id'] == emp_id), None)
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
            employee['role'] = ROLES[int(role_choice) - 1]
        except (ValueError, IndexError):
            print("Invalid role choice. Keeping current role.")

    employee['username'] = username
    employee['full_name'] = full_name
    employee['email'] = input(f"Email [{employee.get('email', '')}]: ").strip() or employee.get('email', '')
    employee['phone'] = input(f"Phone [{employee.get('phone', '')}]: ").strip() or employee.get('phone', '')
    employee['rfid_tag'] = input(f"RFID tag [{employee.get('rfid_tag', '')}]: ").strip() or employee.get('rfid_tag', '')
    status = input(f"Status (active/inactive) [{employee['status']}]: ").strip().lower()
    if status in ['active', 'inactive']:
        employee['status'] = status

    change_password = input("Change password? (y/n): ").strip().lower()
    if change_password == 'y':
        while True:
            password = getpass("New password: ")
            confirm = getpass("Confirm new password: ")
            if password == confirm and password:
                employee['password_hash'] = hash_password(password)
                break
            print("Passwords do not match or are empty. Please try again.")

    save_employees(employees)
    print(f"✓ Updated employee: {employee['full_name']}")

def remove_employee():
    """Remove an employee account."""
    employees = load_employees()
    if not employees:
        print("No employees found.")
        return

    view_employees()
    try:
        emp_id = int(input("Enter employee ID to remove: "))
    except ValueError:
        print("Invalid ID.")
        return

    employee = next((e for e in employees if e['id'] == emp_id), None)
    if not employee:
        print("Employee not found.")
        return

    if employee['role'] == 'admin':
        print("Cannot remove an admin account.")
        return

    confirm = input(f"Confirm removal of {employee['full_name']}? (yes/no): ").strip().lower()
    if confirm in ['yes', 'y']:
        employees = [e for e in employees if e['id'] != emp_id]
        save_employees(employees)
        print("Employee removed.")
    else:
        print("Cancelled.")

def search_employees():
    """Search employees by name, username, role, or RFID."""
    employees = load_employees()
    if not employees:
        print("No employees found.")
        return

    query = input("Search employees: ").strip().lower()
    matches = []

    for emp in employees:
        if (query in emp.get('full_name', '').lower() or
                query in emp.get('username', '').lower() or
                query in emp.get('role', '').lower() or
                query in emp.get('rfid_tag', '').lower()):
            matches.append(emp)

    if not matches:
        print("No matching employees found.")
        return

    print("\nSearch Results")
    print("-" * 60)
    for emp in matches:
        print(f"ID: {emp['id']} | {emp['full_name']} ({emp['username']}) | Role: {emp['role']} | Status: {emp['status']}")

    return matches

def clock_in():
    """Record clock-in time for an employee."""
    employees = load_employees()
    identifier = input("Employee username or RFID (rfid:TAGSAMPLE): ").strip()
    employee = None

    if identifier.lower().startswith('rfid:'):
        employee = find_employee_by_rfid(identifier.split(':', 1)[1].strip())
    else:
        employee = find_employee_by_username(identifier)

    if not employee:
        print("Employee not found.")
        return

    if employee.get('status') != 'active':
        print("Employee account is not active.")
        return

    last_entry = employee['timesheets'][-1] if employee.get('timesheets') else None
    if last_entry and last_entry.get('clock_in') and not last_entry.get('clock_out'):
        print("Employee is already clocked in.")
        return

    now = datetime.now().isoformat()
    entry = {
        'clock_in': now,
        'clock_out': None,
        'duration_hours': 0.0,
        'date': now[:10],
        'method': 'rfid' if identifier.lower().startswith('rfid:') else 'manual',
        'note': input("Clock-in note (optional): ").strip()
    }
    employee['timesheets'].append(entry)
    save_employees(employees)
    print(f"{employee['full_name']} clocked in at {datetime.fromisoformat(now).strftime('%Y-%m-%d %I:%M %p')}")

def clock_out():
    """Record clock-out time for an employee."""
    employees = load_employees()
    identifier = input("Employee username or RFID (rfid:TAGSAMPLE): ").strip()
    employee = None

    if identifier.lower().startswith('rfid:'):
        employee = find_employee_by_rfid(identifier.split(':', 1)[1].strip())
    else:
        employee = find_employee_by_username(identifier)

    if not employee:
        print("Employee not found.")
        return

    if employee.get('status') != 'active':
        print("Employee account is not active.")
        return

    if not employee.get('timesheets'):
        print("Employee has not clocked in.")
        return

    last_entry = employee['timesheets'][-1]
    if last_entry.get('clock_out'):
        print("Employee is not currently clocked in.")
        return

    now = datetime.now().isoformat()
    last_entry['clock_out'] = now
    check_in = datetime.fromisoformat(last_entry['clock_in'])
    duration = datetime.fromisoformat(now) - check_in
    duration_hours = round(duration.total_seconds() / 3600, 2)
    last_entry['duration_hours'] = duration_hours
    employee['total_hours'] = round(employee.get('total_hours', 0.0) + duration_hours, 2)

    save_employees(employees)
    print(f"{employee['full_name']} clocked out at {datetime.fromisoformat(now).strftime('%Y-%m-%d %I:%M %p')}")
    print(f"Session duration: {duration_hours:.2f} hours")

def view_timesheet():
    """View a specific employee's timesheet."""
    employees = load_employees()
    identifier = input("Employee username or RFID (rfid:TAGSAMPLE): ").strip()
    employee = None

    if identifier.lower().startswith('rfid:'):
        employee = find_employee_by_rfid(identifier.split(':', 1)[1].strip())
    else:
        employee = find_employee_by_username(identifier)

    if not employee:
        print("Employee not found.")
        return

    print(f"\nTimesheet for {employee['full_name']}")
    print("-" * 80)
    for entry in employee.get('timesheets', []):
        clock_in = datetime.fromisoformat(entry['clock_in']).strftime('%Y-%m-%d %I:%M %p') if entry.get('clock_in') else 'N/A'
        clock_out = datetime.fromisoformat(entry['clock_out']).strftime('%Y-%m-%d %I:%M %p') if entry.get('clock_out') else 'IN PROGRESS'
        print(f"Date: {entry.get('date')} | In: {clock_in} | Out: {clock_out} | Hours: {entry.get('duration_hours', 0):.2f} | Method: {entry.get('method')} | Note: {entry.get('note', '')}")

    print(f"Total hours: {employee.get('total_hours', 0.0):.2f}")

def change_employee_password():
    """Allow admin to change an employee's password."""
    employees = load_employees()
    
    print("\nChange Employee Password")
    print("Available employees:")
    for emp in employees:
        print(f"ID: {emp.get('id')} | Username: {emp.get('username')} | Name: {emp.get('full_name')} | Role: {emp.get('role')}")
    
    try:
        emp_id = int(input("Enter employee ID to change password: ").strip())
    except ValueError:
        print("Invalid employee ID.")
        return
    
    employee = next((emp for emp in employees if emp.get('id') == emp_id), None)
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
    
    employee['password_hash'] = hash_password(new_password)
    save_employees(employees)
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
            print("Invalid choice")
