"""
MySQL Database Schema and Connection Utilities for Elnora Bakery Toolkit
=========================================================================

This module provides database connectivity and schema definitions for migrating
from JSON file storage to MySQL database for improved performance and scalability.
"""

import mysql.connector
from mysql.connector import pooling
import json
import os
from datetime import datetime, date
import logging
from contextlib import contextmanager
import time

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'bakery_user',
    'password': 'bakery_password',
    'database': 'elnora_bakery',
    'port': 3306,
    'autocommit': True,
    'pool_name': 'bakery_pool',
    'pool_size': 5,
    'connect_timeout': 10
}

# Connection pool
connection_pool = None

def initialize_connection_pool():
    """Initialize the MySQL connection pool."""
    global connection_pool
    try:
        connection_pool = mysql.connector.pooling.MySQLConnectionPool(**DB_CONFIG)
        print("✅ Database connection pool initialized successfully")
        return True
    except mysql.connector.Error as err:
        print(f"❌ Database connection failed: {err}")
        return False

def get_connection():
    """Get a connection from the pool."""
    global connection_pool
    if connection_pool is None:
        if not initialize_connection_pool():
            raise Exception("Failed to initialize database connection pool")
    return connection_pool.get_connection()

@contextmanager
def get_db_connection():
    """Context manager for database connections."""
    conn = None
    try:
        conn = get_connection()
        yield conn
    finally:
        if conn:
            conn.close()

def execute_query(query, params=None, fetch=True):
    """Execute a database query with error handling and retry logic."""
    max_retries = 3
    for attempt in range(max_retries):
        try:
            with get_db_connection() as conn:
                cursor = conn.cursor(dictionary=True)
                cursor.execute(query, params or ())

                if fetch:
                    result = cursor.fetchall()
                    cursor.close()
                    return result
                else:
                    conn.commit()
                    affected_rows = cursor.rowcount
                    cursor.close()
                    return affected_rows

        except mysql.connector.Error as err:
            if attempt == max_retries - 1:
                print(f"❌ Database query failed after {max_retries} attempts: {err}")
                raise err
            print(f"⚠️  Database query attempt {attempt + 1} failed, retrying...")
            time.sleep(0.5 * (attempt + 1))  # Exponential backoff

