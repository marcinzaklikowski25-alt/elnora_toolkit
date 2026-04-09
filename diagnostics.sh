#!/bin/bash

# ELNORA Bakery - Network Diagnostics Script
# Run this on your Linux server to check network configuration

echo "=========================================="
echo " ELNORA Bakery - Network Diagnostics"
echo "=========================================="
echo

echo "🔍 Local Network Information:"
echo "------------------------------"
hostname -I
echo

echo "🌐 Public IP Address:"
echo "---------------------"
curl -s ifconfig.me
echo
echo

echo "🔥 Firewall Status:"
echo "-------------------"
sudo ufw status | head -20
echo

echo "🌐 Port 5000 Status:"
echo "--------------------"
netstat -tlnp | grep :5000 || echo "Port 5000 not listening"
echo

echo "🖥️  Server Process:"
echo "------------------"
ps aux | grep "web_server.py" | grep -v grep || echo "Web server not running"
echo

echo "📋 Quick Access URLs:"
echo "----------------------"
PUBLIC_IP=$(curl -s ifconfig.me)
echo "HTTP:  http://$PUBLIC_IP:5000"
echo "HTTPS: https://$PUBLIC_IP:5000"
echo "Local: http://localhost:5000"
echo

echo "🧪 Connectivity Tests:"
echo "-----------------------"
echo "Testing local access..."
curl -s -o /dev/null -w "Local: %{http_code}\n" http://localhost:5000/ || echo "Local: Failed"
echo

echo "⚠️  REMINDERS:"
echo "   1. Ensure port forwarding is configured on your router"
echo "   2. Test access from a different network (not your office WiFi)"
echo "   3. Accept self-signed certificate warning in browser"
echo "   4. Change default admin password immediately"
echo

echo "🔧 Useful Commands:"
echo "   Start server:  sudo systemctl start elnora-bakery"
echo "   Stop server:   sudo systemctl stop elnora-bakery"
echo "   View logs:     sudo journalctl -u elnora-bakery -f"
echo "   Restart:       sudo systemctl restart elnora-bakery"