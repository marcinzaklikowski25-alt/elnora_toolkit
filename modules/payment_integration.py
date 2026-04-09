"""Payment Integration Module - Track payment methods and status."""

import json
from datetime import datetime
from .utils import load_json, save_json

PAYMENTS_FILE = 'data/payments.json'

def load_payments():
    """Load payments database."""
    return load_json(PAYMENTS_FILE)

def save_payments(payments):
    """Save payments database."""
    save_json(PAYMENTS_FILE, payments)

def record_payment(order_id, amount):
    """Record a payment for an order."""
    payments = load_payments()
    if 'transactions' not in payments:
        payments['transactions'] = []
    
    payment = {
        'order_id': order_id,
        'amount': amount,
        'method': input("Payment method (Cash/Card/Check/Transfer): ").strip(),
        'date_paid': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'reference': input("Reference (e.g., transaction ID): ").strip(),
        'notes': input("Notes: ").strip()
    }
    
    payments['transactions'].append(payment)
    save_payments(payments)
    return payment

def get_payment_summary(days=30):
    """Get payment summary for period."""
    from datetime import timedelta
    payments = load_payments()
    transactions = payments.get('transactions', [])
    
    cutoff = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
    recent = [t for t in transactions if t['date_paid'][:10] >= cutoff]
    
    by_method = {}
    for t in recent:
        method = t.get('method', 'Unknown')
        by_method[method] = by_method.get(method, {'count': 0, 'amount': 0})
        by_method[method]['count'] += 1
        by_method[method]['amount'] += t.get('amount', 0)
    
    return {
        'total_transactions': len(recent),
        'total_amount': sum(t.get('amount', 0) for t in recent),
        'by_method': by_method,
        'avg_transaction': sum(t.get('amount', 0) for t in recent) / len(recent) if recent else 0
    }

def display_payment_report():
    """Display payment report."""
    summary = get_payment_summary(30)
    
    print("\n" + "="*60)
    print("PAYMENT REPORT (Last 30 Days)")
    print("="*60)
    print(f"Total Transactions: {summary['total_transactions']}")
    print(f"Total Amount: ${summary['total_amount']:.2f}")
    print(f"Average Transaction: ${summary['avg_transaction']:.2f}")
    print()
    
    print("By Payment Method:")
    for method, data in summary['by_method'].items():
        pct = (data['amount'] / summary['total_amount'] * 100) if summary['total_amount'] > 0 else 0
        print(f"  {method:<15} {data['count']:>3} transactions  ${data['amount']:>10.2f} ({pct:>5.1f}%)")

def menu():
    """Payment menu."""
    while True:
        print("\n" + "="*50)
        print("PAYMENT MANAGEMENT")
        print("="*50)
        print("1. View payment report")
        print("2. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            display_payment_report()
        elif choice == '2':
            break
        else:
            print("Invalid choice")
