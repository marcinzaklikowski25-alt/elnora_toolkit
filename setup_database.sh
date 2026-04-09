#!/bin/bash

# MySQL Database Setup Script for Elnora Bakery Toolkit (Linux)
# This script sets up MySQL database and migrates data from JSON files

echo "========================================"
echo " Elnora Bakery Toolkit - Database Setup"
echo "========================================"
echo

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed."
    echo "Please install Python 3.8+ and try again."
    echo "  Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "  Fedora: sudo dnf install python3 python3-pip"
    echo "  Pop!_OS: sudo apt install python3 python3-pip"
    exit 1
fi

echo "✅ Python 3 found"

# Check if MySQL is available
if ! command -v mysql &> /dev/null; then
    echo "❌ MySQL client is not installed."
    echo "Installing MySQL..."
    echo

    # Install MySQL based on distribution
    if command -v apt &> /dev/null; then
        # Ubuntu/Debian/Pop!_OS
        sudo apt update
        sudo apt install -y mysql-server mysql-client
    elif command -v dnf &> /dev/null; then
        # Fedora/RHEL
        sudo dnf install -y mysql-server mysql
        sudo systemctl enable mysqld
        sudo systemctl start mysqld
    else
        echo "❌ Unsupported Linux distribution."
        echo "Please install MySQL manually and try again."
        exit 1
    fi
fi

echo "✅ MySQL found"

# Start MySQL service if not running
if ! systemctl is-active --quiet mysql 2>/dev/null && ! systemctl is-active --quiet mysqld 2>/dev/null; then
    echo "Starting MySQL service..."
    sudo systemctl start mysql 2>/dev/null || sudo systemctl start mysqld 2>/dev/null
    sudo systemctl enable mysql 2>/dev/null || sudo systemctl enable mysqld 2>/dev/null
fi

echo "✅ MySQL service running"
echo

# Install required Python packages
echo "📦 Installing required Python packages..."
pip3 install mysql-connector-python==8.0.33
if [ $? -ne 0 ]; then
    echo "❌ Failed to install MySQL connector."
    exit 1
fi

echo "✅ Python packages installed"
echo

# Database configuration
DB_HOST="localhost"
DB_USER="bakery_user"
DB_PASS="bakery_password"
DB_NAME="elnora_bakery"

echo "🔧 Setting up MySQL database..."
echo "Database: $DB_NAME"
echo "User: $DB_USER"
echo

# Secure MySQL installation if it's the first run
if [ ! -f ~/.mysql_secure_installation_done ]; then
    echo "Performing initial MySQL secure installation..."
    echo "You may be prompted to set MySQL root password and security settings."
    echo

    # Run MySQL secure installation
    sudo mysql_secure_installation

    # Mark as done
    touch ~/.mysql_secure_installation_done
fi

# Create database and user
echo "Creating database and user..."
echo "You may be prompted for MySQL root password."
echo

MYSQL_ROOT_PASS=""
if [ -t 0 ]; then
    # Interactive mode - prompt for password
    read -s -p "Enter MySQL root password: " MYSQL_ROOT_PASS
    echo
fi

# Create database and user
mysql -u root -p"$MYSQL_ROOT_PASS" -e "
CREATE DATABASE IF NOT EXISTS $DB_NAME CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS '$DB_USER'@'localhost' IDENTIFIED BY '$DB_PASS';
GRANT ALL PRIVILEGES ON $DB_NAME.* TO '$DB_USER'@'localhost';
FLUSH PRIVILEGES;
"

if [ $? -ne 0 ]; then
    echo "❌ Failed to create database or user."
    echo "Please check your MySQL root credentials and try again."
    exit 1
fi

echo "✅ Database and user created successfully"
echo

# Run database schema creation
echo "🏗️ Creating database schema..."
python3 modules/database.py
if [ $? -ne 0 ]; then
    echo "❌ Failed to create database schema."
    exit 1
fi

echo "✅ Database schema created"
echo

# Run data migration
echo "🔄 Migrating data from JSON files..."
python3 modules/migrate_data.py
if [ $? -ne 0 ]; then
    echo "❌ Data migration failed."
    exit 1
fi

echo "✅ Data migration completed"
echo

# Test database connection
echo "🧪 Testing database connection..."
python3 -c "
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

if [ $? -ne 0 ]; then
    echo "❌ Database connection test failed."
    exit 1
fi

echo
echo "========================================"
echo "🎉 Database setup completed successfully!"
echo "========================================"
echo
echo "Your bakery management system now uses MySQL database with:"
echo "• Improved performance and scalability"
echo "• Better data integrity and relationships"
echo "• Advanced querying capabilities"
echo "• Concurrent access support"
echo
echo "Next steps:"
echo "1. Update your application modules to use database queries"
echo "2. Test the application thoroughly"
echo "3. Consider setting up automated backups"
echo
echo "For help with updating modules, see DATABASE_MIGRATION_GUIDE.md"
echo
echo "To start using the system:"
echo "  python3 launcher.py"
echo