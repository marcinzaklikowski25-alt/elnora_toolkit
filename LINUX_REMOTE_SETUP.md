# ELNORA Bakery - Linux Remote Access Setup Guide
# For Pop!_OS (or any Ubuntu-based Linux distribution)

## 🚀 Quick Setup (Run on your Linux office PC)

### Step 1: Transfer Files to Linux
```bash
# Copy the entire bakery toolkit folder to your Linux machine
# You can use USB drive, SCP, or any file transfer method
scp -r /path/to/bakery_toolkit user@office-linux:/home/user/
```

### Step 2: Run the Setup Script
```bash
cd /path/to/bakery_toolkit
chmod +x setup_linux_server.sh
./setup_linux_server.sh
```

### Step 3: Start the Server
```bash
sudo systemctl start elnora-bakery
sudo systemctl enable elnora-bakery  # Auto-start on boot
```

### Step 4: Configure Network Access

## 🌐 Network Configuration (Internet Access)

### Find Your Public IP
```bash
curl ifconfig.me
# Or visit: https://whatismyipaddress.com/
```

### Router Port Forwarding
1. **Access your router admin panel** (usually 192.168.1.1 or 192.168.0.1)
2. **Login** with router credentials
3. **Find Port Forwarding/NAT settings**
4. **Add rule:**
   - External Port: 5000
   - Internal IP: [Your Linux machine's local IP]
   - Internal Port: 5000
   - Protocol: TCP
   - Name: ELNORA Bakery

### Find Your Linux Local IP
```bash
ip addr show | grep "inet " | grep -v 127.0.0.1
# Look for something like: 192.168.1.100
```

## 🔒 Security Enhancements

### 1. SSL Certificate (Replace Self-Signed)
```bash
# Get free SSL certificate from Let's Encrypt
sudo apt install certbot
sudo certbot certonly --standalone -d yourdomain.com

# Update web_server.py paths:
# ssl_context=('ssl/cert.pem', 'ssl/key.pem')
# Change to:
# ssl_context=('/etc/letsencrypt/live/yourdomain.com/fullchain.pem',
#              '/etc/letsencrypt/live/yourdomain.com/privkey.pem')
```

### 2. Domain Name (Recommended)
- **Register a domain** (Namecheap, GoDaddy, etc.)
- **Point it to your public IP**
- **Access via:** https://yourdomain.com:5000

### 3. Dynamic DNS (If IP Changes)
```bash
# Install ddclient for dynamic DNS
sudo apt install ddclient

# Configure for services like:
# - No-IP
# - DynDNS
# - FreeDNS
```

### 4. Firewall Rules
```bash
# Allow only your home IP (replace YOUR_HOME_IP)
sudo ufw allow from YOUR_HOME_IP to any port 5000

# Or use VPN for additional security
sudo apt install openvpn
```

## 🖥️ Access from Home

### Direct Access
```
https://YOUR_PUBLIC_IP:5000
# or
https://yourdomain.com:5000
```

### Login Credentials
- **Default:** admin / admin (CHANGE IMMEDIATELY!)
- **Create user accounts** via the web interface

## 🔧 Troubleshooting

### Server Won't Start
```bash
# Check status
sudo systemctl status elnora-bakery

# View logs
sudo journalctl -u elnora-bakery -f

# Manual start for debugging
cd /path/to/bakery_toolkit
python3 web_server.py
```

### Can't Access from Home
1. **Check public IP:** `curl ifconfig.me`
2. **Verify port forwarding** is active
3. **Test local access:** `curl http://localhost:5000`
4. **Check firewall:** `sudo ufw status`
5. **Router firewall:** Ensure port 5000 is open

### SSL Certificate Errors
- **Self-signed warning** is normal - click "Advanced" → "Proceed"
- **For production:** Get proper SSL certificate

## 📊 Monitoring & Maintenance

### View Server Logs
```bash
sudo journalctl -u elnora-bakery -n 50  # Last 50 lines
sudo journalctl -u elnora-bakery -f     # Follow logs
```

### Backup Data
```bash
# Use the built-in backup system
cd /path/to/bakery_toolkit
python3 cli.py  # Then select backup option
```

### Update Server
```bash
sudo systemctl stop elnora-bakery
git pull  # If using git
sudo systemctl start elnora-bakery
```

## 🚨 Security Checklist

- [ ] Changed default admin password
- [ ] Set up HTTPS with proper certificate
- [ ] Configured port forwarding
- [ ] Restricted access by IP if possible
- [ ] Set up regular backups
- [ ] Monitor server logs
- [ ] Keep system updated

## 🆘 Emergency Access

If you lose access to the web interface:
1. **Physical access** to office Linux machine
2. **Run CLI locally:** `python3 cli.py`
3. **Reset admin password** via CLI
4. **Check server logs** for issues

---

**Remember:** Remote access increases security risks. Always use strong passwords, enable HTTPS, and monitor access logs!