def create_database_schema():
    """Create all necessary database tables."""

    tables = {

        # Core business entities
        'employees': """
            CREATE TABLE IF NOT EXISTS employees (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                full_name VARCHAR(100) NOT NULL,
                role ENUM('admin', 'manager', 'chef', 'server', 'cashier') NOT NULL,
                email VARCHAR(100),
                phone VARCHAR(20),
                status ENUM('active', 'inactive', 'suspended') DEFAULT 'active',
                password_hash VARCHAR(255) NOT NULL,
                rfid_tag VARCHAR(50),
                date_added DATE NOT NULL,
                total_hours DECIMAL(8,2) DEFAULT 0.00,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                INDEX idx_username (username),
                INDEX idx_role (role),
                INDEX idx_status (status)
            )
        """,

        'customers': """
            CREATE TABLE IF NOT EXISTS customers (
                id INT AUTO_INCREMENT PRIMARY KEY,
                first_name VARCHAR(50) NOT NULL,
                last_name VARCHAR(50) NOT NULL,
                email VARCHAR(100) UNIQUE,
                phone VARCHAR(20),
                address TEXT,
                city VARCHAR(50),
                state VARCHAR(50),
                zip_code VARCHAR(10),
                date_of_birth DATE,
                loyalty_points INT DEFAULT 0,
                total_spent DECIMAL(10,2) DEFAULT 0.00,
                last_visit DATE,
                preferred_contact ENUM('email', 'phone', 'sms') DEFAULT 'email',
                marketing_opt_in BOOLEAN DEFAULT TRUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                INDEX idx_email (email),
                INDEX idx_phone (phone),
                INDEX idx_loyalty_points (loyalty_points),
                INDEX idx_last_visit (last_visit)
            )
        """,

        'suppliers': """
            CREATE TABLE IF NOT EXISTS suppliers (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                contact_person VARCHAR(100),
                email VARCHAR(100),
                phone VARCHAR(20),
                address TEXT,
                payment_terms VARCHAR(50),
                delivery_days VARCHAR(100),
                rating DECIMAL(3,2) DEFAULT 0.00,
                status ENUM('active', 'inactive') DEFAULT 'active',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                INDEX idx_name (name),
                INDEX idx_status (status),
                INDEX idx_rating (rating)
            )
        """,

        # Products and inventory
        'ingredients': """
            CREATE TABLE IF NOT EXISTS ingredients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) UNIQUE NOT NULL,
                category VARCHAR(50),
                unit VARCHAR(20) DEFAULT 'g',
                cost_per_unit DECIMAL(8,4) DEFAULT 0.0000,
                supplier_id INT,
                minimum_stock DECIMAL(10,2) DEFAULT 0.00,
                maximum_stock DECIMAL(10,2) DEFAULT 0.00,
                shelf_life_days INT,
                storage_requirements VARCHAR(100),
                allergens TEXT,
                nutrition_calories DECIMAL(8,2) DEFAULT 0.00,
                nutrition_protein DECIMAL(8,2) DEFAULT 0.00,
                nutrition_fat DECIMAL(8,2) DEFAULT 0.00,
                nutrition_carbs DECIMAL(8,2) DEFAULT 0.00,
                nutrition_fiber DECIMAL(8,2) DEFAULT 0.00,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (supplier_id) REFERENCES suppliers(id) ON DELETE SET NULL,
                INDEX idx_name (name),
                INDEX idx_category (category),
                INDEX idx_supplier (supplier_id)
            )
        """,

        'inventory': """
            CREATE TABLE IF NOT EXISTS inventory (
                id INT AUTO_INCREMENT PRIMARY KEY,
                ingredient_id INT NOT NULL,
                quantity DECIMAL(10,2) NOT NULL DEFAULT 0.00,
                unit VARCHAR(20) DEFAULT 'g',
                location VARCHAR(50),
                batch_number VARCHAR(50),
                expiry_date DATE,
                purchase_date DATE,
                purchase_price DECIMAL(8,4) DEFAULT 0.0000,
                supplier_id INT,
                status ENUM('available', 'expired', 'damaged', 'reserved') DEFAULT 'available',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (ingredient_id) REFERENCES ingredients(id) ON DELETE CASCADE,
                FOREIGN KEY (supplier_id) REFERENCES suppliers(id) ON DELETE SET NULL,
                INDEX idx_ingredient (ingredient_id),
                INDEX idx_status (status),
                INDEX idx_expiry (expiry_date),
                INDEX idx_location (location)
            )
        """,

        'recipes': """
            CREATE TABLE IF NOT EXISTS recipes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) UNIQUE NOT NULL,
                description TEXT,
                category VARCHAR(50),
                yield_quantity INT DEFAULT 1,
                yield_unit VARCHAR(20) DEFAULT 'servings',
                preparation_time INT, -- in minutes
                cooking_time INT, -- in minutes
                instructions TEXT,
                base_price DECIMAL(6,2) DEFAULT 0.00,
                cost_per_serving DECIMAL(6,2) DEFAULT 0.00,
                source VARCHAR(50) DEFAULT 'manual',
                is_active BOOLEAN DEFAULT TRUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                INDEX idx_name (name),
                INDEX idx_category (category),
                INDEX idx_active (is_active)
            )
        """,

        'recipe_ingredients': """
            CREATE TABLE IF NOT EXISTS recipe_ingredients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                recipe_id INT NOT NULL,
                ingredient_id INT NOT NULL,
                amount DECIMAL(8,2) NOT NULL,
                unit VARCHAR(20) DEFAULT 'g',
                is_optional BOOLEAN DEFAULT FALSE,
                notes TEXT,
                FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE CASCADE,
                FOREIGN KEY (ingredient_id) REFERENCES ingredients(id) ON DELETE CASCADE,
                UNIQUE KEY unique_recipe_ingredient (recipe_id, ingredient_id),
                INDEX idx_recipe (recipe_id),
                INDEX idx_ingredient (ingredient_id)
            )
        """,

        # Orders and transactions
        'orders': """
            CREATE TABLE IF NOT EXISTS orders (
                id INT AUTO_INCREMENT PRIMARY KEY,
                order_number VARCHAR(20) UNIQUE NOT NULL,
                customer_id INT,
                employee_id INT,
                order_type ENUM('dine_in', 'takeout', 'delivery', 'catering') DEFAULT 'dine_in',
                status ENUM('pending', 'confirmed', 'preparing', 'ready', 'delivered', 'cancelled') DEFAULT 'pending',
                table_number VARCHAR(10),
                delivery_address TEXT,
                delivery_fee DECIMAL(6,2) DEFAULT 0.00,
                subtotal DECIMAL(8,2) DEFAULT 0.00,
                tax_amount DECIMAL(8,2) DEFAULT 0.00,
                discount_amount DECIMAL(8,2) DEFAULT 0.00,
                total_amount DECIMAL(8,2) DEFAULT 0.00,
                order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                required_date DATETIME,
                delivery_date DATETIME,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE SET NULL,
                FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE SET NULL,
                INDEX idx_order_number (order_number),
                INDEX idx_customer (customer_id),
                INDEX idx_employee (employee_id),
                INDEX idx_status (status),
                INDEX idx_order_date (order_date),
                INDEX idx_required_date (required_date)
            )
        """,

        'order_items': """
            CREATE TABLE IF NOT EXISTS order_items (
                id INT AUTO_INCREMENT PRIMARY KEY,
                order_id INT NOT NULL,
                recipe_id INT,
                item_name VARCHAR(100) NOT NULL,
                quantity INT NOT NULL DEFAULT 1,
                unit_price DECIMAL(6,2) NOT NULL,
                total_price DECIMAL(6,2) NOT NULL,
                special_instructions TEXT,
                status ENUM('pending', 'preparing', 'ready', 'served') DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE,
                FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE SET NULL,
                INDEX idx_order (order_id),
                INDEX idx_recipe (recipe_id),
                INDEX idx_status (status)
            )
        """,

        'payments': """
            CREATE TABLE IF NOT EXISTS payments (
                id INT AUTO_INCREMENT PRIMARY KEY,
                order_id INT,
                customer_id INT,
                amount DECIMAL(8,2) NOT NULL,
                payment_method ENUM('cash', 'credit_card', 'debit_card', 'gift_card', 'check', 'online') NOT NULL,
                payment_status ENUM('pending', 'completed', 'failed', 'refunded') DEFAULT 'pending',
                transaction_id VARCHAR(100),
                card_last_four VARCHAR(4),
                tip_amount DECIMAL(6,2) DEFAULT 0.00,
                payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                processed_by INT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE SET NULL,
                FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE SET NULL,
                FOREIGN KEY (processed_by) REFERENCES employees(id) ON DELETE SET NULL,
                INDEX idx_order (order_id),
                INDEX idx_customer (customer_id),
                INDEX idx_payment_date (payment_date),
                INDEX idx_status (payment_status)
            )
        """,

        # Production and quality
        'production_schedule': """
            CREATE TABLE IF NOT EXISTS production_schedule (
                id INT AUTO_INCREMENT PRIMARY KEY,
                recipe_id INT NOT NULL,
                scheduled_date DATE NOT NULL,
                scheduled_time TIME,
                quantity INT NOT NULL,
                status ENUM('scheduled', 'in_progress', 'completed', 'cancelled') DEFAULT 'scheduled',
                assigned_to INT,
                priority ENUM('low', 'medium', 'high', 'urgent') DEFAULT 'medium',
                notes TEXT,
                completed_at TIMESTAMP NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE CASCADE,
                FOREIGN KEY (assigned_to) REFERENCES employees(id) ON DELETE SET NULL,
                INDEX idx_recipe (recipe_id),
                INDEX idx_date (scheduled_date),
                INDEX idx_status (status),
                INDEX idx_assigned (assigned_to),
                INDEX idx_priority (priority)
            )
        """,

        'batch_history': """
            CREATE TABLE IF NOT EXISTS batch_history (
                id INT AUTO_INCREMENT PRIMARY KEY,
                recipe_id INT NOT NULL,
                batch_number VARCHAR(50) UNIQUE,
                production_date DATE NOT NULL,
                quantity_produced INT NOT NULL,
                quantity_wasted INT DEFAULT 0,
                cost_of_ingredients DECIMAL(8,2) DEFAULT 0.00,
                labor_cost DECIMAL(8,2) DEFAULT 0.00,
                overhead_cost DECIMAL(8,2) DEFAULT 0.00,
                total_cost DECIMAL(8,2) DEFAULT 0.00,
                cost_per_unit DECIMAL(6,2) DEFAULT 0.00,
                produced_by INT,
                quality_rating DECIMAL(3,2),
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE CASCADE,
                FOREIGN KEY (produced_by) REFERENCES employees(id) ON DELETE SET NULL,
                INDEX idx_recipe (recipe_id),
                INDEX idx_date (production_date),
                INDEX idx_batch (batch_number),
                INDEX idx_produced_by (produced_by)
            )
        """,

        'quality_control': """
            CREATE TABLE IF NOT EXISTS quality_control (
                id INT AUTO_INCREMENT PRIMARY KEY,
                batch_id INT,
                check_type ENUM('raw_materials', 'in_process', 'finished_product', 'packaging', 'storage') NOT NULL,
                check_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                checked_by INT,
                temperature DECIMAL(5,2),
                ph_level DECIMAL(4,2),
                moisture_content DECIMAL(5,2),
                visual_inspection TEXT,
                microbiological_test TEXT,
                chemical_test TEXT,
                overall_rating ENUM('excellent', 'good', 'acceptable', 'poor', 'failed') DEFAULT 'acceptable',
                corrective_actions TEXT,
                approved BOOLEAN DEFAULT TRUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (batch_id) REFERENCES batch_history(id) ON DELETE SET NULL,
                FOREIGN KEY (checked_by) REFERENCES employees(id) ON DELETE SET NULL,
                INDEX idx_batch (batch_id),
                INDEX idx_date (check_date),
                INDEX idx_rating (overall_rating),
                INDEX idx_approved (approved)
            )
        """,

        # Waste tracking and analytics
        'waste_tracking': """
            CREATE TABLE IF NOT EXISTS waste_tracking (
                id INT AUTO_INCREMENT PRIMARY KEY,
                ingredient_id INT,
                recipe_id INT,
                waste_date DATE NOT NULL,
                quantity DECIMAL(10,2) NOT NULL,
                unit VARCHAR(20) DEFAULT 'g',
                reason ENUM('expired', 'damaged', 'over_produced', 'spillage', 'contamination', 'other') NOT NULL,
                cost_value DECIMAL(8,2) DEFAULT 0.00,
                reported_by INT,
                location VARCHAR(50),
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (ingredient_id) REFERENCES ingredients(id) ON DELETE SET NULL,
                FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE SET NULL,
                FOREIGN KEY (reported_by) REFERENCES employees(id) ON DELETE SET NULL,
                INDEX idx_date (waste_date),
                INDEX idx_reason (reason),
                INDEX idx_ingredient (ingredient_id),
                INDEX idx_recipe (recipe_id)
            )
        """,

        # Scheduling and time tracking
        'employee_schedules': """
            CREATE TABLE IF NOT EXISTS employee_schedules (
                id INT AUTO_INCREMENT PRIMARY KEY,
                employee_id INT NOT NULL,
                schedule_date DATE NOT NULL,
                start_time TIME NOT NULL,
                end_time TIME NOT NULL,
                break_start TIME,
                break_end TIME,
                position VARCHAR(50),
                location VARCHAR(50),
                status ENUM('scheduled', 'confirmed', 'completed', 'no_show', 'cancelled') DEFAULT 'scheduled',
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE,
                INDEX idx_employee (employee_id),
                INDEX idx_date (schedule_date),
                INDEX idx_status (status),
                UNIQUE KEY unique_employee_date (employee_id, schedule_date)
            )
        """,

        'timesheets': """
            CREATE TABLE IF NOT EXISTS timesheets (
                id INT AUTO_INCREMENT PRIMARY KEY,
                employee_id INT NOT NULL,
                schedule_id INT,
                clock_in TIMESTAMP NOT NULL,
                clock_out TIMESTAMP,
                break_start TIMESTAMP,
                break_end TIMESTAMP,
                total_hours DECIMAL(5,2) DEFAULT 0.00,
                overtime_hours DECIMAL(5,2) DEFAULT 0.00,
                status ENUM('active', 'completed', 'approved', 'rejected') DEFAULT 'active',
                approved_by INT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE,
                FOREIGN KEY (schedule_id) REFERENCES employee_schedules(id) ON DELETE SET NULL,
                FOREIGN KEY (approved_by) REFERENCES employees(id) ON DELETE SET NULL,
                INDEX idx_employee (employee_id),
                INDEX idx_date (DATE(clock_in)),
                INDEX idx_status (status)
            )
        """,

        # Marketing and loyalty
        'loyalty_members': """
            CREATE TABLE IF NOT EXISTS loyalty_members (
                id INT AUTO_INCREMENT PRIMARY KEY,
                customer_id INT NOT NULL,
                card_number VARCHAR(20) UNIQUE,
                points_balance INT DEFAULT 0,
                tier ENUM('bronze', 'silver', 'gold', 'platinum') DEFAULT 'bronze',
                join_date DATE NOT NULL,
                last_activity DATE,
                status ENUM('active', 'inactive', 'suspended') DEFAULT 'active',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE CASCADE,
                INDEX idx_customer (customer_id),
                INDEX idx_card (card_number),
                INDEX idx_tier (tier),
                INDEX idx_status (status)
            )
        """,

        'loyalty_transactions': """
            CREATE TABLE IF NOT EXISTS loyalty_transactions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                member_id INT NOT NULL,
                transaction_type ENUM('earn', 'redeem', 'bonus', 'adjustment') NOT NULL,
                points INT NOT NULL,
                order_id INT,
                description TEXT,
                transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (member_id) REFERENCES loyalty_members(id) ON DELETE CASCADE,
                FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE SET NULL,
                INDEX idx_member (member_id),
                INDEX idx_date (transaction_date),
                INDEX idx_type (transaction_type)
            )
        """,

        'marketing_campaigns': """
            CREATE TABLE IF NOT EXISTS marketing_campaigns (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                description TEXT,
                campaign_type ENUM('email', 'sms', 'social', 'in_store', 'promo_code') NOT NULL,
                start_date DATE NOT NULL,
                end_date DATE,
                target_audience TEXT,
                budget DECIMAL(8,2),
                status ENUM('draft', 'active', 'paused', 'completed', 'cancelled') DEFAULT 'draft',
                promo_code VARCHAR(20),
                discount_type ENUM('percentage', 'fixed_amount', 'free_item'),
                discount_value DECIMAL(6,2),
                usage_limit INT,
                usage_count INT DEFAULT 0,
                created_by INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (created_by) REFERENCES employees(id) ON DELETE SET NULL,
                INDEX idx_type (campaign_type),
                INDEX idx_status (status),
                INDEX idx_promo_code (promo_code),
                INDEX idx_dates (start_date, end_date)
            )
        """,

        # Notifications and analytics
        'notifications': """
            CREATE TABLE IF NOT EXISTS notifications (
                id INT AUTO_INCREMENT PRIMARY KEY,
                recipient_type ENUM('employee', 'customer', 'all') DEFAULT 'employee',
                recipient_id INT,
                notification_type ENUM('info', 'warning', 'error', 'success') DEFAULT 'info',
                title VARCHAR(200) NOT NULL,
                message TEXT NOT NULL,
                is_read BOOLEAN DEFAULT FALSE,
                read_at TIMESTAMP NULL,
                priority ENUM('low', 'medium', 'high', 'urgent') DEFAULT 'medium',
                expires_at TIMESTAMP NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_recipient (recipient_type, recipient_id),
                INDEX idx_type (notification_type),
                INDEX idx_read (is_read),
                INDEX idx_priority (priority),
                INDEX idx_created (created_at)
            )
        """,

        'analytics_cache': """
            CREATE TABLE IF NOT EXISTS analytics_cache (
                id INT AUTO_INCREMENT PRIMARY KEY,
                cache_key VARCHAR(100) UNIQUE NOT NULL,
                data JSON NOT NULL,
                expires_at TIMESTAMP NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_key (cache_key),
                INDEX idx_expires (expires_at)
            )
        """
    }

    print("🔨 Creating database schema...")

    for table_name, create_query in tables.items():
        try:
            execute_query(create_query, fetch=False)
            print(f"✅ Created table: {table_name}")
        except Exception as e:
            print(f"❌ Failed to create table {table_name}: {e}")
            raise

    print("✅ Database schema created successfully!")

def setup_database():
    """Initialize database and create schema."""
    try:
        # First create database if it doesn't exist
        temp_conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            port=DB_CONFIG['port']
        )
        temp_cursor = temp_conn.cursor()
        temp_cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        temp_cursor.close()
        temp_conn.close()

        print(f"✅ Database '{DB_CONFIG['database']}' ready")

        # Initialize connection pool and create schema
        if initialize_connection_pool():
            create_database_schema()
            return True

    except mysql.connector.Error as err:
        print(f"❌ Database setup failed: {err}")
        return False

if __name__ == "__main__":
    setup_database()