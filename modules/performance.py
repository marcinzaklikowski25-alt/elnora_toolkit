"""
Performance Enhancement Module for Elnora Bakery Toolkit
========================================================

This module provides performance optimizations including caching, query optimization,
and async operations for improved application performance.
"""

import time
import threading
import functools
from concurrent.futures import ThreadPoolExecutor
from modules.database import execute_query
import json
import hashlib
from datetime import datetime, timedelta

# Global cache dictionary
_cache = {}
_cache_lock = threading.Lock()

# Thread pool for async operations
_executor = ThreadPoolExecutor(max_workers=4)

class Cache:
    """Simple in-memory cache with TTL support."""

    def __init__(self):
        self._cache = {}
        self._lock = threading.Lock()

    def get(self, key):
        """Get value from cache if not expired."""
        with self._lock:
            if key in self._cache:
                value, expiry = self._cache[key]
                if expiry is None or datetime.now() < expiry:
                    return value
                else:
                    # Remove expired entry
                    del self._cache[key]
        return None

    def set(self, key, value, ttl_seconds=None):
        """Set value in cache with optional TTL."""
        with self._lock:
            expiry = None
            if ttl_seconds:
                expiry = datetime.now() + timedelta(seconds=ttl_seconds)
            self._cache[key] = (value, expiry)

    def delete(self, key):
        """Delete key from cache."""
        with self._lock:
            self._cache.pop(key, None)

    def clear(self):
        """Clear all cache entries."""
        with self._lock:
            self._cache.clear()

    def cleanup_expired(self):
        """Remove expired entries from cache."""
        with self._lock:
            current_time = datetime.now()
            expired_keys = [
                key for key, (_, expiry) in self._cache.items()
                if expiry and current_time >= expiry
            ]
            for key in expired_keys:
                del self._cache[key]

# Global cache instance
cache = Cache()

def cached_query(ttl_seconds=300):
    """Decorator to cache database query results."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Create cache key from function name and arguments
            key_data = {
                'func': func.__name__,
                'args': args,
                'kwargs': kwargs
            }
            key = hashlib.md5(json.dumps(key_data, sort_keys=True, default=str).encode()).hexdigest()

            # Try to get from cache first
            cached_result = cache.get(key)
            if cached_result is not None:
                return cached_result

            # Execute query and cache result
            result = func(*args, **kwargs)
            cache.set(key, result, ttl_seconds)
            return result

        return wrapper
    return decorator

def invalidate_cache_pattern(pattern):
    """Invalidate cache entries matching a pattern."""
    # Simple pattern matching - in production, consider more sophisticated matching
    with cache._lock:
        keys_to_delete = [key for key in cache._cache.keys() if pattern in key]
        for key in keys_to_delete:
            cache.delete(key)

def async_query(func):
    """Decorator to run database queries asynchronously."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return _executor.submit(func, *args, **kwargs)
    return wrapper

# Performance-optimized database operations
@cached_query(ttl_seconds=60)  # Cache for 1 minute
def get_employee_by_id(employee_id):
    """Get employee by ID with caching."""
    query = "SELECT * FROM employees WHERE id = %s"
    result = execute_query(query, (employee_id,))
    return result[0] if result else None

@cached_query(ttl_seconds=60)
def get_employee_by_username(username):
    """Get employee by username with caching."""
    query = "SELECT * FROM employees WHERE username = %s"
    result = execute_query(query, (username,))
    return result[0] if result else None

@cached_query(ttl_seconds=30)  # Cache for 30 seconds
def get_all_employees():
    """Get all active employees with caching."""
    query = "SELECT * FROM employees WHERE status = 'active' ORDER BY full_name"
    return execute_query(query)

@cached_query(ttl_seconds=30)
def get_inventory_summary():
    """Get inventory summary with caching."""
    query = """
        SELECT
            i.name,
            SUM(inv.quantity) as total_quantity,
            i.unit,
            i.minimum_stock,
            i.maximum_stock,
            AVG(inv.purchase_price) as avg_cost
        FROM ingredients i
        LEFT JOIN inventory inv ON i.id = inv.ingredient_id AND inv.status = 'available'
        GROUP BY i.id, i.name, i.unit, i.minimum_stock, i.maximum_stock
        HAVING total_quantity > 0 OR total_quantity IS NULL
        ORDER BY i.name
    """
    return execute_query(query)

