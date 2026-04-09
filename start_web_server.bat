@echo off
echo ========================================
echo  ELNORA BAKERY - Remote Access Setup
echo ========================================
echo.

echo Installing web server dependencies...
pip install -r requirements_web.txt

echo.
echo Starting web server...
echo Access from your home PC at: http://OFFICE_IP_ADDRESS:5000
echo.
echo IMPORTANT SECURITY NOTES:
echo - Change the default admin/admin password immediately
echo - For production use, consider using HTTPS
echo - Make sure your firewall allows port 5000
echo.

python web_server.py