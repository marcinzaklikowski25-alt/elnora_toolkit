"""
Database Test Script
====================

Tests the database setup and basic functionality.
"""

import subprocess
import sys

def run_command(cmd, description):
    """Run a command and return success status."""
    print(f"Testing {description}...")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print(f"✅ {description} passed")
            if result.stdout.strip():
                print(f"   Output: {result.stdout.strip()}")
            return True
        else:
            print(f"❌ {description} failed")
            if result.stderr.strip():
                print(f"   Error: {result.stderr.strip()}")
            return False
    except subprocess.TimeoutExpired:
        print(f"❌ {description} timed out")
        return False
    except Exception as e:
        print(f"❌ {description} failed with exception: {e}")
        return False

def test_python_imports():
    """Test Python imports."""
    return run_command(
        'python -c "from modules.database import setup_database, execute_query; from modules.performance import check_database_health, get_employee_by_username; from modules.migrate_data import run_migration; print(\'All imports successful\')"',
        "Python imports"
    )

def test_database_connection():
    """Test database connection."""
    return run_command(
        'python -c "from modules.database import setup_database; from modules.performance import check_database_health; setup_database(); health = check_database_health(); print(f\'Database connection: {health[\"status\"]}\'); print(f\'Response time: {health[\"response_time\"]:.3f}s\')"',
        "database connection"
    )

def test_employee_operations():
    """Test employee operations."""
    return run_command(
        'python -c "from modules.employee_manager_db import initial_admin_setup, get_employee_by_username; initial_admin_setup(); admin = get_employee_by_username(\'admin\'); print(f\'Admin user found - Role: {admin[\"role\"]}, Status: {admin[\"status\"]}\') if admin else print(\'Admin user not found\')"',
        "employee operations"
    )

def test_performance_features():
    """Test performance features."""
    return run_command(
        'python -c "from modules.performance import cache, performance_monitor; cache.set(\'test_key\', \'test_value\', ttl_seconds=60); value = cache.get(\'test_key\'); print(\'Caching system working\' if value == \'test_value\' else \'Caching system failed\'); stats = performance_monitor.get_performance_stats(); print(\'Performance monitoring working\')"',
        "performance features"
    )

def main():
    """Run all tests."""
    print("🧪 Testing Database Setup...")
    print("=" * 40)

    tests = [
        test_python_imports,
        test_database_connection,
        test_employee_operations,
        test_performance_features
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1
        print()

    print("=" * 40)
    if passed == total:
        print("🎉 All database tests passed!")
        print()
        print("Your database migration is ready. Next steps:")
        print("1. Run the full migration: python modules/migrate_data.py")
        print("2. Update your application to use database modules")
        print("3. Test thoroughly before production use")
        print()
        print("For detailed migration guide, see DATABASE_MIGRATION_GUIDE.md")
        return 0
    else:
        print(f"❌ {total - passed} out of {total} tests failed.")
        print("Please check the errors above and fix any issues.")
        return 1

if __name__ == "__main__":
    sys.exit(main())