@cached_query(ttl_seconds=300)  # Cache for 5 minutes
def get_recipe_with_ingredients(recipe_id):
    """Get recipe with all ingredients (expensive join, cache longer)."""
    recipe_query = "SELECT * FROM recipes WHERE id = %s"
    recipe_result = execute_query(recipe_query, (recipe_id,))

    if not recipe_result:
        return None

    recipe = recipe_result[0]

    ingredients_query = """
        SELECT ri.amount, ri.unit, i.name, i.cost_per_unit,
               (ri.amount * i.cost_per_unit) as ingredient_cost
        FROM recipe_ingredients ri
        JOIN ingredients i ON ri.ingredient_id = i.id
        WHERE ri.recipe_id = %s
        ORDER BY i.name
    """
    ingredients = execute_query(ingredients_query, (recipe_id,))

    recipe['ingredients'] = ingredients
    return recipe

@cached_query(ttl_seconds=60)
def get_today_orders():
    """Get today's orders with caching."""
    query = """
        SELECT o.*, c.first_name, c.last_name, e.full_name as employee_name
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        LEFT JOIN employees e ON o.employee_id = e.id
        WHERE DATE(o.order_date) = CURDATE()
        ORDER BY o.order_date DESC
    """
    return execute_query(query)

@cached_query(ttl_seconds=120)  # Cache for 2 minutes
def get_sales_analytics(days=30):
    """Get sales analytics with caching."""
    query = """
        SELECT
            DATE(order_date) as date,
            COUNT(*) as order_count,
            SUM(total_amount) as total_sales,
            AVG(total_amount) as avg_order_value
        FROM orders
        WHERE order_date >= DATE_SUB(CURDATE(), INTERVAL %s DAY)
        AND status IN ('confirmed', 'ready', 'delivered')
        GROUP BY DATE(order_date)
        ORDER BY date DESC
    """
    return execute_query(query, (days,))

def invalidate_employee_cache():
    """Invalidate all employee-related cache entries."""
    invalidate_cache_pattern('get_employee')
    invalidate_cache_pattern('get_all_employees')

def invalidate_inventory_cache():
    """Invalidate inventory-related cache entries."""
    invalidate_cache_pattern('get_inventory')

def invalidate_recipe_cache():
    """Invalidate recipe-related cache entries."""
    invalidate_cache_pattern('get_recipe')

def invalidate_order_cache():
    """Invalidate order-related cache entries."""
    invalidate_cache_pattern('get_today_orders')
    invalidate_cache_pattern('get_sales_analytics')

# Performance monitoring
class PerformanceMonitor:
    """Monitor query performance and identify bottlenecks."""

    def __init__(self):
        self.query_times = {}
        self.query_counts = {}
        self._lock = threading.Lock()

    def record_query_time(self, query_type, execution_time):
        """Record execution time for a query type."""
        with self._lock:
            if query_type not in self.query_times:
                self.query_times[query_type] = []
                self.query_counts[query_type] = 0

            self.query_times[query_type].append(execution_time)
            self.query_counts[query_type] += 1

            # Keep only last 100 measurements
            if len(self.query_times[query_type]) > 100:
                self.query_times[query_type].pop(0)

    def get_performance_stats(self):
        """Get performance statistics."""
        with self._lock:
            stats = {}
            for query_type, times in self.query_times.items():
                if times:
                    stats[query_type] = {
                        'count': self.query_counts[query_type],
                        'avg_time': sum(times) / len(times),
                        'min_time': min(times),
                        'max_time': max(times),
                        'last_time': times[-1]
                    }
            return stats

# Global performance monitor
performance_monitor = PerformanceMonitor()

