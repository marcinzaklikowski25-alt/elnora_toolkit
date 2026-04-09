"""
ELNORA BAKERY OPERATIONS TOOLKIT - GUI VERSION
Professional Graphical User Interface for Bakery Management
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog, simpledialog
import json
from datetime import datetime, timedelta
from modules import (
    order_manager,
    customer_manager,
    recipe_scaler,
    ingredient_manager,
    unit_converter,
    batch_costing,
    nutrition_database,
    employee_manager,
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

class BakeryGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ELNORA BAKERY - Operations Toolkit")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')

        self.current_user = None
        self.current_orders = []
        self.current_customers = []
        self.current_recipes = []
        self.current_employees = []
        self.current_schedules = {}
        self.nav_button_refs = []

        utils.ensure_directories_and_files()
        self.load_data()

        # Create main container
        self.main_container = ttk.Frame(self.root)
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Create header and navigation
        self.create_header()
        self.create_navigation()

        # Create content area
        self.content_frame = ttk.Frame(self.main_container)
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        self.update_clock()

        # Show login screen first
        self.show_login()

    def load_data(self):
        """Load current data from modules."""
        try:
            self.current_orders = order_manager.load_orders()
            self.current_customers = customer_manager.load_customers()
            self.current_recipes = recipe_scaler.load_recipes()
            self.current_schedules = schedule_manager.load_schedules()
        except Exception as e:
            messagebox.showerror("Data Load Error", f"Error loading data: {str(e)}")

    def create_header(self):
        """Create the application header."""
        header_frame = ttk.Frame(self.main_container, style='Header.TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 10))

        # Title
        title_label = ttk.Label(
            header_frame,
            text="🏪 ELNORA BAKERY GUI",
            font=('Arial', 24, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(side=tk.LEFT, padx=20)

        # Subtitle
        subtitle_label = ttk.Label(
            header_frame,
            text="Professional Operations Toolkit",
            font=('Arial', 12),
            foreground='#666'
        )
        subtitle_label.pack(side=tk.LEFT, padx=(0, 20))

        # Current user label
        self.user_info_label = ttk.Label(
            header_frame,
            text="Not logged in",
            font=('Arial', 10),
            foreground='#666'
        )
        self.user_info_label.pack(side=tk.RIGHT, padx=20)

        # Status bar
        self.status_label = ttk.Label(
            header_frame,
            text=f"Orders: {len(self.current_orders)} | Customers: {len(self.current_customers)} | Recipes: {len(self.current_recipes)}",
            font=('Arial', 10),
            foreground='#666'
        )
        self.status_label.pack(side=tk.RIGHT, padx=20)

        self.clock_label = ttk.Label(
            header_frame,
            text=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            font=('Arial', 10),
            foreground='#666'
        )
        self.clock_label.pack(side=tk.RIGHT, padx=20)

    def update_clock(self):
        """Update the clock display."""
        if hasattr(self, 'clock_label'):
            self.clock_label.config(text=datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
            self.root.after(1000, self.update_clock)  # Update every second

    def clear_content(self):
        """Clear the content area."""
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def create_navigation(self):
        """Create the navigation sidebar."""
        self.nav_frame = ttk.Frame(self.main_container, width=220, style='Nav.TFrame')
        self.nav_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self.nav_frame.pack_propagate(False)

        nav_title = ttk.Label(
            self.nav_frame,
            text="📋 MENU",
            font=('Arial', 14, 'bold'),
            foreground='#8B4513'
        )
        nav_title.pack(pady=20)

        self.nav_buttons_data = [
            ("🏠 Dashboard", self.show_dashboard, None),
            ("📝 Orders", self.show_orders, 'order_manager'),
            ("👥 Customers", self.show_customers, 'customer_manager'),
            ("🍞 Recipes", self.show_recipes, 'recipes'),
            ("⭐ Browse Bestsellers", self.show_bestsellers, 'recipes'),
            ("📦 Ingredients", self.show_ingredients, 'ingredient_manager'),
            ("⚖️ Unit Converter", self.show_converter, 'unit_converter'),
            ("📊 Batch Costing", self.show_batch_costing, 'batch_costing'),
            ("👤 Employees", self.show_employees, 'employee_manager'),
            ("� Cleaning & Maintenance", self.show_schedule, 'schedule_manager'),
            ("�🥗 Nutrition", self.show_nutrition, 'nutrition_database'),
            ("📈 Reports", self.show_reports, None),
            ("📈 Analytics & Reports", self.show_analytics, 'analytics_engine'),
            ("🏭 Production Planning", self.show_production, 'production_planner'),
            ("📦 Inventory Manager", self.show_inventory, 'inventory_manager'),
            ("🏪 Suppliers", self.show_suppliers, 'supplier_manager'),
            ("♻️ Waste Tracking", self.show_waste, 'waste_tracker'),
            ("✅ Quality Control", self.show_quality, 'quality_control'),
            ("💳 Payments", self.show_payments, 'payment_integration'),
            ("🎁 Loyalty Program", self.show_loyalty, 'loyalty_program'),
            ("📢 Marketing Tools", self.show_marketing, 'marketing_engine'),
            ("🔔 Notifications", self.show_notifications, 'notifications'),
            ("💾 Backup & Restore", self.show_backup, 'backup_restore'),
            ("🌐 Remote Access Setup", self.show_remote_setup, None),
            ("❓ Help & Documentation", self.show_help, 'help_system'),
            ("⚙️ Settings", self.show_settings, None)
        ]

        self.build_navigation_buttons()

        footer_label = ttk.Label(
            self.nav_frame,
            text=f"v2.0 - {datetime.now().strftime('%m/%d/%Y')}",
            font=('Arial', 8),
            foreground='#999'
        )
        footer_label.pack(side=tk.BOTTOM, pady=20)

    def build_navigation_buttons(self):
        for btn in self.nav_button_refs:
            btn.destroy()
        self.nav_button_refs = []

        for text, command, module_name in self.nav_buttons_data:
            btn = ttk.Button(
                self.nav_frame,
                text=text,
                command=command,
                style='Nav.TButton',
                width=20
            )
            if self.current_user is None or (module_name and not employee_manager.can_access_module(self.current_user, module_name)):
                btn.state(['disabled'])
            btn.pack(pady=2, padx=10)
            self.nav_button_refs.append(btn)

    def refresh_navigation(self):
        self.build_navigation_buttons()

    def ensure_admin_account(self):
        employees = employee_manager.load_employees()
        if not employees:
            self.show_admin_setup()

    def show_admin_setup(self):
        setup_window = tk.Toplevel(self.root)
        setup_window.title("Initial Admin Setup")
        setup_window.geometry("420x340")
        setup_window.transient(self.root)
        setup_window.grab_set()
        setup_window.protocol("WM_DELETE_WINDOW", self.root.destroy)

        main_frame = ttk.Frame(setup_window, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            main_frame,
            text="Create Administrator Account",
            font=('Arial', 14, 'bold'),
            foreground='#8B4513'
        ).pack(pady=(0, 10))

        ttk.Label(main_frame, text="Username:").pack(anchor='w', pady=(10, 0))
        self.admin_username_var = tk.StringVar(value='admin')
        ttk.Entry(main_frame, textvariable=self.admin_username_var, width=40).pack(pady=5)

        ttk.Label(main_frame, text="Full Name:").pack(anchor='w', pady=(10, 0))
        self.admin_full_name_var = tk.StringVar(value='Administrator')
        ttk.Entry(main_frame, textvariable=self.admin_full_name_var, width=40).pack(pady=5)

        ttk.Label(main_frame, text="Password:").pack(anchor='w', pady=(10, 0))
        self.admin_password_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.admin_password_var, width=40, show='*').pack(pady=5)

        ttk.Label(main_frame, text="Confirm Password:").pack(anchor='w', pady=(10, 0))
        self.admin_confirm_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.admin_confirm_var, width=40, show='*').pack(pady=5)

        def create_admin_account():
            username = self.admin_username_var.get().strip()
            full_name = self.admin_full_name_var.get().strip() or username
            password = self.admin_password_var.get()
            confirm = self.admin_confirm_var.get()

            if not username:
                messagebox.showerror("Error", "Username is required.")
                return
            if not password:
                messagebox.showerror("Error", "Password is required.")
                return
            if password != confirm:
                messagebox.showerror("Error", "Passwords do not match.")
                return

            employee = {
                'id': 1,
                'username': username,
                'full_name': full_name,
                'role': 'admin',
                'email': '',
                'phone': '',
                'status': 'active',
                'password_hash': employee_manager.hash_password(password),
                'rfid_tag': '',
                'date_added': datetime.now().strftime('%Y-%m-%d'),
                'total_hours': 0.0,
                'timesheets': []
            }
            employee_manager.save_employees([employee])
            messagebox.showinfo("Admin Created", "Administrator account created successfully.")
            setup_window.destroy()

        ttk.Button(main_frame, text="Create Admin Account", command=create_admin_account).pack(pady=20)

    def show_login(self):
        self.ensure_admin_account()

        self.login_window = tk.Toplevel(self.root)
        self.login_window.title("Employee Login")
        self.login_window.geometry("420x280")
        self.login_window.transient(self.root)
        self.login_window.grab_set()
        self.login_window.protocol("WM_DELETE_WINDOW", self.root.destroy)

        login_frame = ttk.Frame(self.login_window, padding=20)
        login_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            login_frame,
            text="Employee Login",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        ).pack(pady=(0, 10))

        ttk.Label(login_frame, text="Username or RFID (rfid:TAG):").pack(anchor='w', pady=(10, 0))
        self.login_identifier_var = tk.StringVar()
        ttk.Entry(login_frame, textvariable=self.login_identifier_var, width=40).pack(pady=5)

        ttk.Label(login_frame, text="Password (leave blank for RFID):").pack(anchor='w', pady=(10, 0))
        self.login_password_var = tk.StringVar()
        ttk.Entry(login_frame, textvariable=self.login_password_var, width=40, show='*').pack(pady=5)

        self.login_message = ttk.Label(login_frame, text="", foreground='red')
        self.login_message.pack(pady=(5, 0))

        ttk.Button(login_frame, text="Login", command=self.attempt_login).pack(pady=(15, 5), fill=tk.X)
        ttk.Button(login_frame, text="Quit", command=self.root.destroy).pack(fill=tk.X)

        self.login_window.wait_window()

    def attempt_login(self):
        identifier = self.login_identifier_var.get().strip()
        password = self.login_password_var.get()

        if not identifier:
            self.login_message.config(text="Please enter username or RFID.")
            return

        if identifier.lower().startswith('rfid:'):
            tag = identifier.split(':', 1)[1].strip()
            employee = employee_manager.find_employee_by_rfid(tag)
            if not employee:
                self.login_message.config(text="RFID tag not recognized.")
                return
        else:
            employee = employee_manager.find_employee_by_username(identifier)
            if not employee:
                self.login_message.config(text="Username not found.")
                return
            if not employee_manager.verify_password(employee.get('password_hash', ''), password):
                self.login_message.config(text="Invalid password.")
                return

        if employee.get('status') != 'active':
            self.login_message.config(text="Employee account is not active.")
            return

        self.current_user = employee
        self.update_user_info_label()
        self.refresh_navigation()
        self.load_data()
        self.update_status_bar()
        self.login_window.destroy()
        self.show_dashboard()

    def update_user_info_label(self):
        if self.current_user:
            self.user_info_label.config(
                text=f"Logged in as {self.current_user.get('full_name', 'Unknown')} ({self.current_user.get('role', '').title()})"
            )
        else:
            self.user_info_label.config(text="Not logged in")

    def get_selected_employee(self):
        if not hasattr(self, 'employee_tree'):
            return None
        selection = self.employee_tree.selection()
        if not selection:
            return None
        item = self.employee_tree.item(selection[0])
        try:
            employee_id = int(item['values'][0])
        except (ValueError, TypeError):
            return None

        employees = employee_manager.load_employees()
        return next((emp for emp in employees if emp.get('id') == employee_id), None)

    def refresh_employee_table(self, *_):
        if not hasattr(self, 'employee_tree'):
            return

        employees = employee_manager.load_employees()
        self.current_employees = employees
        query = self.search_var.get().strip().lower() if hasattr(self, 'search_var') else ''

        for item in self.employee_tree.get_children():
            self.employee_tree.delete(item)

        for emp in employees:
            if query and query not in (
                str(emp.get('id', '')).lower(),
                emp.get('username', '').lower(),
                emp.get('full_name', '').lower(),
                emp.get('role', '').lower(),
                emp.get('status', '').lower(),
                emp.get('rfid_tag', '').lower()
            ):
                continue

            self.employee_tree.insert('', tk.END, values=(
                emp.get('id', ''),
                emp.get('username', ''),
                emp.get('full_name', ''),
                emp.get('role', ''),
                emp.get('status', ''),
                emp.get('rfid_tag', ''),
                f"{emp.get('total_hours', 0.0):.2f}"
            ))

        self.update_employee_buttons_state()

    def update_employee_buttons_state(self, *_):
        selected = self.get_selected_employee()
        role = self.current_user.get('role', '') if self.current_user else ''
        is_admin = role == 'admin'
        can_manage = is_admin

        if hasattr(self, 'emp_add_button'):
            self.emp_add_button.state(['!disabled'] if can_manage else ['disabled'])
        if hasattr(self, 'emp_edit_button'):
            self.emp_edit_button.state(['!disabled'] if can_manage and selected else ['disabled'])
        if hasattr(self, 'emp_remove_button'):
            self.emp_remove_button.state(['!disabled'] if can_manage and selected else ['disabled'])

        can_clock = bool(selected and (is_admin or role == 'manager' or selected.get('id') == self.current_user.get('id')))
        if hasattr(self, 'emp_clock_in_button'):
            self.emp_clock_in_button.state(['!disabled'] if can_clock else ['disabled'])
        if hasattr(self, 'emp_clock_out_button'):
            self.emp_clock_out_button.state(['!disabled'] if can_clock else ['disabled'])

        can_view_timesheet = bool(selected and (is_admin or role == 'manager' or selected.get('id') == self.current_user.get('id')))
        if hasattr(self, 'emp_timesheet_button'):
            self.emp_timesheet_button.state(['!disabled'] if can_view_timesheet else ['disabled'])

    def add_employee_dialog(self):
        if self.current_user.get('role') != 'admin':
            messagebox.showwarning("Permission Denied", "Only admin users can add employees.")
            return

        form = tk.Toplevel(self.root)
        form.title("Add New Employee")
        form.geometry("420x520")
        form.transient(self.root)
        form.grab_set()

        frame = ttk.Frame(form, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Add New Employee", font=('Arial', 14, 'bold'), foreground='#8B4513').pack(pady=(0, 10))

        labels = [
            ('Username:', 'username'),
            ('Full Name:', 'full_name'),
            ('Role:', 'role'),
            ('Email:', 'email'),
            ('Phone:', 'phone'),
            ('RFID Tag:', 'rfid_tag'),
            ('Status:', 'status'),
            ('Password:', 'password'),
            ('Confirm Password:', 'confirm')
        ]

        vars_map = {}
        for label_text, key in labels:
            ttk.Label(frame, text=label_text).pack(anchor='w', pady=(8, 2))
            vars_map[key] = tk.StringVar()
            if key == 'role':
                combo = ttk.Combobox(frame, textvariable=vars_map[key], values=['admin', 'manager', 'employee'], state='readonly')
                combo.pack(fill=tk.X)
                combo.current(2)
            elif key == 'status':
                combo = ttk.Combobox(frame, textvariable=vars_map[key], values=['active', 'inactive'], state='readonly')
                combo.pack(fill=tk.X)
                combo.current(0)
            else:
                show_char = '*' if key in ['password', 'confirm'] else None
                ttk.Entry(frame, textvariable=vars_map[key], width=40, show=show_char).pack(fill=tk.X)

        def save_new_employee():
            username = vars_map['username'].get().strip()
            full_name = vars_map['full_name'].get().strip() or username
            role = vars_map['role'].get() or 'employee'
            email = vars_map['email'].get().strip()
            phone = vars_map['phone'].get().strip()
            rfid_tag = vars_map['rfid_tag'].get().strip()
            status = vars_map['status'].get() or 'active'
            password = vars_map['password'].get()
            confirm = vars_map['confirm'].get()

            if not username or not password:
                messagebox.showerror("Validation Error", "Username and password are required.")
                return
            if password != confirm:
                messagebox.showerror("Validation Error", "Passwords do not match.")
                return
            if employee_manager.find_employee_by_username(username):
                messagebox.showerror("Validation Error", "Username already exists.")
                return

            employees = employee_manager.load_employees()
            new_employee = {
                'id': employee_manager.get_next_employee_id(employees),
                'username': username,
                'full_name': full_name,
                'role': role,
                'email': email,
                'phone': phone,
                'status': status,
                'password_hash': employee_manager.hash_password(password),
                'rfid_tag': rfid_tag,
                'date_added': datetime.now().strftime('%Y-%m-%d'),
                'total_hours': 0.0,
                'timesheets': []
            }
            employees.append(new_employee)
            employee_manager.save_employees(employees)
            messagebox.showinfo("Success", f"Added employee: {full_name}")
            self.refresh_employee_table()
            form.destroy()

        ttk.Button(frame, text="Save Employee", command=save_new_employee).pack(pady=15)

    def edit_employee_dialog(self):
        selected = self.get_selected_employee()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select an employee to edit.")
            return
        if self.current_user.get('role') != 'admin':
            messagebox.showwarning("Permission Denied", "Only admin users can edit employee accounts.")
            return

        form = tk.Toplevel(self.root)
        form.title("Edit Employee")
        form.geometry("420x560")
        form.transient(self.root)
        form.grab_set()

        frame = ttk.Frame(form, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Edit Employee", font=('Arial', 14, 'bold'), foreground='#8B4513').pack(pady=(0, 10))

        labels = [
            ('Username:', 'username'),
            ('Full Name:', 'full_name'),
            ('Role:', 'role'),
            ('Email:', 'email'),
            ('Phone:', 'phone'),
            ('RFID Tag:', 'rfid_tag'),
            ('Status:', 'status'),
            ('New Password:', 'password'),
            ('Confirm New Password:', 'confirm')
        ]

        vars_map = {}
        for label_text, key in labels:
            ttk.Label(frame, text=label_text).pack(anchor='w', pady=(8, 2))
            vars_map[key] = tk.StringVar()
            if key == 'role':
                combo = ttk.Combobox(frame, textvariable=vars_map[key], values=['admin', 'manager', 'employee'], state='readonly')
                combo.pack(fill=tk.X)
                combo.set(selected.get('role', 'employee'))
            elif key == 'status':
                combo = ttk.Combobox(frame, textvariable=vars_map[key], values=['active', 'inactive'], state='readonly')
                combo.pack(fill=tk.X)
                combo.set(selected.get('status', 'active'))
            else:
                show_char = '*' if key in ['password', 'confirm'] else None
                entry = ttk.Entry(frame, textvariable=vars_map[key], width=40, show=show_char)
                entry.pack(fill=tk.X)
                if key in ['username', 'full_name', 'email', 'phone', 'rfid_tag']:
                    vars_map[key].set(selected.get(key, ''))

        def save_employee_changes():
            username = vars_map['username'].get().strip()
            full_name = vars_map['full_name'].get().strip() or username
            role = vars_map['role'].get() or selected.get('role', 'employee')
            email = vars_map['email'].get().strip()
            phone = vars_map['phone'].get().strip()
            rfid_tag = vars_map['rfid_tag'].get().strip()
            status = vars_map['status'].get() or selected.get('status', 'active')
            password = vars_map['password'].get()
            confirm = vars_map['confirm'].get()

            if not username:
                messagebox.showerror("Validation Error", "Username is required.")
                return
            if password and password != confirm:
                messagebox.showerror("Validation Error", "New passwords do not match.")
                return
            if username != selected.get('username') and employee_manager.find_employee_by_username(username):
                messagebox.showerror("Validation Error", "Username already exists.")
                return

            employees = employee_manager.load_employees()
            for emp in employees:
                if emp.get('id') == selected.get('id'):
                    emp['username'] = username
                    emp['full_name'] = full_name
                    emp['role'] = role
                    emp['email'] = email
                    emp['phone'] = phone
                    emp['rfid_tag'] = rfid_tag
                    emp['status'] = status
                    if password:
                        emp['password_hash'] = employee_manager.hash_password(password)
                    break

            employee_manager.save_employees(employees)
            messagebox.showinfo("Success", f"Updated employee: {full_name}")
            self.refresh_employee_table()
            form.destroy()

        ttk.Button(frame, text="Save Changes", command=save_employee_changes).pack(pady=15)

    def remove_employee(self):
        selected = self.get_selected_employee()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select an employee to remove.")
            return
        if self.current_user.get('role') != 'admin':
            messagebox.showwarning("Permission Denied", "Only admin users can remove employee accounts.")
            return
        if selected.get('role') == 'admin':
            messagebox.showerror("Action Denied", "Cannot remove an admin account.")
            return

        confirm = messagebox.askyesno("Confirm Removal", f"Remove employee {selected.get('full_name')}?")
        if not confirm:
            return

        employees = employee_manager.load_employees()
        employees = [emp for emp in employees if emp.get('id') != selected.get('id')]
        employee_manager.save_employees(employees)
        messagebox.showinfo("Removed", f"Employee {selected.get('full_name')} removed.")
        self.refresh_employee_table()

    def clock_employee(self, action):
        selected = self.get_selected_employee()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select an employee.")
            return
        role = self.current_user.get('role', '')
        if role not in ['admin', 'manager'] and selected.get('id') != self.current_user.get('id'):
            messagebox.showwarning("Permission Denied", "You can only clock yourself in or out.")
            return
        if selected.get('status') != 'active':
            messagebox.showerror("Inactive Employee", "Employee account is not active.")
            return

        employees = employee_manager.load_employees()
        employee = next((emp for emp in employees if emp.get('id') == selected.get('id')), None)
        if not employee:
            messagebox.showerror("Error", "Selected employee no longer exists.")
            return

        if action == 'in':
            last_entry = employee.get('timesheets', [])[-1] if employee.get('timesheets') else None
            if last_entry and last_entry.get('clock_in') and not last_entry.get('clock_out'):
                messagebox.showinfo("Already Clocked In", "This employee is already clocked in.")
                return
            entry = {
                'clock_in': datetime.now().isoformat(),
                'clock_out': None,
                'duration_hours': 0.0,
                'date': datetime.now().strftime('%Y-%m-%d'),
                'method': 'manual',
                'note': ''
            }
            employee.setdefault('timesheets', []).append(entry)
            employee_manager.save_employees(employees)
            messagebox.showinfo("Clock In", f"{employee.get('full_name')} clocked in successfully.")
        else:
            if not employee.get('timesheets'):
                messagebox.showinfo("Not Clocked In", "No active clock-in found for this employee.")
                return
            last_entry = employee['timesheets'][-1]
            if last_entry.get('clock_out'):
                messagebox.showinfo("Already Clocked Out", "This employee is not currently clocked in.")
                return
            now = datetime.now().isoformat()
            last_entry['clock_out'] = now
            start = datetime.fromisoformat(last_entry['clock_in'])
            duration = datetime.fromisoformat(now) - start
            last_entry['duration_hours'] = round(duration.total_seconds() / 3600, 2)
            employee['total_hours'] = round(employee.get('total_hours', 0.0) + last_entry['duration_hours'], 2)
            employee_manager.save_employees(employees)
            messagebox.showinfo("Clock Out", f"{employee.get('full_name')} clocked out successfully. Duration: {last_entry['duration_hours']:.2f} hours")

        self.refresh_employee_table()

    def view_selected_timesheet(self):
        selected = self.get_selected_employee()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select an employee to view timesheet.")
            return
        role = self.current_user.get('role', '')
        if role not in ['admin', 'manager'] and selected.get('id') != self.current_user.get('id'):
            messagebox.showwarning("Permission Denied", "You can only view your own timesheet.")
            return

        self.show_timesheet_dialog(selected)

    def show_timesheet_dialog(self, employee):
        timesheet_window = tk.Toplevel(self.root)
        timesheet_window.title(f"Timesheet - {employee.get('full_name')}")
        timesheet_window.geometry("780x420")
        timesheet_window.transient(self.root)
        timesheet_window.grab_set()

        frame = ttk.Frame(timesheet_window, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text=f"Timesheet for {employee.get('full_name')}", font=('Arial', 14, 'bold'), foreground='#8B4513').pack(pady=(0, 10))

        columns = ('Date', 'Clock In', 'Clock Out', 'Hours', 'Method', 'Note')
        tree = ttk.Treeview(frame, columns=columns, show='headings', height=14)
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120 if col not in ['Note'] else 220)

        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        for entry in employee.get('timesheets', []):
            clock_in = datetime.fromisoformat(entry['clock_in']).strftime('%Y-%m-%d %I:%M %p') if entry.get('clock_in') else 'N/A'
            clock_out = datetime.fromisoformat(entry['clock_out']).strftime('%Y-%m-%d %I:%M %p') if entry.get('clock_out') else 'IN PROGRESS'
            tree.insert('', tk.END, values=(
                entry.get('date', ''),
                clock_in,
                clock_out,
                f"{entry.get('duration_hours', 0.0):.2f}",
                entry.get('method', ''),
                entry.get('note', '')
            ))

        total_label = ttk.Label(frame, text=f"Total Hours: {employee.get('total_hours', 0.0):.2f}", font=('Arial', 12, 'bold'))
        total_label.pack(pady=(10, 0))

    def show_welcome(self):
        """Show welcome screen."""
        self.clear_content()

        welcome_frame = ttk.Frame(self.content_frame)
        welcome_frame.pack(fill=tk.BOTH, expand=True)

        # Welcome message
        welcome_label = ttk.Label(
            welcome_frame,
            text="🎉 Welcome to ELNORA BAKERY Toolkit!",
            font=('Arial', 20, 'bold'),
            foreground='#8B4513'
        )
        welcome_label.pack(pady=50)

        joke_text = utils.get_random_joke()
        joke_frame = ttk.Frame(welcome_frame, padding=10)
        joke_frame.pack(fill=tk.X, padx=100, pady=(0, 20))
        ttk.Label(
            joke_frame,
            text=f"💡 Today's pun: {joke_text}",
            font=('Arial', 12, 'italic'),
            foreground='#555',
            wraplength=900,
            justify=tk.CENTER
        ).pack()

        # Description
        desc_text = """
        Your comprehensive bakery management solution featuring:

        • Professional Order Management & POS System
        • Customer Relationship Management
        • Recipe Management with Scaling
        • Ingredient Inventory & Costing
        • Unit Conversion Tools
        • Batch Production Costing
        • Nutritional Analysis
        • Business Analytics & Reporting

        Select a module from the menu to get started!
        """

        desc_label = ttk.Label(
            welcome_frame,
            text=desc_text,
            font=('Arial', 12),
            justify=tk.CENTER
        )
        desc_label.pack(pady=20)

        # Quick stats
        stats_frame = ttk.LabelFrame(welcome_frame, text="Quick Stats", padding=20)
        stats_frame.pack(pady=30, padx=50, fill=tk.X)

        stats = [
            ("Total Orders", len(self.current_orders)),
            ("Active Customers", len(self.current_customers)),
            ("Available Recipes", len(self.current_recipes)),
            ("Today's Date", datetime.now().strftime('%B %d, %Y'))
        ]

        for i, (label, value) in enumerate(stats):
            ttk.Label(stats_frame, text=f"{label}:", font=('Arial', 10, 'bold')).grid(row=i, column=0, sticky='w', padx=10, pady=5)
            ttk.Label(stats_frame, text=str(value), font=('Arial', 10)).grid(row=i, column=1, sticky='w', padx=10, pady=5)

    def show_dashboard(self):
        """Show dashboard with key metrics."""
        self.clear_content()

        dashboard_frame = ttk.Frame(self.content_frame)
        dashboard_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        title_label = ttk.Label(
            dashboard_frame,
            text="📊 Dashboard",
            font=('Arial', 18, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        joke_text = utils.get_random_joke()
        joke_frame = ttk.LabelFrame(dashboard_frame, text="Today's Bakery Joke", padding=15)
        joke_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        ttk.Label(
            joke_frame,
            text=joke_text,
            font=('Arial', 12, 'italic'),
            foreground='#555',
            wraplength=900,
            justify=tk.CENTER
        ).pack()

        # Key metrics cards
        metrics_frame = ttk.Frame(dashboard_frame)
        metrics_frame.pack(fill=tk.X, padx=20, pady=10)

        # Calculate metrics
        today = datetime.now().date()
        today_orders = [o for o in self.current_orders if datetime.fromisoformat(o['created_at']).date() == today]
        pending_orders = [o for o in self.current_orders if o.get('status') == 'pending']
        total_revenue = sum(o.get('grand_total', 0) for o in self.current_orders)

        metrics = [
            ("Today's Orders", len(today_orders), "📅"),
            ("Pending Orders", len(pending_orders), "⏳"),
            ("Total Revenue", f"${total_revenue:.2f}", "💰"),
            ("Active Customers", len(self.current_customers), "👥")
        ]

        for i, (label, value, icon) in enumerate(metrics):
            card_frame = ttk.LabelFrame(metrics_frame, text=f"{icon} {label}", padding=15)
            card_frame.grid(row=0, column=i, padx=10, pady=5, sticky='ew')

            value_label = ttk.Label(
                card_frame,
                text=str(value),
                font=('Arial', 24, 'bold'),
                foreground='#8B4513'
            )
            value_label.pack()

        # Recent orders
        recent_frame = ttk.LabelFrame(dashboard_frame, text="Recent Orders", padding=15)
        recent_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Create treeview for recent orders
        columns = ('Order #', 'Customer', 'Status', 'Total', 'Date')
        tree = ttk.Treeview(recent_frame, columns=columns, show='headings', height=10)

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)

        # Add recent orders (last 10)
        recent_orders = sorted(self.current_orders, key=lambda x: x['created_at'], reverse=True)[:10]

        for order in recent_orders:
            customer_name = "Walk-in"
            if order.get('customer_id'):
                customer = next((c for c in self.current_customers if c.get('id') == order['customer_id']), None)
                if customer:
                    customer_name = customer.get('name', 'Unknown')

            tree.insert('', tk.END, values=(
                order.get('order_number', 'N/A'),
                customer_name,
                order.get('status', 'N/A').title(),
                f"${order.get('grand_total', 0):.2f}",
                datetime.fromisoformat(order['created_at']).strftime('%m/%d/%y')
            ))

        # Add schedule alert section
        due_tasks = schedule_manager.get_due_tasks()
        alert_frame = ttk.LabelFrame(dashboard_frame, text="Today's Schedule Alerts", padding=15)
        alert_frame.pack(fill=tk.X, padx=20, pady=(0, 10))

        if due_tasks:
            for task in due_tasks:
                ttk.Label(
                    alert_frame,
                    text=f"• {task['schedule_type'].title()} [{task['frequency']}] - {task['task']} (Area: {task['area']})",
                    font=('Arial', 10),
                    foreground='#b33'
                ).pack(anchor='w', pady=2)
        else:
            ttk.Label(
                alert_frame,
                text="No cleaning or maintenance items are due today.",
                font=('Arial', 10),
                foreground='#388038'
            ).pack(anchor='w')

        # Add scrollbar
        scrollbar = ttk.Scrollbar(recent_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def show_orders(self):
        """Show orders management interface."""
        self.clear_content()

        orders_frame = ttk.Frame(self.content_frame)
        orders_frame.pack(fill=tk.BOTH, expand=True)

        # Header with controls
        header_frame = ttk.Frame(orders_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))

        title_label = ttk.Label(
            header_frame,
            text="📝 Order Management",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(side=tk.LEFT)

        # Control buttons
        button_frame = ttk.Frame(header_frame)
        button_frame.pack(side=tk.RIGHT)

        ttk.Button(
            button_frame,
            text="➕ New Order",
            command=self.create_new_order
        ).pack(side=tk.LEFT, padx=(0, 5))

        ttk.Button(
            button_frame,
            text="🔍 Search",
            command=self.search_orders
        ).pack(side=tk.LEFT, padx=(0, 5))

        ttk.Button(
            button_frame,
            text="📊 Analytics",
            command=self.show_order_analytics
        ).pack(side=tk.LEFT)

        # Orders list
        list_frame = ttk.LabelFrame(orders_frame, text="Orders", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True)

        # Create treeview
        columns = ('Order #', 'Customer', 'Type', 'Status', 'Total', 'Date', 'Actions')
        self.orders_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)

        for col in columns[:-1]:  # Don't show headings for Actions column
            self.orders_tree.heading(col, text=col)
            self.orders_tree.column(col, width=100)

        self.orders_tree.column('Actions', width=150)
        self.orders_tree.heading('Actions', text='Actions')

        # Populate orders
        self.populate_orders_tree()

        # Add scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.orders_tree.yview)
        self.orders_tree.configure(yscrollcommand=scrollbar.set)

        self.orders_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Bind double-click to view details
        self.orders_tree.bind('<Double-1>', self.on_order_double_click)

    def populate_orders_tree(self):
        """Populate the orders treeview."""
        # Clear existing items
        for item in self.orders_tree.get_children():
            self.orders_tree.delete(item)

        for order in self.current_orders:
            customer_name = "Walk-in"
            if order.get('customer_id'):
                customer = next((c for c in self.current_customers if c.get('id') == order['customer_id']), None)
                if customer:
                    customer_name = customer.get('name', 'Unknown')

            # Create action buttons frame
            action_frame = ttk.Frame(self.orders_tree)
            ttk.Button(action_frame, text="View", width=6, command=lambda o=order: self.view_order_details(o)).pack(side=tk.LEFT, padx=1)
            ttk.Button(action_frame, text="Edit", width=6, command=lambda o=order: self.edit_order(o)).pack(side=tk.LEFT, padx=1)

            self.orders_tree.insert('', tk.END, values=(
                order.get('order_number', 'N/A'),
                customer_name,
                order.get('order_type', 'N/A').title(),
                order.get('status', 'N/A').title(),
                f"${order.get('grand_total', 0):.2f}",
                datetime.fromisoformat(order['created_at']).strftime('%m/%d/%y'),
                ''  # Actions column will be handled separately
            ))

    def create_new_order(self):
        """Create a new order via GUI."""
        order_window = tk.Toplevel(self.root)
        order_window.title("Create New Order")
        order_window.geometry("800x600")
        order_window.configure(bg='#f0f0f0')

        # Main frame
        main_frame = ttk.Frame(order_window, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        title_label = ttk.Label(
            main_frame,
            text="📝 Create New Order",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=(0, 20))

        # Customer selection
        customer_frame = ttk.LabelFrame(main_frame, text="Customer Information", padding=10)
        customer_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(customer_frame, text="Customer:").grid(row=0, column=0, sticky='w', pady=5)
        self.customer_var = tk.StringVar()
        customer_combo = ttk.Combobox(
            customer_frame,
            textvariable=self.customer_var,
            values=["Walk-in Customer"] + [f"{c.get('name', 'Unknown')} - {c.get('phone', '')}" for c in self.current_customers],
            state='readonly',
            width=40
        )
        customer_combo.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))
        customer_combo.current(0)

        # Order type
        ttk.Label(customer_frame, text="Order Type:").grid(row=1, column=0, sticky='w', pady=5)
        self.order_type_var = tk.StringVar(value='takeout')
        order_type_combo = ttk.Combobox(
            customer_frame,
            textvariable=self.order_type_var,
            values=['dine_in', 'takeout', 'delivery', 'catering', 'phone', 'online'],
            state='readonly',
            width=20
        )
        order_type_combo.grid(row=1, column=1, sticky='w', pady=5, padx=(10, 0))

        # Delivery info (shown when delivery is selected)
        self.delivery_frame = ttk.Frame(customer_frame)
        ttk.Label(self.delivery_frame, text="Address:").grid(row=0, column=0, sticky='w', pady=2)
        self.delivery_address_var = tk.StringVar()
        ttk.Entry(self.delivery_frame, textvariable=self.delivery_address_var, width=40).grid(row=0, column=1, sticky='ew', pady=2, padx=(10, 0))

        ttk.Label(self.delivery_frame, text="Instructions:").grid(row=1, column=0, sticky='w', pady=2)
        self.delivery_instructions_var = tk.StringVar()
        ttk.Entry(self.delivery_frame, textvariable=self.delivery_instructions_var, width=40).grid(row=1, column=1, sticky='ew', pady=2, padx=(10, 0))

        # Bind order type change
        def on_order_type_change(*args):
            if self.order_type_var.get() == 'delivery':
                self.delivery_frame.grid(row=2, column=0, columnspan=2, sticky='ew', pady=(10, 0))
            else:
                self.delivery_frame.grid_remove()

        self.order_type_var.trace('w', on_order_type_change)

        # Items section
        items_frame = ttk.LabelFrame(main_frame, text="Order Items", padding=10)
        items_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        # Items list
        columns = ('Item', 'Quantity', 'Price', 'Total')
        self.items_tree = ttk.Treeview(items_frame, columns=columns, show='headings', height=8)

        for col in columns:
            self.items_tree.heading(col, text=col)
            self.items_tree.column(col, width=120)

        scrollbar = ttk.Scrollbar(items_frame, orient=tk.VERTICAL, command=self.items_tree.yview)
        self.items_tree.configure(yscrollcommand=scrollbar.set)

        self.items_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Item controls
        controls_frame = ttk.Frame(items_frame)
        controls_frame.pack(fill=tk.X, pady=(10, 0))

        ttk.Label(controls_frame, text="Quick Add:").pack(side=tk.LEFT, padx=(0, 10))

        # Recipe selection
        recipe_combo = ttk.Combobox(
            controls_frame,
            values=[name for name in self.current_recipes.keys()],
            width=20
        )
        recipe_combo.pack(side=tk.LEFT, padx=(0, 5))

        ttk.Button(
            controls_frame,
            text="Add Recipe",
            command=lambda: self.add_recipe_to_order(recipe_combo.get(), order_window)
        ).pack(side=tk.LEFT, padx=(0, 10))

        # Custom item
        ttk.Button(
            controls_frame,
            text="Add Custom Item",
            command=lambda: self.add_custom_item_dialog(order_window)
        ).pack(side=tk.LEFT, padx=(0, 10))

        ttk.Button(
            controls_frame,
            text="Remove Item",
            command=self.remove_selected_item
        ).pack(side=tk.LEFT)

        # Order summary
        summary_frame = ttk.LabelFrame(main_frame, text="Order Summary", padding=10)
        summary_frame.pack(fill=tk.X, pady=(0, 10))

        # Summary labels
        self.subtotal_label = ttk.Label(summary_frame, text="Subtotal: $0.00")
        self.subtotal_label.grid(row=0, column=0, sticky='w', pady=2)

        self.tax_label = ttk.Label(summary_frame, text="Tax (8.75%): $0.00")
        self.tax_label.grid(row=1, column=0, sticky='w', pady=2)

        self.delivery_fee_label = ttk.Label(summary_frame, text="Delivery Fee: $0.00")
        self.delivery_fee_label.grid(row=2, column=0, sticky='w', pady=2)

        self.discount_label = ttk.Label(summary_frame, text="Discount: $0.00")
        self.discount_label.grid(row=3, column=0, sticky='w', pady=2)

        self.total_label = ttk.Label(summary_frame, text="TOTAL: $0.00", font=('Arial', 12, 'bold'))
        self.total_label.grid(row=4, column=0, sticky='w', pady=5)

        # Special instructions
        ttk.Label(summary_frame, text="Special Instructions:").grid(row=0, column=1, sticky='nw', pady=2, padx=(20, 0))
        self.instructions_text = tk.Text(summary_frame, height=4, width=30)
        self.instructions_text.grid(row=1, column=1, rowspan=3, sticky='ew', padx=(20, 0))

        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))

        ttk.Button(
            button_frame,
            text="💾 Save Order",
            command=lambda: self.save_order_from_gui(order_window)
        ).pack(side=tk.RIGHT, padx=(5, 0))

        ttk.Button(
            button_frame,
            text="🧹 Clear All",
            command=self.clear_order_form
        ).pack(side=tk.RIGHT, padx=(5, 0))

        ttk.Button(
            button_frame,
            text="❌ Cancel",
            command=order_window.destroy
        ).pack(side=tk.RIGHT)

        # Initialize order data
        self.current_order_items = []
        self.update_order_summary()

    def add_recipe_to_order(self, recipe_name, parent_window):
        """Add a recipe to the current order."""
        if not recipe_name or recipe_name not in self.current_recipes:
            messagebox.showerror("Error", "Please select a valid recipe.")
            return

        recipe = self.current_recipes[recipe_name]

        # For pizza recipes, ask for size
        if recipe.get('recipe_type') == 'pizza' and recipe.get('sizes'):
            size_dialog = tk.Toplevel(parent_window)
            size_dialog.title("Select Pizza Size")
            size_dialog.geometry("300x200")

            ttk.Label(size_dialog, text="Select size:", font=('Arial', 12)).pack(pady=20)

            size_var = tk.StringVar()
            for size_name, multiplier in recipe['sizes'].items():
                ttk.Radiobutton(
                    size_dialog,
                    text=f"{size_name} (x{multiplier:.1f})",
                    variable=size_var,
                    value=size_name
                ).pack(pady=5)

            def confirm_size():
                selected_size = size_var.get()
                if selected_size:
                    multiplier = recipe['sizes'][selected_size]
                    base_price = 12.00  # Base pizza price
                    price = base_price * multiplier

                    item_name = f"{recipe_name} - {selected_size}"
                    self.add_item_to_current_order(item_name, 1, price)
                    size_dialog.destroy()
                else:
                    messagebox.showerror("Error", "Please select a size.")

            ttk.Button(size_dialog, text="Add to Order", command=confirm_size).pack(pady=20)
        else:
            # Regular recipe - ask for quantity and price
            qty_dialog = tk.Toplevel(parent_window)
            qty_dialog.title("Add Recipe Item")
            qty_dialog.geometry("300x150")

            ttk.Label(qty_dialog, text=f"Adding: {recipe_name}", font=('Arial', 12, 'bold')).pack(pady=10)

            ttk.Label(qty_dialog, text="Quantity:").pack()
            qty_var = tk.StringVar(value="1")
            ttk.Entry(qty_dialog, textvariable=qty_var).pack(pady=5)

            ttk.Label(qty_dialog, text="Price per unit:").pack()
            price_var = tk.StringVar(value="10.00")
            ttk.Entry(qty_dialog, textvariable=price_var).pack(pady=5)

            def confirm_add():
                try:
                    qty = float(qty_var.get())
                    price = float(price_var.get())
                    item_name = recipe_name
                    self.add_item_to_current_order(item_name, qty, price)
                    qty_dialog.destroy()
                except ValueError:
                    messagebox.showerror("Error", "Please enter valid numbers.")

            ttk.Button(qty_dialog, text="Add to Order", command=confirm_add).pack(pady=10)

    def add_custom_item_dialog(self, parent_window):
        """Show dialog to add custom item."""
        item_dialog = tk.Toplevel(parent_window)
        item_dialog.title("Add Custom Item")
        item_dialog.geometry("300x200")

        ttk.Label(item_dialog, text="Item Name:").pack(pady=5)
        name_var = tk.StringVar()
        ttk.Entry(item_dialog, textvariable=name_var).pack(pady=5)

        ttk.Label(item_dialog, text="Quantity:").pack(pady=5)
        qty_var = tk.StringVar(value="1")
        ttk.Entry(item_dialog, textvariable=qty_var).pack(pady=5)

        ttk.Label(item_dialog, text="Price per unit:").pack(pady=5)
        price_var = tk.StringVar(value="5.00")
        ttk.Entry(item_dialog, textvariable=price_var).pack(pady=5)

        def confirm_add():
            try:
                name = name_var.get().strip()
                qty = float(qty_var.get())
                price = float(price_var.get())

                if not name:
                    messagebox.showerror("Error", "Please enter an item name.")
                    return

                self.add_item_to_current_order(name, qty, price)
                item_dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numbers.")

        ttk.Button(item_dialog, text="Add to Order", command=confirm_add).pack(pady=20)

    def add_item_to_current_order(self, item_name, quantity, unit_price):
        """Add item to current order."""
        item = {
            'item_name': item_name,
            'quantity': quantity,
            'unit_price': unit_price,
            'total_price': quantity * unit_price
        }

        self.current_order_items.append(item)
        self.update_items_display()
        self.update_order_summary()

    def remove_selected_item(self):
        """Remove selected item from order."""
        selection = self.items_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item to remove.")
            return

        item_index = self.items_tree.index(selection[0])
        if 0 <= item_index < len(self.current_order_items):
            del self.current_order_items[item_index]
            self.update_items_display()
            self.update_order_summary()

    def update_items_display(self):
        """Update the items treeview."""
        # Clear existing items
        for item in self.items_tree.get_children():
            self.items_tree.delete(item)

        # Add current items
        for item in self.current_order_items:
            self.items_tree.insert('', tk.END, values=(
                item['item_name'],
                item['quantity'],
                f"${item['unit_price']:.2f}",
                f"${item['total_price']:.2f}"
            ))

    def update_order_summary(self):
        """Update order summary calculations."""
        subtotal = sum(item['total_price'] for item in self.current_order_items)
        tax_rate = 0.0875  # 8.75%
        tax_amount = subtotal * tax_rate
        delivery_fee = 3.99 if hasattr(self, 'order_type_var') and self.order_type_var.get() == 'delivery' else 0.00
        discount = 0.00  # Could be added later
        total = subtotal + tax_amount + delivery_fee - discount

        self.subtotal_label.config(text=f"Subtotal: ${subtotal:.2f}")
        self.tax_label.config(text=f"Tax (8.75%): ${tax_amount:.2f}")
        self.delivery_fee_label.config(text=f"Delivery Fee: ${delivery_fee:.2f}")
        self.discount_label.config(text=f"Discount: -${discount:.2f}")
        self.total_label.config(text=f"TOTAL: ${total:.2f}")

    def clear_order_form(self):
        """Clear the order form."""
        self.current_order_items = []
        self.update_items_display()
        self.update_order_summary()
        if hasattr(self, 'instructions_text'):
            self.instructions_text.delete(1.0, tk.END)

    def save_order_from_gui(self, order_window):
        """Save the order from GUI data."""
        if not self.current_order_items:
            messagebox.showerror("Error", "Please add at least one item to the order.")
            return

        try:
            # Create order object
            customer_id = None
            if hasattr(self, 'customer_var'):
                customer_selection = self.customer_var.get()
                if customer_selection != "Walk-in Customer":
                    # Find customer by name
                    customer_name = customer_selection.split(' - ')[0]
                    customer = next((c for c in self.current_customers if c.get('name') == customer_name), None)
                    if customer:
                        customer_id = customer.get('id')

            order_type = self.order_type_var.get() if hasattr(self, 'order_type_var') else 'takeout'

            order = order_manager.create_order(customer_id, order_type)

            # Add items
            for item in self.current_order_items:
                order_manager.add_item_to_order(
                    order,
                    item['item_name'],
                    item['quantity'],
                    item['unit_price']
                )

            # Add delivery info
            if order_type == 'delivery':
                order['delivery_address'] = self.delivery_address_var.get() if hasattr(self, 'delivery_address_var') else ''
                order['delivery_instructions'] = self.delivery_instructions_var.get() if hasattr(self, 'delivery_instructions_var') else ''

            # Add special instructions
            if hasattr(self, 'instructions_text'):
                order['special_instructions'] = self.instructions_text.get(1.0, tk.END).strip()

            # Save order
            saved_order = order_manager.save_order(order)

            messagebox.showinfo("Success", f"Order {saved_order['order_number']} saved successfully!")

            # Refresh data and close window
            self.load_data()
            self.update_status_bar()
            if hasattr(self, 'populate_orders_tree'):
                self.populate_orders_tree()
            order_window.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to save order: {str(e)}")

    def update_status_bar(self):
        """Update the status bar with current data."""
        self.status_label.config(
            text=f"Orders: {len(self.current_orders)} | Customers: {len(self.current_customers)} | Recipes: {len(self.current_recipes)}"
        )

    def on_order_double_click(self, event):
        """Handle double-click on order."""
        selection = self.orders_tree.selection()
        if selection:
            item = self.orders_tree.item(selection[0])
            order_num = item['values'][0]
            order = next((o for o in self.current_orders if o.get('order_number') == order_num), None)
            if order:
                self.view_order_details(order)

    def view_order_details(self, order):
        """View order details in a popup window."""
        details_window = tk.Toplevel(self.root)
        details_window.title(f"Order Details - {order.get('order_number', 'N/A')}")
        details_window.geometry("600x500")

        # Order info
        info_frame = ttk.LabelFrame(details_window, text="Order Information", padding=10)
        info_frame.pack(fill=tk.X, padx=10, pady=5)

        customer_name = "Walk-in Customer"
        if order.get('customer_id'):
            customer = next((c for c in self.current_customers if c.get('id') == order['customer_id']), None)
            if customer:
                customer_name = customer.get('name', 'Unknown')

        ttk.Label(info_frame, text=f"Order #: {order.get('order_number', 'N/A')}").grid(row=0, column=0, sticky='w', pady=2)
        ttk.Label(info_frame, text=f"Customer: {customer_name}").grid(row=0, column=1, sticky='w', pady=2)
        ttk.Label(info_frame, text=f"Type: {order.get('order_type', 'N/A').title()}").grid(row=1, column=0, sticky='w', pady=2)
        ttk.Label(info_frame, text=f"Status: {order.get('status', 'N/A').title()}").grid(row=1, column=1, sticky='w', pady=2)
        ttk.Label(info_frame, text=f"Total: ${order.get('grand_total', 0):.2f}").grid(row=2, column=0, sticky='w', pady=2)
        ttk.Label(info_frame, text=f"Date: {datetime.fromisoformat(order['created_at']).strftime('%m/%d/%Y %I:%M %p')}").grid(row=2, column=1, sticky='w', pady=2)

        # Items
        items_frame = ttk.LabelFrame(details_window, text="Items", padding=10)
        items_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        columns = ('Item', 'Qty', 'Price', 'Total')
        items_tree = ttk.Treeview(items_frame, columns=columns, show='headings', height=8)

        for col in columns:
            items_tree.heading(col, text=col)
            items_tree.column(col, width=120)

        for item in order.get('items', []):
            items_tree.insert('', tk.END, values=(
                item.get('item_name', 'N/A'),
                item.get('quantity', 0),
                f"${item.get('unit_price', 0):.2f}",
                f"${item.get('total_price', 0):.2f}"
            ))

        items_tree.pack(fill=tk.BOTH, expand=True)

        # Buttons
        button_frame = ttk.Frame(details_window)
        button_frame.pack(fill=tk.X, padx=10, pady=10)

        ttk.Button(button_frame, text="Print Receipt", command=lambda: self.print_receipt(order)).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Edit Order", command=lambda: self.edit_order(order)).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Close", command=details_window.destroy).pack(side=tk.RIGHT)

    def print_receipt(self, order):
        """Print receipt for order."""
        try:
            order_manager.print_order_receipt(order)
            messagebox.showinfo("Success", "Receipt printed successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to print receipt: {str(e)}")

    def edit_order(self, order):
        """Edit an order."""
        messagebox.showinfo("Edit Order", "Order editing GUI coming soon!\nUse the CLI version for now.")

    def show_customers(self):
        """Show customers management interface."""
        self.clear_content()

        customers_frame = ttk.Frame(self.content_frame)
        customers_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            customers_frame,
            text="👥 Customer Management",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        # Placeholder content
        placeholder_label = ttk.Label(
            customers_frame,
            text="Customer management interface coming soon!\nUse the CLI version for full functionality.",
            font=('Arial', 12),
            justify=tk.CENTER
        )
        placeholder_label.pack(expand=True)

    def show_employees(self):
        """Show employees management interface."""
        self.clear_content()

        employees_frame = ttk.Frame(self.content_frame)
        employees_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            employees_frame,
            text="👤 Employee Management",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        if not self.current_user:
            no_user_label = ttk.Label(
                employees_frame,
                text="Please log in to access employee tools.",
                font=('Arial', 12),
                justify=tk.CENTER
            )
            no_user_label.pack(expand=True)
            return

        description = "Use this section to manage employee accounts, view timesheets, and clock employees in/out."
        if self.current_user.get('role') == 'employee':
            description = "Use this section to clock in/out and view your own timesheet."

        ttk.Label(
            employees_frame,
            text=description,
            font=('Arial', 12),
            wraplength=760,
            justify=tk.LEFT
        ).pack(padx=20, pady=(0, 15))

        control_frame = ttk.Frame(employees_frame)
        control_frame.pack(fill=tk.X, padx=20, pady=(0, 10))

        self.search_var = tk.StringVar()
        ttk.Entry(control_frame, textvariable=self.search_var, width=28).pack(side=tk.LEFT)
        ttk.Button(control_frame, text="🔍 Search", command=self.refresh_employee_table).pack(side=tk.LEFT, padx=(10, 5))
        self.emp_add_button = ttk.Button(control_frame, text="➕ Add Employee", command=self.add_employee_dialog)
        self.emp_add_button.pack(side=tk.LEFT, padx=(10, 5))
        self.emp_edit_button = ttk.Button(control_frame, text="✏️ Edit", command=self.edit_employee_dialog)
        self.emp_edit_button.pack(side=tk.LEFT, padx=(0, 5))
        self.emp_remove_button = ttk.Button(control_frame, text="🗑 Remove", command=self.remove_employee)
        self.emp_remove_button.pack(side=tk.LEFT, padx=(0, 5))
        self.emp_clock_in_button = ttk.Button(control_frame, text="⏱ Clock In", command=lambda: self.clock_employee('in'))
        self.emp_clock_in_button.pack(side=tk.LEFT, padx=(10, 5))
        self.emp_clock_out_button = ttk.Button(control_frame, text="⏱ Clock Out", command=lambda: self.clock_employee('out'))
        self.emp_clock_out_button.pack(side=tk.LEFT, padx=(0, 5))
        self.emp_timesheet_button = ttk.Button(control_frame, text="📄 Timesheet", command=self.view_selected_timesheet)
        self.emp_timesheet_button.pack(side=tk.LEFT, padx=(0, 5))

        table_frame = ttk.LabelFrame(employees_frame, text="Employees", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))

        columns = ('ID', 'Username', 'Name', 'Role', 'Status', 'RFID', 'Hours')
        self.employee_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=14)
        for col in columns:
            self.employee_tree.heading(col, text=col)
            self.employee_tree.column(col, width=120 if col != 'Name' else 180)

        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.employee_tree.yview)
        self.employee_tree.configure(yscrollcommand=scrollbar.set)

        self.employee_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.employee_tree.bind('<<TreeviewSelect>>', self.update_employee_buttons_state)

        self.refresh_employee_table()

    def get_selected_schedule_task(self):
        if not hasattr(self, 'schedule_tree'):
            return None, None, None
        selection = self.schedule_tree.selection()
        if not selection:
            return None, None, None
        item = self.schedule_tree.item(selection[0])
        try:
            task_id = int(item['values'][0])
        except (ValueError, TypeError):
            return None, None, None

        schedules = schedule_manager.load_schedules()
        for schedule_type in ['cleaning', 'maintenance']:
            for frequency in ['daily', 'weekly', 'monthly', 'yearly']:
                for task in schedules[schedule_type][frequency]:
                    if task.get('id') == task_id:
                        return task, schedule_type, frequency
        return None, None, None

    def refresh_schedule_table(self, *_):
        if not hasattr(self, 'schedule_tree'):
            return

        schedules = schedule_manager.load_schedules()
        filter_type = self.schedule_type_var.get().lower()
        filter_freq = self.schedule_frequency_var.get().lower()

        for item in self.schedule_tree.get_children():
            self.schedule_tree.delete(item)

        for schedule_type in ['cleaning', 'maintenance']:
            if filter_type != 'all' and schedule_type != filter_type:
                continue
            for frequency in ['daily', 'weekly', 'monthly', 'yearly']:
                if filter_freq != 'all' and frequency != filter_freq:
                    continue
                for task in schedules[schedule_type][frequency]:
                    self.schedule_tree.insert('', tk.END, values=(
                        task.get('id', ''),
                        schedule_type.title(),
                        frequency.title(),
                        task.get('task', ''),
                        task.get('area', ''),
                        task.get('next_due', ''),
                        'Active' if task.get('active', True) else 'Inactive'
                    ))

        self.update_schedule_buttons_state()

    def update_schedule_buttons_state(self, *_):
        task, _, _ = self.get_selected_schedule_task()
        if hasattr(self, 'schedule_edit_button'):
            self.schedule_edit_button.state(['!disabled'] if task else ['disabled'])
        if hasattr(self, 'schedule_remove_button'):
            self.schedule_remove_button.state(['!disabled'] if task else ['disabled'])
        if hasattr(self, 'schedule_done_button'):
            self.schedule_done_button.state(['!disabled'] if task else ['disabled'])
        if hasattr(self, 'schedule_print_button'):
            self.schedule_print_button.state(['!disabled'] if True else ['disabled'])

    def add_schedule_task_dialog(self):
        form = tk.Toplevel(self.root)
        form.title("Add Cleaning / Maintenance Task")
        form.geometry("420x520")
        form.transient(self.root)
        form.grab_set()

        frame = ttk.Frame(form, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Add Schedule Task", font=('Arial', 14, 'bold'), foreground='#8B4513').pack(pady=(0, 10))

        fields = {
            'Type': ('type', ['cleaning', 'maintenance']),
            'Frequency': ('frequency', ['daily', 'weekly', 'monthly', 'yearly']),
            'Task': ('task', None),
            'Area': ('area', None),
            'Next Due (YYYY-MM-DD)': ('next_due', None),
            'Notes': ('notes', None)
        }

        form_vars = {}
        for label_text, (key, options) in fields.items():
            ttk.Label(frame, text=label_text).pack(anchor='w', pady=(8, 2))
            form_vars[key] = tk.StringVar()
            if options:
                combo = ttk.Combobox(frame, textvariable=form_vars[key], values=options, state='readonly')
                combo.pack(fill=tk.X)
                combo.current(0)
            else:
                ttk.Entry(frame, textvariable=form_vars[key], width=40).pack(fill=tk.X)

        def save_task():
            try:
                task_type = form_vars['type'].get().lower()
                frequency = form_vars['frequency'].get().lower()
                task_name = form_vars['task'].get().strip()
                area = form_vars['area'].get().strip()
                next_due = form_vars['next_due'].get().strip() or None
                notes = form_vars['notes'].get().strip()
                if not task_name:
                    raise ValueError('Task name is required.')
                schedule_manager.add_task(task_type, frequency, task_name, area, notes, next_due)
                messagebox.showinfo('Saved', 'Task added successfully.')
                self.refresh_schedule_table()
                form.destroy()
            except Exception as exc:
                messagebox.showerror('Error', str(exc))

        ttk.Button(frame, text='Save Task', command=save_task).pack(pady=15)

    def edit_schedule_task_dialog(self):
        task, schedule_type, frequency = self.get_selected_schedule_task()
        if not task:
            messagebox.showwarning('Selection Required', 'Please select a task to edit.')
            return

        form = tk.Toplevel(self.root)
        form.title('Edit Cleaning / Maintenance Task')
        form.geometry('420x560')
        form.transient(self.root)
        form.grab_set()

        frame = ttk.Frame(form, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text='Edit Schedule Task', font=('Arial', 14, 'bold'), foreground='#8B4513').pack(pady=(0, 10))

        fields = {
            'Frequency': ('frequency', ['daily', 'weekly', 'monthly', 'yearly']),
            'Task': ('task', None),
            'Area': ('area', None),
            'Next Due (YYYY-MM-DD)': ('next_due', None),
            'Notes': ('notes', None),
            'Active': ('active', ['active', 'inactive'])
        }

        form_vars = {}
        for label_text, (key, options) in fields.items():
            ttk.Label(frame, text=label_text).pack(anchor='w', pady=(8, 2))
            form_vars[key] = tk.StringVar()
            if options:
                combo = ttk.Combobox(frame, textvariable=form_vars[key], values=options, state='readonly')
                combo.pack(fill=tk.X)
                if key == 'frequency':
                    combo.set(frequency.title())
                elif key == 'active':
                    combo.set('active' if task.get('active', True) else 'inactive')
            else:
                entry = ttk.Entry(frame, textvariable=form_vars[key], width=40)
                entry.pack(fill=tk.X)
                if key == 'task':
                    form_vars[key].set(task.get('task', ''))
                elif key == 'area':
                    form_vars[key].set(task.get('area', ''))
                elif key == 'next_due':
                    form_vars[key].set(task.get('next_due', ''))
                elif key == 'notes':
                    form_vars[key].set(task.get('notes', ''))

        def save_changes():
            try:
                frequency_value = form_vars['frequency'].get().lower()
                task_name = form_vars['task'].get().strip()
                area = form_vars['area'].get().strip()
                next_due = form_vars['next_due'].get().strip() or None
                notes = form_vars['notes'].get().strip()
                active = form_vars['active'].get().lower() == 'active'
                if not task_name:
                    raise ValueError('Task name is required.')
                schedule_manager.edit_task(
                    task.get('id'),
                    task_name=task_name,
                    area=area,
                    frequency=frequency_value,
                    notes=notes,
                    active=active,
                    next_due=next_due,
                )
                messagebox.showinfo('Saved', 'Task updated successfully.')
                self.refresh_schedule_table()
                form.destroy()
            except Exception as exc:
                messagebox.showerror('Error', str(exc))

        ttk.Button(frame, text='Save Changes', command=save_changes).pack(pady=15)

    def remove_schedule_task(self):
        task, _, _ = self.get_selected_schedule_task()
        if not task:
            messagebox.showwarning('Selection Required', 'Please select a task to remove.')
            return
        confirm = messagebox.askyesno('Confirm Remove', f"Remove task '{task.get('task')}'?")
        if not confirm:
            return
        if schedule_manager.remove_task(task.get('id')):
            messagebox.showinfo('Removed', 'Task removed successfully.')
            self.refresh_schedule_table()

    def mark_schedule_done(self):
        task, _, _ = self.get_selected_schedule_task()
        if not task:
            messagebox.showwarning('Selection Required', 'Please select a task to mark done.')
            return
        note = simpledialog.askstring('Completion Note', 'Optional completion note:') or ''
        if schedule_manager.mark_task_done(task.get('id'), note):
            messagebox.showinfo('Completed', 'Task marked completed.')
            self.refresh_schedule_table()

    def print_schedule_checklist(self):
        schedule_type = self.schedule_type_var.get().lower()
        frequency = self.schedule_frequency_var.get().lower()
        if schedule_type == 'all':
            schedule_type = 'cleaning'
        if frequency == 'all':
            frequency = None

        filename = filedialog.asksaveasfilename(
            title='Save Checklist',
            defaultextension='.txt',
            filetypes=[('Text Files', '*.txt')],
            initialfile=f"{schedule_type}_{frequency or 'all'}_checklist_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )
        if not filename:
            return
        schedule_manager.print_checklist(schedule_type, frequency, due_only=False, output_path=filename)
        messagebox.showinfo('Saved', f'Checklist saved to {filename}')

    def show_schedule(self):
        """Show the cleaning and maintenance schedule interface."""
        self.clear_content()

        schedule_frame = ttk.Frame(self.content_frame)
        schedule_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            schedule_frame,
            text="🧹 Cleaning & Maintenance Schedule",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        controls_frame = ttk.Frame(schedule_frame)
        controls_frame.pack(fill=tk.X, padx=20, pady=(0, 15))

        ttk.Label(controls_frame, text='Type:').pack(side=tk.LEFT)
        self.schedule_type_var = tk.StringVar(value='All')
        ttk.Combobox(
            controls_frame,
            textvariable=self.schedule_type_var,
            values=['All', 'Cleaning', 'Maintenance'],
            state='readonly',
            width=15
        ).pack(side=tk.LEFT, padx=(5, 15))

        ttk.Label(controls_frame, text='Frequency:').pack(side=tk.LEFT)
        self.schedule_frequency_var = tk.StringVar(value='All')
        ttk.Combobox(
            controls_frame,
            textvariable=self.schedule_frequency_var,
            values=['All', 'Daily', 'Weekly', 'Monthly', 'Yearly'],
            state='readonly',
            width=15
        ).pack(side=tk.LEFT, padx=(5, 15))

        ttk.Button(controls_frame, text='Refresh', command=self.refresh_schedule_table).pack(side=tk.LEFT)
        ttk.Button(controls_frame, text='➕ Add', command=self.add_schedule_task_dialog).pack(side=tk.LEFT, padx=(10, 5))
        self.schedule_edit_button = ttk.Button(controls_frame, text='✏️ Edit', command=self.edit_schedule_task_dialog)
        self.schedule_edit_button.pack(side=tk.LEFT, padx=(0, 5))
        self.schedule_remove_button = ttk.Button(controls_frame, text='🗑 Remove', command=self.remove_schedule_task)
        self.schedule_remove_button.pack(side=tk.LEFT, padx=(0, 5))
        self.schedule_done_button = ttk.Button(controls_frame, text='✅ Mark Done', command=self.mark_schedule_done)
        self.schedule_done_button.pack(side=tk.LEFT, padx=(0, 5))
        self.schedule_print_button = ttk.Button(controls_frame, text='🖨 Print Checklist', command=self.print_schedule_checklist)
        self.schedule_print_button.pack(side=tk.LEFT, padx=(0, 5))

        table_frame = ttk.LabelFrame(schedule_frame, text='Tasks', padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))

        columns = ('ID', 'Type', 'Frequency', 'Task', 'Area', 'Next Due', 'Status')
        self.schedule_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=14)
        for col in columns:
            self.schedule_tree.heading(col, text=col)
            self.schedule_tree.column(col, width=120 if col not in ['Task', 'Area'] else 180)

        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.schedule_tree.yview)
        self.schedule_tree.configure(yscrollcommand=scrollbar.set)

        self.schedule_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.schedule_tree.bind('<<TreeviewSelect>>', self.update_schedule_buttons_state)

        self.refresh_schedule_table()

    def show_recipes(self):
        """Show recipes management interface."""
        self.clear_content()

        recipes_frame = ttk.Frame(self.content_frame)
        recipes_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            recipes_frame,
            text="🍞 Recipe Management",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        # Placeholder content
        placeholder_label = ttk.Label(
            recipes_frame,
            text="Recipe management interface coming soon!\nUse the CLI version for full functionality.",
            font=('Arial', 12),
            justify=tk.CENTER
        )
        placeholder_label.pack(expand=True)

    def show_bestsellers(self):
        """Show bestseller recipes browser with import functionality."""
        self.clear_content()

        bestsellers_frame = ttk.Frame(self.content_frame)
        bestsellers_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            bestsellers_frame,
            text="⭐ Browse & Import Bestseller Recipes",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        try:
            from modules.bestsellers_recipes import get_categories, list_by_category, BESTSELLERS_DATABASE
            
            # Top frame with controls
            control_frame = ttk.Frame(bestsellers_frame)
            control_frame.pack(fill=tk.X, padx=20, pady=(0, 10))

            ttk.Label(control_frame, text='Category:').pack(side=tk.LEFT)
            self.bestseller_category_var = tk.StringVar(value='All')
            categories = ['All'] + get_categories()
            category_combo = ttk.Combobox(
                control_frame,
                textvariable=self.bestseller_category_var,
                values=categories,
                state='readonly',
                width=20
            )
            category_combo.pack(side=tk.LEFT, padx=(5, 15))
            category_combo.bind('<<ComboboxSelected>>', self.refresh_bestsellers_table)

            ttk.Button(control_frame, text='🔄 Refresh', command=self.refresh_bestsellers_table).pack(side=tk.LEFT)
            ttk.Button(control_frame, text='➕ Import Selected', command=self.import_selected_bestseller).pack(side=tk.LEFT, padx=(10, 0))

            # Table frame
            table_frame = ttk.LabelFrame(bestsellers_frame, text='Available Recipes', padding=10)
            table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))

            columns = ('Name', 'Category', 'Description', 'Price')
            self.bestsellers_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=18)
            for col in columns:
                self.bestsellers_tree.heading(col, text=col)
                self.bestsellers_tree.column(col, width=200 if col == 'Description' else 150)

            scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.bestsellers_tree.yview)
            self.bestsellers_tree.configure(yscrollcommand=scrollbar.set)

            self.bestsellers_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

            info_frame = ttk.Frame(bestsellers_frame)
            info_frame.pack(fill=tk.X, padx=20, pady=10)
            self.bestsellers_info_label = ttk.Label(
                info_frame,
                text=f"Total recipes: {len(BESTSELLERS_DATABASE)}",
                foreground='#666'
            )
            self.bestsellers_info_label.pack(anchor='w')

            self.refresh_bestsellers_table()

        except Exception as e:
            error_label = ttk.Label(
                bestsellers_frame,
                text=f"Error loading bestsellers: {str(e)}\nUse CLI version for full functionality.",
                font=('Arial', 11),
                foreground='red',
                justify=tk.CENTER
            )
            error_label.pack(expand=True)

    def refresh_bestsellers_table(self, *_):
        """Refresh the bestsellers recipes table."""
        if not hasattr(self, 'bestsellers_tree'):
            return

        try:
            from modules.bestsellers_recipes import list_by_category, get_categories, BESTSELLERS_DATABASE
            
            category = self.bestseller_category_var.get()
            
            # Clear existing items
            for item in self.bestsellers_tree.get_children():
                self.bestsellers_tree.delete(item)

            # Get recipes based on selected category
            if category == 'All':
                recipes_list = list(BESTSELLERS_DATABASE.items())
            else:
                recipes_list = list_by_category(category)

            # Populate table
            for key, data in recipes_list:
                self.bestsellers_tree.insert('', tk.END, values=(
                    key.replace('_', ' ').title(),
                    data.get('category', 'N/A').title(),
                    data.get('description', '')[:50],
                    f"${data.get('price', 0):.2f}"
                ), tags=(key,))  # Store original key as tag

            # Update info label
            self.bestsellers_info_label.config(text=f"Showing {len(recipes_list)} recipe(s)")

        except Exception as e:
            messagebox.showerror("Refresh Error", f"Error refreshing table: {str(e)}")

    def import_selected_bestseller(self):
        """Import selected bestseller recipe into main database."""
        if not hasattr(self, 'bestsellers_tree'):
            messagebox.showwarning("Selection Required", "Please select a recipe first.")
            return

        selection = self.bestsellers_tree.selection()
        if not selection:
            messagebox.showwarning("Selection Required", "Please select a recipe to import.")
            return

        try:
            # Get the recipe key from the tags
            item = self.bestsellers_tree.item(selection[0])
            recipe_key = item['tags'][0] if item['tags'] else None
            
            if not recipe_key:
                messagebox.showerror("Error", "Could not identify selected recipe.")
                return

            # Import the recipe
            if recipe_scaler.import_bestseller_recipe(recipe_key):
                messagebox.showinfo("Success", "Recipe imported into your database!")
                self.load_data()
                self.refresh_bestsellers_table()
            else:
                messagebox.showerror("Import Failed", "Could not import recipe. Please check the console for details.")

        except Exception as e:
            messagebox.showerror("Import Error", f"Error importing recipe: {str(e)}")


    def show_ingredients(self):
        """Show ingredients management interface."""
        self.clear_content()

        ingredients_frame = ttk.Frame(self.content_frame)
        ingredients_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            ingredients_frame,
            text="📦 Ingredient Management",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        # Placeholder content
        placeholder_label = ttk.Label(
            ingredients_frame,
            text="Ingredient management interface coming soon!\nUse the CLI version for full functionality.",
            font=('Arial', 12),
            justify=tk.CENTER
        )
        placeholder_label.pack(expand=True)

    def show_converter(self):
        """Show unit converter interface."""
        self.clear_content()

        converter_frame = ttk.Frame(self.content_frame)
        converter_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            converter_frame,
            text="⚖️ Unit Converter",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        # Placeholder content
        placeholder_label = ttk.Label(
            converter_frame,
            text="Unit converter interface coming soon!\nUse the CLI version for full functionality.",
            font=('Arial', 12),
            justify=tk.CENTER
        )
        placeholder_label.pack(expand=True)

    def show_batch_costing(self):
        """Show batch costing interface."""
        self.clear_content()

        batch_frame = ttk.Frame(self.content_frame)
        batch_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            batch_frame,
            text="📊 Batch Costing",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        # Placeholder content
        placeholder_label = ttk.Label(
            batch_frame,
            text="Batch costing interface coming soon!\nUse the CLI version for full functionality.",
            font=('Arial', 12),
            justify=tk.CENTER
        )
        placeholder_label.pack(expand=True)

    def show_nutrition(self):
        """Show nutrition database interface."""
        self.clear_content()

        nutrition_frame = ttk.Frame(self.content_frame)
        nutrition_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            nutrition_frame,
            text="🥗 Nutrition Database",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        # Placeholder content
        placeholder_label = ttk.Label(
            nutrition_frame,
            text="Nutrition database interface coming soon!\nUse the CLI version for full functionality.",
            font=('Arial', 12),
            justify=tk.CENTER
        )
        placeholder_label.pack(expand=True)

    def show_reports(self):
        """Show reports interface."""
        self.clear_content()

        reports_frame = ttk.Frame(self.content_frame)
        reports_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            reports_frame,
            text="📈 Reports & Analytics",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        # Placeholder content
        placeholder_label = ttk.Label(
            reports_frame,
            text="Reports interface coming soon!\nUse the CLI version for full functionality.",
            font=('Arial', 12),
            justify=tk.CENTER
        )
        placeholder_label.pack(expand=True)

    def show_settings(self):
        """Show settings interface."""
        self.clear_content()

        settings_frame = ttk.Frame(self.content_frame)
        settings_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(
            settings_frame,
            text="⚙️ Settings",
            font=('Arial', 16, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=20)

        # Placeholder content
        placeholder_label = ttk.Label(
            settings_frame,
            text="Settings interface coming soon!\nUse the CLI version for full functionality.",
            font=('Arial', 12),
            justify=tk.CENTER
        )
        placeholder_label.pack(expand=True)

    def show_analytics(self):
        """Show analytics and reports interface."""
        self.clear_content()
        analytics_engine.menu()

    def show_production(self):
        """Show production planning interface."""
        self.clear_content()
        production_planner.menu()

    def show_inventory(self):
        """Show inventory management interface."""
        self.clear_content()
        inventory_manager.menu()

    def show_suppliers(self):
        """Show supplier management interface."""
        self.clear_content()
        supplier_manager.menu()

    def show_waste(self):
        """Show waste tracking interface."""
        self.clear_content()
        waste_tracker.menu()

    def show_quality(self):
        """Show quality control interface."""
        self.clear_content()
        quality_control.menu()

    def show_payments(self):
        """Show payment integration interface."""
        self.clear_content()
        payment_integration.menu()

    def show_loyalty(self):
        """Show loyalty program interface."""
        self.clear_content()
        loyalty_program.menu()

    def show_marketing(self):
        """Show marketing tools interface."""
        self.clear_content()
        marketing_engine.menu()

    def show_notifications(self):
        """Show notifications interface."""
        self.clear_content()
        notifications.menu()

    def show_backup(self):
        """Show backup and restore interface."""
        self.clear_content()
        backup_restore.menu()

    def show_help(self):
        """Show help and documentation interface."""
        self.clear_content()
        help_system.menu()

    def show_remote_setup(self):
        """Show remote access setup interface."""
        self.clear_content()

        setup_frame = ttk.Frame(self.content_frame)
        setup_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Title
        title_label = ttk.Label(
            setup_frame,
            text="🌐 Remote Access Setup Guide",
            font=('Arial', 18, 'bold'),
            foreground='#8B4513'
        )
        title_label.pack(pady=(0, 20))

        # Create notebook for different setup tabs
        notebook = ttk.Notebook(setup_frame)
        notebook.pack(fill=tk.BOTH, expand=True)

        # Windows Setup Tab
        windows_frame = ttk.Frame(notebook)
        notebook.add(windows_frame, text="Windows Setup")

        # Linux Setup Tab
        linux_frame = ttk.Frame(notebook)
        notebook.add(linux_frame, text="Linux Setup")

        # Network Config Tab
        network_frame = ttk.Frame(notebook)
        notebook.add(network_frame, text="Network Config")

        # Security Tab
        security_frame = ttk.Frame(notebook)
        notebook.add(security_frame, text="Security")

        # Windows Setup Content
        self.create_windows_setup_tab(windows_frame)

        # Linux Setup Content
        self.create_linux_setup_tab(linux_frame)

        # Network Config Content
        self.create_network_config_tab(network_frame)

        # Security Content
        self.create_security_tab(security_frame)

    def create_windows_setup_tab(self, parent):
        """Create Windows setup instructions."""
        canvas = tk.Canvas(parent)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Title
        ttk.Label(scrollable_frame, text="🖥️ Windows Remote Access Setup",
                 font=('Arial', 14, 'bold')).pack(pady=(0, 20))

        # Step 1
        step_frame = ttk.LabelFrame(scrollable_frame, text="Step 1: Install Dependencies", padding=10)
        step_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(step_frame, text="Run the launcher to install Flask automatically:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')
        ttk.Label(step_frame, text="launch_remote_access.bat", font=('Courier', 10),
                 background='#f0f0f0', padding=5).pack(fill=tk.X, pady=(5, 0))

        # Step 2
        step_frame = ttk.LabelFrame(scrollable_frame, text="Step 2: Start Server", padding=10)
        step_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(step_frame, text="The launcher will start the web server automatically.",
                 font=('Arial', 10, 'bold')).pack(anchor='w')
        ttk.Label(step_frame, text="Access URLs will be displayed in the console.",
                 font=('Arial', 10)).pack(anchor='w', pady=(5, 0))

        # Step 3
        step_frame = ttk.LabelFrame(scrollable_frame, text="Step 3: Configure Network", padding=10)
        step_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(step_frame, text="For internet access, configure port forwarding:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')
        ttk.Label(step_frame, text="• Router admin → Port Forwarding → Port 5000 → Your PC's IP",
                 font=('Arial', 10)).pack(anchor='w', pady=(5, 0))

        # Status Check
        status_frame = ttk.LabelFrame(scrollable_frame, text="Server Status", padding=10)
        status_frame.pack(fill=tk.X, pady=(20, 10))

        ttk.Button(status_frame, text="Check Server Status",
                  command=self.check_server_status).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(status_frame, text="Open Web Interface",
                  command=self.open_web_interface).pack(side=tk.LEFT)

        self.status_label = ttk.Label(status_frame, text="Status: Not checked")
        self.status_label.pack(side=tk.LEFT, padx=(20, 0))

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_linux_setup_tab(self, parent):
        """Create Linux setup instructions."""
        canvas = tk.Canvas(parent)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Title
        ttk.Label(scrollable_frame, text="🐧 Linux (Pop!_OS) Remote Access Setup",
                 font=('Arial', 14, 'bold')).pack(pady=(0, 20))

        # Prerequisites
        prereq_frame = ttk.LabelFrame(scrollable_frame, text="Prerequisites", padding=10)
        prereq_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(prereq_frame, text="Ensure you have:", font=('Arial', 10, 'bold')).pack(anchor='w')
        prereq_text = """• Pop!_OS or Ubuntu-based Linux
