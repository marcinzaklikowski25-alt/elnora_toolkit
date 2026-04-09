#!/bin/bash

# ELNORA Bakery Remote Access Server Setup for Linux
# This script sets up the web server on Pop!_OS Linux

echo "========================================="
echo " ELNORA Bakery - Linux Server Setup"
echo "========================================="
echo

# Check if we're on Linux
if [[ "$OSTYPE" != "linux-gnu"* ]]; then
    echo "❌ This script is for Linux systems only."
    exit 1
fi

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 not found. Installing..."
    sudo apt update
    sudo apt install -y python3 python3-pip
fi

echo "✅ Python3 found: $(python3 --version)"

# Install Flask dependencies
echo "📦 Installing Flask and dependencies..."
pip3 install --user flask flask-session requests psutil

# Create systemd service for auto-start
echo "🔧 Creating systemd service..."

cat > elnora-bakery.service << EOF
[Unit]
Description=ELNORA Bakery Remote Access Server
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$(pwd)
ExecStart=$(which python3) $(pwd)/web_server.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF

sudo mv elnora-bakery.service /etc/systemd/system/
sudo systemctl daemon-reload

echo "✅ Service created: elnora-bakery.service"

# Configure firewall (ufw)
echo "🔥 Configuring firewall..."
sudo ufw allow 5000/tcp
sudo ufw --force enable

echo "✅ Firewall configured (port 5000 open)"

# Create SSL certificate (self-signed for now)
echo "🔒 Creating self-signed SSL certificate..."
mkdir -p ssl
openssl req -x509 -newkey rsa:4096 -keyout ssl/key.pem -out ssl/cert.pem -days 365 -nodes -subj "/C=US/ST=State/L=City/O=ELNORA Bakery/CN=elnora-bakery.local"

echo "✅ SSL certificate created in ssl/ directory"

# Modify web_server.py to use SSL
echo "🔐 Updating web server to use HTTPS..."
sed -i 's/app.run(host='\''0.0.0.0'\'', port=5000, debug=False)/app.run(host='\''0.0.0.0'\'', port=5000, ssl_context=('\'ssl\/cert.pem\'', '\''ssl\/key.pem\''), debug=False)/g' web_server.py

echo
echo "🎉 Setup complete!"
echo
echo "🚀 To start the server:"
echo "   sudo systemctl start elnora-bakery"
echo "   sudo systemctl enable elnora-bakery  # Auto-start on boot"
echo
echo "🌐 Access URLs:"
echo "   HTTP:  http://YOUR_PUBLIC_IP:5000"
echo "   HTTPS: https://YOUR_PUBLIC_IP:5000"
echo
echo "⚠️  IMPORTANT SECURITY STEPS:"
echo "   1. Set up port forwarding on your router (port 5000)"
echo "   2. Get your public IP: curl ifconfig.me"
echo "   3. Consider using a domain name with dynamic DNS"
echo "   4. Replace self-signed certificate with proper SSL certificate"
echo "   5. Change default admin password immediately"
echo
echo "🔍 To check server status:"
echo "   sudo systemctl status elnora-bakery"
echo "   sudo journalctl -u elnora-bakery -f  # View logs"
echo
echo "🛑 To stop the server:"
echo "   sudo systemctl stop elnora-bakery"