@echo off
echo ========================================
echo  ELNORA BAKERY - Remote Access Launcher
echo ========================================
echo.

python -c "
import sys
try:
    import flask
    print('✅ Flask is installed')
except ImportError:
    print('❌ Flask not found. Installing...')
    import subprocess
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'flask', 'flask-session'])
    print('✅ Flask installed successfully')
"

echo.
echo Starting ELNORA Bakery Remote Access Server...
echo.
echo 🌐 WEB ACCESS URLS:
echo    Local:   http://localhost:5000
echo    Network: http://YOUR_IP_ADDRESS:5000
echo.
echo 🔐 SECURITY REMINDERS:
echo    - Change default admin/admin password immediately
echo    - Create individual user accounts
echo    - Consider HTTPS for production use
echo.
echo Press Ctrl+C to stop the server
echo.

python web_server.py