def monitored_query(func):
    """Decorator to monitor query performance."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = func(*args, **kwargs)
            execution_time = time.time() - start_time
            performance_monitor.record_query_time(func.__name__, execution_time)
            return result
        except Exception as e:
            execution_time = time.time() - start_time
            performance_monitor.record_query_time(f"{func.__name__}_error", execution_time)
            raise e
    return wrapper

# Optimized batch operations
def batch_insert_employees(employee_data_list):
    """Batch insert multiple employees efficiently."""
    if not employee_data_list:
        return 0

    query = """
        INSERT INTO employees
        (username, full_name, role, email, phone, status, password_hash,
         rfid_tag, date_added, total_hours)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    # Convert data to tuples
    values = []
    for emp in employee_data_list:
        values.append((
            emp.get('username'),
            emp.get('full_name', ''),
            emp.get('role', 'server'),
            emp.get('email', ''),
            emp.get('phone', ''),
            emp.get('status', 'active'),
            emp.get('password_hash', ''),
            emp.get('rfid_tag', ''),
            emp.get('date_added', datetime.now().date()),
            emp.get('total_hours', 0.0)
        ))

    # Execute batch insert
    with execute_query._conn.cursor() as cursor:
        cursor.executemany(query, values)
        execute_query._conn.commit()

    return len(values)

def batch_update_inventory(inventory_updates):
    """Batch update inventory quantities efficiently."""
    if not inventory_updates:
        return 0

    query = """
        UPDATE inventory
        SET quantity = %s, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """

    values = [(update['quantity'], update['id']) for update in inventory_updates]

    with execute_query._conn.cursor() as cursor:
        cursor.executemany(query, values)
        execute_query._conn.commit()

    return len(values)

# Background cleanup task
def start_background_cleanup():
    """Start background task to clean up expired cache entries."""
    def cleanup_worker():
        while True:
            time.sleep(300)  # Clean up every 5 minutes
            cache.cleanup_expired()

    cleanup_thread = threading.Thread(target=cleanup_worker, daemon=True)
    cleanup_thread.start()

# Initialize background cleanup on module import
start_background_cleanup()

# Database connection health check
def check_database_health():
    """Check database connection health and performance."""
    try:
        start_time = time.time()
        result = execute_query("SELECT 1 as health_check")
        execution_time = time.time() - start_time

        return {
            'status': 'healthy' if result else 'unhealthy',
            'response_time': execution_time,
            'timestamp': datetime.now()
        }
    except Exception as e:
        return {
            'status': 'unhealthy',
            'error': str(e),
            'timestamp': datetime.now()
        }

# Query optimization helpers
def get_optimized_inventory_query(low_stock_only=False, category_filter=None):
    """Generate optimized inventory query based on filters."""
    base_query = """
        SELECT
            i.id, i.name, i.category, i.unit, i.minimum_stock, i.maximum_stock,
            COALESCE(SUM(inv.quantity), 0) as total_quantity,
            COALESCE(AVG(inv.purchase_price), 0) as avg_cost,
            COUNT(inv.id) as batch_count
        FROM ingredients i
        LEFT JOIN inventory inv ON i.id = inv.ingredient_id AND inv.status = 'available'
        WHERE 1=1
    """

    params = []

    if low_stock_only:
        base_query += " AND COALESCE(SUM(inv.quantity), 0) <= i.minimum_stock"

    if category_filter:
        base_query += " AND i.category = %s"
        params.append(category_filter)

    base_query += """
        GROUP BY i.id, i.name, i.category, i.unit, i.minimum_stock, i.maximum_stock
        ORDER BY i.name
    """

    return base_query, params

def get_paginated_results(query, params=None, page=1, per_page=50):
    """Get paginated results for large datasets."""
    offset = (page - 1) * per_page

    # Add LIMIT and OFFSET to query
    paginated_query = query + " LIMIT %s OFFSET %s"
    paginated_params = (params or []) + [per_page, offset]

    results = execute_query(paginated_query, paginated_params)

    # Get total count for pagination info
    count_query = f"SELECT COUNT(*) as total FROM ({query}) as subquery"
    count_result = execute_query(count_query, params)
    total_count = count_result[0]['total'] if count_result else 0

    return {
        'data': results,
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': total_count,
            'total_pages': (total_count + per_page - 1) // per_page
        }
    }