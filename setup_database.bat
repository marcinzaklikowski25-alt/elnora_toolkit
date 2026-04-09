@echo off
REM MySQL Database Setup Script for Elnora Bakery Toolkit
REM This script sets up MySQL database and migrates data from JSON files

echo ========================================
echo  Elnora Bakery Toolkit - Database Setup
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH.
    echo Please install Python 3.8+ and try again.
    pause
    exit /b 1
)

REM Check if MySQL is available
mysql --version >nul 2>&1
if errorlevel 1 (
    echo ❌ MySQL client is not installed or not in PATH.
    echo Please install MySQL and ensure it's in your PATH.
    echo.
    echo You can download MySQL from: https://dev.mysql.com/downloads/mysql/
    pause
    exit /b 1
)

echo ✅ Python and MySQL found
echo.

REM Install required Python packages
echo 📦 Installing required Python packages...
pip install mysql-connector-python==8.0.33
if errorlevel 1 (
    echo ❌ Failed to install MySQL connector.
    pause
    exit /b 1
)

echo ✅ Python packages installed
echo.

REM Database configuration
set DB_HOST=localhost
set DB_USER=bakery_user
set DB_PASS=bakery_password
set DB_NAME=elnora_bakery

echo 🔧 Setting up MySQL database...
echo Database: %DB_NAME%
echo User: %DB_USER%
echo.

REM Create database and user (requires root access)
echo Creating database and user...
echo You may be prompted for MySQL root password.
echo.

mysql -u root -p -e "
CREATE DATABASE IF NOT EXISTS %DB_NAME% CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS '%DB_USER%'@'localhost' IDENTIFIED BY '%DB_PASS%';
GRANT ALL PRIVILEGES ON %DB_NAME%.* TO '%DB_USER%'@'localhost';
FLUSH PRIVILEGES;
"

if errorlevel 1 (
    echo ❌ Failed to create database or user.
    echo Please check your MySQL root credentials and try again.
    pause
    exit /b 1
)

echo ✅ Database and user created successfully
echo.

REM Run database schema creation
echo 🏗️ Creating database schema...
python modules\database.py
if errorlevel 1 (
    echo ❌ Failed to create database schema.
    pause
    exit /b 1
)

echo ✅ Database schema created
echo.

REM Run data migration
echo 🔄 Migrating data from JSON files...
python modules\migrate_data.py
if errorlevel 1 (
    echo ❌ Data migration failed.
    pause
    exit /b 1
)

echo ✅ Data migration completed
echo.

REM Test database connection
echo 🧪 Testing database connection...
python -c "
from modules.database import setup_database
from modules.performance import check_database_health
try:
    setup_database()
    health = check_database_health()
    print('✅ Database connection test passed')
    print(f'   Response time: {health[\"response_time\"]:.3f}s')
except Exception as e:
    print(f'❌ Database test failed: {e}')
    exit(1)
"

if errorlevel 1 (
    echo ❌ Database connection test failed.
    pause
    exit /b 1
)

echo.
echo ========================================
echo 🎉 Database setup completed successfully!
echo ========================================
echo.
echo Your bakery management system now uses MySQL database with:
echo • Improved performance and scalability
echo • Better data integrity and relationships
echo • Advanced querying capabilities
echo • Concurrent access support
echo.
echo Next steps:
echo 1. Update your application modules to use database queries
echo 2. Test the application thoroughly
echo 3. Consider setting up automated backups
echo.
echo For help with updating modules, see DATABASE_MIGRATION_GUIDE.md
echo.

pause