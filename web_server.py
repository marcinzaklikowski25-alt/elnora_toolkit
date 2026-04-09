"""
Remote Access Server for ELNORA Bakery Toolkit
Provides web-based remote access to the bakery management system
"""

import os
import sys
import json
import hashlib
from datetime import datetime
from flask import Flask, request, jsonify, render_template_string, session, redirect, url_for
from flask_session import Session
import secrets

# Add the modules directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'modules'))

from modules import (
    employee_manager,
    order_manager,
    customer_manager,
    recipe_scaler,
    inventory_manager,
    production_planner,
    analytics_engine,
    supplier_manager,
    waste_tracker,
    quality_control,
    payment_integration,
    loyalty_program,
    marketing_engine,
    notifications,
    help_system,
    utils
)

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

# HTML Templates
LOGIN_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>ELNORA Bakery - Remote Access</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f0f0f0; margin: 0; padding: 20px; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .header { text-align: center; color: #8B4513; margin-bottom: 30px; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input { width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 4px; }
        button { background: #8B4513; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #654321; }
        .error { color: red; margin-top: 10px; }
        .warning { background: #fff3cd; border: 1px solid #ffeaa7; color: #856404; padding: 10px; border-radius: 4px; margin-bottom: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏪 ELNORA BAKERY</h1>
            <h2>Remote Operations Toolkit</h2>
        </div>

        {% if warning %}
        <div class="warning">
            <strong>🔐 Security Warning:</strong> {{ warning }}
        </div>
        {% endif %}

        <form method="POST">
            <div class="form-group">
                <label>Username or RFID:</label>
                <input type="text" name="identifier" required>
                <small>Format: username or rfid:TAG</small>
            </div>

            <div class="form-group">
                <label>Password:</label>
                <input type="password" name="password" required>
                <small>Leave blank for RFID authentication</small>
            </div>

            <button type="submit">Login</button>

            {% if error %}
            <div class="error">{{ error }}</div>
            {% endif %}
        </form>
    </div>
</body>
</html>
"""

DASHBOARD_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>ELNORA Bakery - Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f0f0f0; margin: 0; padding: 20px; }
        .container { max-width: 1200px; margin: 0 auto; }
        .header { background: #8B4513; color: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
        .user-info { float: right; font-size: 14px; }
        .menu-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 15px; margin-bottom: 20px; }
        .menu-item { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); text-decoration: none; color: #333; display: block; transition: transform 0.2s; }
        .menu-item:hover { transform: translateY(-2px); box-shadow: 0 4px 10px rgba(0,0,0,0.15); }
        .menu-icon { font-size: 24px; margin-bottom: 10px; }
        .menu-title { font-weight: bold; margin-bottom: 5px; }
        .menu-desc { font-size: 14px; color: #666; }
        .logout { background: #dc3545; color: white; padding: 10px 20px; text-decoration: none; border-radius: 4px; float: right; margin-top: 10px; }
        .logout:hover { background: #c82333; }
        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-bottom: 20px; }
        .stat-card { background: white; padding: 15px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); text-align: center; }
        .stat-number { font-size: 24px; font-weight: bold; color: #8B4513; }
        .stat-label { color: #666; margin-top: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏪 ELNORA BAKERY - Remote Dashboard</h1>
            <div class="user-info">
                Logged in as {{ user.full_name }} ({{ user.role }})<br>
                {{ current_time }}
            </div>
            <a href="{{ url_for('logout') }}" class="logout">Logout</a>
        </div>

        <div class="stats">
            <div class="stat-card">
                <div class="stat-number">{{ stats.orders }}</div>
                <div class="stat-label">Active Orders</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{{ stats.customers }}</div>
                <div class="stat-label">Customers</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{{ stats.recipes }}</div>
                <div class="stat-label">Recipes</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{{ stats.employees }}</div>
                <div class="stat-label">Employees</div>
            </div>
        </div>

        <div class="menu-grid">
            {% for item in menu_items %}
            <a href="{{ item.url }}" class="menu-item">
                <div class="menu-icon">{{ item.icon }}</div>
                <div class="menu-title">{{ item.title }}</div>
                <div class="menu-desc">{{ item.description }}</div>
            </a>
            {% endfor %}
        </div>
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        identifier = request.form.get('identifier', '').strip()
        password = request.form.get('password', '')

        if not identifier:
            return render_template_string(LOGIN_TEMPLATE, error="Username or RFID is required.")

        # Check for RFID format
        if identifier.lower().startswith('rfid:'):
            tag = identifier.split(':', 1)[1].strip()
            employee = employee_manager.find_employee_by_rfid(tag)
            if not employee:
                return render_template_string(LOGIN_TEMPLATE, error="RFID tag not recognized.")
        else:
            employee = employee_manager.find_employee_by_username(identifier)
            if not employee:
                return render_template_string(LOGIN_TEMPLATE, error="Username not found.")
            if not employee_manager.verify_password(employee.get('password_hash', ''), password):
                return render_template_string(LOGIN_TEMPLATE, error="Invalid password.")

        if employee.get('status') != 'active':
            return render_template_string(LOGIN_TEMPLATE, error="Employee account is not active.")

        session['user'] = employee

        # Check for default admin password
        warning = None
        if (employee.get('username') == 'admin' and
            employee_manager.verify_password(employee.get('password_hash', ''), 'admin')):
            warning = "The default admin/admin account is still active! Please change the password immediately for security."

        return render_template_string(LOGIN_TEMPLATE, warning=warning, error="Login successful! Redirecting...")

    return render_template_string(LOGIN_TEMPLATE)

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    user = session['user']

    # Get stats
    stats = {
        'orders': len(order_manager.load_orders()),
        'customers': len(customer_manager.load_customers()),
        'recipes': len(recipe_scaler.load_recipes()),
        'employees': len(employee_manager.load_employees())
    }

    # Build menu items based on role
    role = user.get('role', 'employee')
    menu_items = []

    if role in ['admin', 'manager']:
        menu_items.extend([
            {'icon': '📝', 'title': 'Orders', 'description': 'Manage customer orders', 'url': '/orders'},
            {'icon': '👥', 'title': 'Customers', 'description': 'Customer database', 'url': '/customers'},
            {'icon': '🍞', 'title': 'Recipes', 'description': 'Recipe management', 'url': '/recipes'},
            {'icon': '🏭', 'title': 'Production', 'description': 'Production planning', 'url': '/production'},
            {'icon': '📦', 'title': 'Inventory', 'description': 'Stock management', 'url': '/inventory'},
            {'icon': '📊', 'title': 'Analytics', 'description': 'Reports & analytics', 'url': '/analytics'},
            {'icon': '🏪', 'title': 'Suppliers', 'description': 'Vendor management', 'url': '/suppliers'},
            {'icon': '✅', 'title': 'Quality', 'description': 'Quality control', 'url': '/quality'},
            {'icon': '👤', 'title': 'Employees', 'description': 'Staff management', 'url': '/employees'},
            {'icon': '🔔', 'title': 'Notifications', 'description': 'System alerts', 'url': '/notifications'},
        ])

    menu_items.extend([
        {'icon': '❓', 'title': 'Help', 'description': 'Documentation', 'url': '/help'},
    ])

    return render_template_string(DASHBOARD_TEMPLATE,
                                user=user,
                                stats=stats,
                                menu_items=menu_items,
                                current_time=datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/api/orders')
def api_orders():
    if 'user' not in session:
        return jsonify({'error': 'Not authenticated'}), 401

    orders = order_manager.load_orders()
    return jsonify(orders)

@app.route('/api/customers')
def api_customers():
    if 'user' not in session:
        return jsonify({'error': 'Not authenticated'}), 401

    customers = customer_manager.load_customers()
    return jsonify(customers)

@app.route('/api/inventory')
def api_inventory():
    if 'user' not in session:
        return jsonify({'error': 'Not authenticated'}), 401

    inventory = inventory_manager.load_inventory()
    return jsonify(inventory)

@app.route('/orders')
def orders():
    if 'user' not in session:
        return redirect(url_for('login'))

    orders = order_manager.load_orders()
    return f"<h1>Orders ({len(orders)})</h1><pre>{json.dumps(orders, indent=2)}</pre><a href='/dashboard'>Back</a>"

@app.route('/customers')
def customers():
    if 'user' not in session:
        return redirect(url_for('login'))

    customers = customer_manager.load_customers()
    return f"<h1>Customers ({len(customers)})</h1><pre>{json.dumps(customers, indent=2)}</pre><a href='/dashboard'>Back</a>"

@app.route('/inventory')
def inventory():
    if 'user' not in session:
        return redirect(url_for('login'))

    inventory = inventory_manager.load_inventory()
    return f"<h1>Inventory</h1><pre>{json.dumps(inventory, indent=2)}</pre><a href='/dashboard'>Back</a>"

@app.route('/analytics')
def analytics():
    if 'user' not in session:
        return redirect(url_for('login'))

    # Get basic analytics
    orders = order_manager.load_orders()
    customers = customer_manager.load_customers()
    recipes = recipe_scaler.load_recipes()

    analytics_data = {
        'total_orders': len(orders),
        'total_customers': len(customers),
        'total_recipes': len(recipes),
        'active_orders': len([o for o in orders if o.get('status') == 'pending'])
    }

    return f"<h1>Analytics Dashboard</h1><pre>{json.dumps(analytics_data, indent=2)}</pre><a href='/dashboard'>Back</a>"

@app.route('/help')
def help():
    if 'user' not in session:
        return redirect(url_for('login'))

    return """
    <h1>ELNORA Bakery - Help & Documentation</h1>
    <h2>Remote Access Features</h2>
    <ul>
        <li>Web-based dashboard for remote management</li>
        <li>Real-time data access from anywhere</li>
        <li>Role-based access control</li>
        <li>Secure authentication</li>
    </ul>
    <h2>Security Notes</h2>
    <ul>
        <li>Change default admin password immediately</li>
        <li>Use strong passwords for all accounts</li>
        <li>Enable HTTPS for production use</li>
    </ul>
    <a href='/dashboard'>Back to Dashboard</a>
    """

if __name__ == '__main__':
    print("🚀 Starting ELNORA Bakery Remote Access Server...")
    print("📡 Access from any device at: http://YOUR_IP_ADDRESS:5000")
    print("⚠️  For security, consider using HTTPS in production")
    print("🔐 Remember to change the default admin password!")

    # Ensure data directories exist
    utils.ensure_directories_and_files()

    app.run(host='0.0.0.0', port=5000, debug=False)