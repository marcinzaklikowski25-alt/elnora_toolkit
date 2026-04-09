"""Notifications Module - Email alerts and system notifications."""

import json
from datetime import datetime
from .utils import load_json, save_json
from .inventory_manager import check_low_stock

NOTIFICATIONS_FILE = 'data/notifications.json'

def load_notifications():
    """Load notifications."""
    return load_json(NOTIFICATIONS_FILE)

def save_notifications(notifications):
    """Save notifications."""
    save_json(NOTIFICATIONS_FILE, notifications)

def create_notification(notification_type, message, priority='normal', recipient=None):
    """Create a system notification."""
    notif = load_notifications()
    if 'notifications' not in notif:
        notif['notifications'] = []
    
    notification = {
        'id': len(notif['notifications']) + 1,
        'type': notification_type,  # low_stock, order_ready, production, quality_alert, etc
        'message': message,
        'priority': priority,  # low, normal, high, critical
        'recipient': recipient,
        'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'read': False
    }
    
    notif['notifications'].append(notification)
    save_notifications(notif)
    return notification

def get_pending_notifications():
    """Get unread notifications."""
    notif = load_notifications()
    return [n for n in notif.get('notifications', []) if not n.get('read')]

def get_critical_alerts():
    """Get critical alerts."""
    notif = load_notifications()
    return [n for n in notif.get('notifications', []) 
            if n.get('priority') == 'critical' and not n.get('read')]

def mark_as_read(notification_id):
    """Mark notification as read."""
    notif = load_notifications()
    for n in notif.get('notifications', []):
        if n['id'] == notification_id:
            n['read'] = True
            break
    save_notifications(notif)

def display_notifications():
    """Display system notifications."""
    pending = get_pending_notifications()
    critical = get_critical_alerts()
    
    print("\n" + "="*60)
    print("SYSTEM NOTIFICATIONS")
    print("="*60)
    
    if critical:
        print(f"\n🚨 CRITICAL ALERTS ({len(critical)}):")
        for alert in critical:
            print(f"  [{alert['id']}] {alert['message']}")
            print(f"       {alert['created']}")
    
    if pending:
        print(f"\n📬 PENDING NOTIFICATIONS ({len(pending)}):")
        for n in pending[:10]:  # Show last 10
            priority_icon = {'low': 'ℹ️', 'normal': '📌', 'high': '⚠️'}
            icon = priority_icon.get(n['priority'], '📌')
            print(f"  {icon} [{n['id']}] {n['type'].replace('_', ' ').title()}")
            print(f"     {n['message'][:50]}")
    
    if not pending and not critical:
        print("No notifications")

def check_and_generate_alerts():
    """Check system status and generate alerts."""
    # Check low stock
    low_stock = check_low_stock()
    for ingredient, inventory in low_stock.items():
        shortage = inventory['reorder_point'] - inventory['current_quantity']
        message = f"Low stock alert: {ingredient} ({shortage} below reorder point)"
        create_notification('low_stock', message, 'high')
    
    return len(low_stock)

def send_email_notification(recipient_email, subject, message):
    """Send email notification (stub for email integration)."""
    # This would integrate with an email service like SMTP
    notif_log = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'recipient': recipient_email,
        'subject': subject,
        'message': message,
        'status': 'queued'  # Would be 'sent' after actual email send
    }
    
    print(f"📧 Email notification queued to {recipient_email}")
    print(f"   Subject: {subject}")
    
    return notif_log

def menu():
    """Notifications menu."""
    while True:
        print("\n" + "="*50)
        print("NOTIFICATIONS")
        print("="*50)
        print("1. View notifications")
        print("2. Check system alerts")
        print("3. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            display_notifications()
        
        elif choice == '2':
            low_stock_count = check_and_generate_alerts()
            if low_stock_count > 0:
                print(f"\n✓ Generated {low_stock_count} low-stock alert(s)")
            else:
                print("\n✓ All systems nominal - no alerts")
        
        elif choice == '3':
            break
        
        else:
            print("Invalid choice")