• Sudo/admin privileges
• Internet connection
• Files copied to Linux machine"""
        ttk.Label(prereq_frame, text=prereq_text, font=('Courier', 9)).pack(anchor='w', pady=(5, 0))

        # Step 1
        step_frame = ttk.LabelFrame(scrollable_frame, text="Step 1: Run Setup Script", padding=10)
        step_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(step_frame, text="Navigate to bakery toolkit folder and run:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')
        commands = """cd /path/to/bakery_toolkit
chmod +x setup_linux_server.sh
./setup_linux_server.sh"""
        ttk.Label(step_frame, text=commands, font=('Courier', 9),
                 background='#f0f0f0', padding=5).pack(fill=tk.X, pady=(5, 0))

        # Step 2
        step_frame = ttk.LabelFrame(scrollable_frame, text="Step 2: Start Server", padding=10)
        step_frame.pack(fill=tk.X, pady=(0, 10))

        commands = """sudo systemctl start elnora-bakery
sudo systemctl enable elnora-bakery"""
        ttk.Label(step_frame, text="Enable and start the service:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')
        ttk.Label(step_frame, text=commands, font=('Courier', 9),
                 background='#f0f0f0', padding=5).pack(fill=tk.X, pady=(5, 0))

        # Step 3
        step_frame = ttk.LabelFrame(scrollable_frame, text="Step 3: Configure Router", padding=10)
        step_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(step_frame, text="Set up port forwarding for internet access:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')
        ttk.Label(step_frame, text="• Login to router admin panel (192.168.1.1)",
                 font=('Arial', 10)).pack(anchor='w', pady=(5, 0))
        ttk.Label(step_frame, text="• Forward port 5000 to your Linux machine's IP",
                 font=('Arial', 10)).pack(anchor='w')
        ttk.Label(step_frame, text="• Protocol: TCP",
                 font=('Arial', 10)).pack(anchor='w')

        # Diagnostics
        diag_frame = ttk.LabelFrame(scrollable_frame, text="Diagnostics", padding=10)
        diag_frame.pack(fill=tk.X, pady=(20, 10))

        ttk.Button(diag_frame, text="Run Network Diagnostics",
                  command=self.run_linux_diagnostics).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(diag_frame, text="Get Public IP",
                  command=self.get_public_ip).pack(side=tk.LEFT)

        self.linux_status_label = ttk.Label(diag_frame, text="")
        self.linux_status_label.pack(side=tk.LEFT, padx=(20, 0))

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_network_config_tab(self, parent):
        """Create network configuration instructions."""
        canvas = tk.Canvas(parent)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Title
        ttk.Label(scrollable_frame, text="🌐 Network Configuration Guide",
                 font=('Arial', 14, 'bold')).pack(pady=(0, 20))

        # IP Information
        ip_frame = ttk.LabelFrame(scrollable_frame, text="IP Address Information", padding=10)
        ip_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Button(ip_frame, text="Get Network Info",
                  command=self.show_network_info).pack(side=tk.LEFT, padx=(0, 10))

        self.network_info_text = tk.Text(ip_frame, height=6, width=60, font=('Courier', 9))
        self.network_info_text.pack(fill=tk.X, pady=(10, 0))
        self.network_info_text.insert(tk.END, "Click 'Get Network Info' to see your IP addresses...")

        # Port Forwarding Guide
        pf_frame = ttk.LabelFrame(scrollable_frame, text="Port Forwarding Setup", padding=10)
        pf_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(pf_frame, text="Common Router Port Forwarding Steps:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')

        steps = """1. Open browser and go to your router IP (usually 192.168.1.1)
