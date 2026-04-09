# ELNORA Bakery - Remote Access Setup

This guide will help you set up remote access to your bakery management system from your home PC to your office PC.

## 🚀 Quick Start

### On Your Office PC:

1. **Install Dependencies:**
   ```bash
   pip install -r requirements_web.txt
   ```

2. **Start the Web Server:**
   ```bash
   python web_server.py
   ```
   Or use the batch file:
   ```bash
   start_web_server.bat
   ```

3. **Find Your Office IP Address:**
   - Open Command Prompt and run: `ipconfig`
   - Look for your local IP address (something like 192.168.1.100)

### On Your Home PC:

1. **Open a web browser**
2. **Navigate to:** `http://YOUR_OFFICE_IP:5000`
3. **Login** with your bakery credentials

## 🔧 Detailed Setup Instructions

### Step 1: Network Configuration

#### Option A: Same Local Network (Recommended)
- Both PCs must be on the same WiFi network
- No additional configuration needed
- Access via: `http://192.168.1.100:5000` (replace with your office IP)

#### Option B: Different Networks (Advanced)
- Requires port forwarding on your office router
- Forward port 5000 to your office PC's IP
- Access via your public IP: `http://YOUR_PUBLIC_IP:5000`
- **Security Warning:** This exposes your system to the internet

### Step 2: Firewall Configuration

#### Windows Firewall:
1. Open Windows Defender Firewall
2. Click "Advanced settings"
3. Click "Inbound Rules" → "New Rule"
4. Select "Port" → TCP → Specific port: 5000
5. Allow the connection
6. Name it "ELNORA Bakery Web Server"

#### Router Firewall:
- If using different networks, ensure port 5000 is open
- Consult your router manual for port forwarding

### Step 3: Security Setup

#### IMMEDIATE SECURITY TASKS:
1. **Change Default Password:**
   - Login with admin/admin
   - Go to Employee Management → Change Password
   - Set a strong password for the admin account

2. **Create User Accounts:**
   - Add specific user accounts for different staff
   - Assign appropriate roles (admin/manager/employee)

3. **Enable HTTPS (Production):**
   ```bash
   # Install SSL certificate and modify web_server.py
   # Change: app.run(host='0.0.0.0', port=5000, debug=False)
   # To: app.run(host='0.0.0.0', port=5000, ssl_context='adhoc', debug=False)
   ```

## 🌐 Web Interface Features

### Dashboard
- Real-time statistics (orders, customers, recipes, employees)
- Quick access to all modules
- Role-based menu items

### Available Modules
- 📝 **Orders** - Manage customer orders
- 👥 **Customers** - Customer database
- 🍞 **Recipes** - Recipe management
- 🏭 **Production** - Production planning
- 📦 **Inventory** - Stock management
- 📊 **Analytics** - Reports & analytics
- 🏪 **Suppliers** - Vendor management
- ✅ **Quality** - Quality control
- 👤 **Employees** - Staff management
- 🔔 **Notifications** - System alerts
- ❓ **Help** - Documentation

### API Endpoints
- `/api/orders` - JSON API for orders
- `/api/customers` - JSON API for customers
- `/api/inventory` - JSON API for inventory

## 🔒 Security Best Practices

### Immediate Actions:
1. **Change default admin password**
2. **Create individual user accounts**
3. **Assign minimal required permissions**

### Network Security:
1. **Use HTTPS in production**
2. **Restrict access by IP if possible**
3. **Keep server updated**
4. **Monitor access logs**

### Data Security:
1. **Regular backups** (use the built-in backup system)
2. **Encrypt sensitive data**
3. **Secure password storage** (already implemented with SHA-256)

## 🛠️ Troubleshooting

### Can't Connect?
1. Check if web server is running on office PC
2. Verify IP address is correct
3. Check firewall settings
4. Try accessing locally first: `http://localhost:5000`

### Login Issues?
1. Verify username/password
2. Check if account is active
3. Try RFID format: `rfid:YOUR_TAG`

### Performance Issues?
1. Close unnecessary programs on server PC
2. Check network connection
3. Consider upgrading hardware for large datasets

## 📞 Support

If you encounter issues:
1. Check the console output on the server PC for error messages
2. Verify all dependencies are installed
3. Ensure data files are accessible
4. Check network connectivity

## 🚦 Production Deployment

For production use, consider:
- **Dedicated server** instead of office PC
- **Database server** (PostgreSQL/MySQL) instead of JSON files
- **Load balancer** for multiple users
- **SSL certificate** from a trusted CA
- **Regular security audits**

---

**Remember:** Always prioritize security when enabling remote access to your business systems!