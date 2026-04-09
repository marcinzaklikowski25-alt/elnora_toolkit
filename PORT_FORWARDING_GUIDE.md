# Port Forwarding Guide for ELNORA Bakery Remote Access

## 🔍 Find Your Router IP
- **Windows:** Open Command Prompt → `ipconfig` → Default Gateway
- **Linux:** `ip route | grep default`
- **Common IPs:** 192.168.1.1, 192.168.0.1, 10.0.0.1

## 🏠 Common Router Brands & Setup

### TP-Link
1. Login to router admin
2. Go to: Advanced → NAT Forwarding → Port Forwarding
3. Add rule:
   - Service Name: ELNORA Bakery
   - External Port: 5000
   - Internal IP: [Your Linux IP, e.g., 192.168.1.100]
   - Internal Port: 5000
   - Protocol: TCP

### Netgear
1. Login to router admin
2. Go to: Advanced → Advanced Setup → Port Forwarding
3. Add Custom Service:
   - Service Name: ELNORA Bakery
   - Service Type: TCP
   - External Starting Port: 5000
   - External Ending Port: 5000
   - Internal Starting Port: 5000
   - Internal Ending Port: 5000
   - Internal IP Address: [Your Linux IP]

### ASUS
1. Login to router admin
2. Go to: Advanced Settings → WAN → Port Forwarding
3. Add profile:
   - Service Name: ELNORA Bakery
   - External Port: 5000
   - Internal Port: 5000
   - Internal IP: [Your Linux IP]
   - Protocol: TCP

### Linksys
1. Login to router admin
2. Go to: Security → Apps and Gaming → Port Range Forwarding
3. Add rule:
   - Application: ELNORA Bakery
   - Start Port: 5000
   - End Port: 5000
   - Protocol: TCP
   - To IP Address: [Your Linux IP]
   - Enabled: Yes

### Generic Router
1. Login to router admin (check bottom of router for default credentials)
2. Look for: Port Forwarding, Virtual Server, NAT, or Gaming
3. Add rule for port 5000 TCP to your Linux machine's IP
4. Save and reboot router if required

## 🧪 Test Port Forwarding

### From External Network (Phone/Data):
```bash
# Replace YOUR_PUBLIC_IP with your actual public IP
curl -k https://YOUR_PUBLIC_IP:5000
# Should return HTML content
```

### Check Port Online:
- Visit: https://canyouseeme.org/
- Enter port: 5000
- Should show: "Success: I can see your service on..."

## 🚨 Troubleshooting Port Forwarding

### Still Can't Connect?
1. **Double-check IP addresses:**
   - Public IP: `curl ifconfig.me`
   - Local IP: `ip addr show`

2. **Verify Linux firewall:**
   ```bash
   sudo ufw status
   sudo ufw allow 5000/tcp
   ```

3. **Check if server is running:**
   ```bash
   sudo systemctl status elnora-bakery
   curl http://localhost:5000
   ```

4. **Router settings:**
   - Ensure rule is enabled/active
   - Try different external ports if 5000 is blocked
   - Check for conflicting rules

5. **ISP blocking:**
   - Some ISPs block port 80/443/5000
   - Try alternative ports: 8080, 8443, 5001

### Advanced: Dynamic DNS
If your public IP changes frequently:
1. Sign up for free DDNS service (No-IP, DynDNS)
2. Install DDNS client on your Linux machine
3. Access via domain name instead of IP

## 🔒 Security Notes
- Port forwarding exposes your server to the internet
- Use strong passwords and enable HTTPS
- Consider restricting access to specific IP ranges
- Monitor access logs regularly
- Keep your router firmware updated