2. Login with router admin credentials
3. Find 'Port Forwarding', 'Virtual Server', or 'NAT' settings
4. Add new rule:
   • External Port: 5000
   • Internal IP: [Your computer's local IP]
   • Internal Port: 5000
   • Protocol: TCP
5. Save settings and reboot router if required"""

        ttk.Label(pf_frame, text=steps, font=('Courier', 9),
                 background='#f0f0f0', padding=5).pack(fill=tk.X, pady=(5, 0))

        # Router Brand Help
        router_frame = ttk.LabelFrame(scrollable_frame, text="Router-Specific Help", padding=10)
        router_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(router_frame, text="Select your router brand for specific instructions:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')

        router_var = tk.StringVar()
        router_combo = ttk.Combobox(router_frame, textvariable=router_var,
                                   values=["TP-Link", "Netgear", "ASUS", "Linksys", "D-Link", "Other"])
        router_combo.pack(pady=(5, 0))
        router_combo.bind('<<ComboboxSelected>>', lambda e: self.show_router_help(router_var.get(), router_frame))

        self.router_help_text = tk.Text(router_frame, height=8, width=60, font=('Courier', 9))
        self.router_help_text.pack(fill=tk.X, pady=(10, 0))
        self.router_help_text.insert(tk.END, "Select a router brand above for specific setup instructions...")

        # Testing
        test_frame = ttk.LabelFrame(scrollable_frame, text="Test Configuration", padding=10)
        test_frame.pack(fill=tk.X, pady=(20, 10))

        ttk.Button(test_frame, text="Test Local Connection",
                  command=self.test_local_connection).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(test_frame, text="Test Remote Connection",
                  command=self.test_remote_connection).pack(side=tk.LEFT)

        self.test_result_label = ttk.Label(test_frame, text="")
        self.test_result_label.pack(side=tk.LEFT, padx=(20, 0))

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_security_tab(self, parent):
        """Create security configuration instructions."""
        canvas = tk.Canvas(parent)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Title
        ttk.Label(scrollable_frame, text="🔒 Security Configuration",
                 font=('Arial', 14, 'bold')).pack(pady=(0, 20))

        # Critical Security Steps
        critical_frame = ttk.LabelFrame(scrollable_frame, text="🚨 CRITICAL - Do These FIRST", padding=10)
        critical_frame.pack(fill=tk.X, pady=(0, 10))

        steps = """1. CHANGE DEFAULT PASSWORD IMMEDIATELY
   • Login with admin/admin
   • Go to Employee Management → Change Password
   • Create strong, unique password

2. ENABLE HTTPS (SSL)
   • Self-signed certificate is included for testing
   • For production: Get free SSL from Let's Encrypt

3. CONFIGURE FIREWALL
   • Windows: Port 5000 is auto-configured
   • Linux: UFW rules are auto-configured"""

        ttk.Label(critical_frame, text=steps, font=('Courier', 9),
                 background='#ffeaa7', foreground='#d63031', padding=5).pack(fill=tk.X)

        # Password Security
        pass_frame = ttk.LabelFrame(scrollable_frame, text="Password Security", padding=10)
        pass_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(pass_frame, text="Strong password requirements:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')

        requirements = """• At least 12 characters long
• Mix of uppercase and lowercase letters
• Include numbers and special characters
• Not based on personal information
• Use password manager for storage"""

        ttk.Label(pass_frame, text=requirements, font=('Courier', 9)).pack(anchor='w', pady=(5, 0))

        # Network Security
        netsec_frame = ttk.LabelFrame(scrollable_frame, text="Network Security", padding=10)
        netsec_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(netsec_frame, text="Additional security measures:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')

        measures = """• Use VPN for additional encryption
• Restrict access to specific IP ranges
• Enable two-factor authentication (future feature)
• Keep server and router firmware updated
• Monitor access logs regularly
• Use domain name instead of IP address"""

        ttk.Label(netsec_frame, text=measures, font=('Courier', 9)).pack(anchor='w', pady=(5, 0))

        # SSL Certificate Setup
        ssl_frame = ttk.LabelFrame(scrollable_frame, text="SSL Certificate Setup", padding=10)
        ssl_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(ssl_frame, text="For production SSL certificates:",
                 font=('Arial', 10, 'bold')).pack(anchor='w')

        ssl_steps = """1. Get domain name (recommended)
2. Install certbot: sudo apt install certbot
3. Run: sudo certbot certonly --standalone -d yourdomain.com
4. Update web_server.py with certificate paths
5. Restart server"""

        ttk.Label(ssl_frame, text=ssl_steps, font=('Courier', 9),
                 background='#f0f0f0', padding=5).pack(fill=tk.X, pady=(5, 0))

        # Security Checklist
        checklist_frame = ttk.LabelFrame(scrollable_frame, text="Security Checklist", padding=10)
        checklist_frame.pack(fill=tk.X, pady=(20, 10))

        checklist_items = [
            "Changed default admin password",
            "Enabled HTTPS/SSL encryption",
            "Configured firewall rules",
            "Set up port forwarding securely",
            "Created individual user accounts",
            "Enabled regular backups",
            "Set up monitoring/logging"
        ]

        self.checklist_vars = []
        for item in checklist_items:
            var = tk.BooleanVar()
            self.checklist_vars.append(var)
            ttk.Checkbutton(checklist_frame, text=item, variable=var).pack(anchor='w')

        ttk.Button(checklist_frame, text="Save Security Settings",
                  command=self.save_security_checklist).pack(pady=(10, 0))

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def check_server_status(self):
        """Check if the web server is running."""
        try:
            import requests
            response = requests.get("http://localhost:5000", timeout=5)
            if response.status_code == 200:
                self.status_label.config(text="Status: ✅ Running on localhost:5000")
            else:
                self.status_label.config(text=f"Status: ⚠️ Running (HTTP {response.status_code})")
        except ImportError:
            self.status_label.config(text="Status: ❓ Install requests to check status")
        except:
            self.status_label.config(text="Status: ❌ Not running")

    def open_web_interface(self):
        """Open the web interface in default browser."""
        import webbrowser
        try:
            webbrowser.open("http://localhost:5000")
            messagebox.showinfo("Web Interface", "Opened web interface in browser")
        except:
            messagebox.showerror("Error", "Could not open web browser")

    def run_linux_diagnostics(self):
        """Run Linux network diagnostics."""
        messagebox.showinfo("Linux Diagnostics",
                          "Run './diagnostics.sh' on your Linux machine for network diagnostics.")

    def get_public_ip(self):
        """Get and display public IP address."""
        try:
            import requests
            response = requests.get("https://api.ipify.org", timeout=5)
            public_ip = response.text.strip()
            self.linux_status_label.config(text=f"Public IP: {public_ip}")
            messagebox.showinfo("Public IP", f"Your public IP address is: {public_ip}")
        except:
            self.linux_status_label.config(text="Could not get public IP")
            messagebox.showerror("Error", "Could not retrieve public IP address")

    def show_network_info(self):
        """Show network information."""
        import socket
        import subprocess

        try:
            # Get local IP
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)

            # Try to get network info
            info = f"Hostname: {hostname}\n"
            info += f"Local IP: {local_ip}\n"

            # Get network interfaces (cross-platform)
            try:
                import psutil
                interfaces = psutil.net_if_addrs()
                info += "\nNetwork Interfaces:\n"
                for interface_name, interface_addresses in interfaces.items():
                    info += f"{interface_name}:\n"
                    for address in interface_addresses:
                        if address.family.name == 'AF_INET':
                            info += f"  IPv4: {address.address}\n"
            except ImportError:
                info += "\nInstall 'psutil' for detailed interface information\n"

            self.network_info_text.delete(1.0, tk.END)
            self.network_info_text.insert(tk.END, info)

        except Exception as e:
            self.network_info_text.delete(1.0, tk.END)
            self.network_info_text.insert(tk.END, f"Error getting network info: {str(e)}")

    def show_router_help(self, router_brand, parent):
        """Show router-specific port forwarding help."""
        help_text = {
            "TP-Link": """1. Login to router admin
2. Go to: Advanced → NAT Forwarding → Port Forwarding
3. Add rule:
   • Service Name: ELNORA Bakery
   • External Port: 5000
   • Internal IP: [Your PC's IP]
   • Internal Port: 5000
   • Protocol: TCP""",

            "Netgear": """1. Login to router admin
2. Go to: Advanced → Advanced Setup → Port Forwarding
3. Add Custom Service:
   • Service Name: ELNORA Bakery
   • Service Type: TCP
   • External Port: 5000
   • Internal IP: [Your PC's IP]""",

            "ASUS": """1. Login to router admin
2. Go to: Advanced Settings → WAN → Port Forwarding
3. Add profile:
   • Service Name: ELNORA Bakery
   • External Port: 5000
   • Internal IP: [Your PC's IP]
   • Protocol: TCP""",

            "Linksys": """1. Login to router admin
2. Go to: Security → Apps and Gaming → Port Range Forwarding
3. Add rule:
   • Application: ELNORA Bakery
   • Start Port: 5000
   • End Port: 5000
   • Protocol: TCP
   • To IP Address: [Your PC's IP]""",

            "D-Link": """1. Login to router admin
2. Go to: Advanced → Port Forwarding
3. Add rule:
   • Name: ELNORA Bakery
   • External Port: 5000
   • Internal IP: [Your PC's IP]
   • Internal Port: 5000
   • Protocol: TCP"""
        }

        text = help_text.get(router_brand, "Generic instructions:\n1. Login to router admin\n2. Find Port Forwarding settings\n3. Forward external port 5000 to your PC's local IP\n4. Protocol: TCP")
        self.router_help_text.delete(1.0, tk.END)
        self.router_help_text.insert(tk.END, text)

    def test_local_connection(self):
        """Test local server connection."""
        try:
            import requests
            response = requests.get("http://localhost:5000", timeout=5)
            self.test_result_label.config(text=f"Local: ✅ HTTP {response.status_code}")
        except ImportError:
            self.test_result_label.config(text="Local: ❓ Install requests to test")
        except:
            self.test_result_label.config(text="Local: ❌ Connection failed")

    def test_remote_connection(self):
        """Test remote server connection."""
        try:
            import requests
            # Try to get public IP and test
            ip_response = requests.get("https://api.ipify.org", timeout=5)
            public_ip = ip_response.text.strip()

            # Test HTTPS first, then HTTP
            try:
                response = requests.get(f"https://{public_ip}:5000", timeout=10, verify=False)
                self.test_result_label.config(text=f"Remote: ✅ HTTPS {response.status_code}")
            except:
                try:
                    response = requests.get(f"http://{public_ip}:5000", timeout=10)
                    self.test_result_label.config(text=f"Remote: ⚠️ HTTP {response.status_code} (HTTPS recommended)")
                except:
                    self.test_result_label.config(text="Remote: ❌ Connection failed")
        except:
            self.test_result_label.config(text="Remote: ❓ Could not determine public IP")

    def save_security_checklist(self):
        """Save security checklist status."""
        completed = sum(1 for var in self.checklist_vars if var.get())
        total = len(self.checklist_vars)

        if completed == total:
            messagebox.showinfo("Security Checklist", "🎉 All security items completed!")
        else:
            messagebox.showwarning("Security Checklist",
                                 f"⚠️ {completed}/{total} security items completed.\n"
                                 "Please complete remaining items for optimal security.")


def main():
    """Main function to run the GUI."""
    root = tk.Tk()

    # Set up styles
    style = ttk.Style()
    style.configure('Header.TFrame', background='#8B4513')
    style.configure('Nav.TFrame', background='#f8f8f8')
    style.configure('Nav.TButton', font=('Arial', 10), padding=5)

    # Create and run the application
    app = BakeryGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()