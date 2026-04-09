"""Waste Tracking Module - Monitor food waste, costs, and sustainability."""

import json
from datetime import datetime, timedelta
from .utils import load_json, save_json

WASTE_FILE = 'data/waste_tracking.json'

def load_waste_log():
    """Load waste tracking log."""
    return load_json(WASTE_FILE)

def save_waste_log(log):
    """Save waste tracking log."""
    save_json(WASTE_FILE, log)

def log_waste():
    """Log waste incident."""
    log = load_waste_log()
    if 'waste_incidents' not in log:
        log['waste_incidents'] = []
    
    ingredient = input("Ingredient name: ").strip()
    try:
        quantity = float(input("Quantity wasted: "))
        unit = input("Unit (g, ml, pieces, etc.): ").strip()
        cost_per_unit = float(input("Cost per unit: ") or "0")
        total_cost = quantity * cost_per_unit
        
        reason = input("Reason (spoilage/overproduction/damaged/other): ").strip()
        notes = input("Notes: ").strip()
        
        incident = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'ingredient': ingredient,
            'quantity': quantity,
            'unit': unit,
            'cost_per_unit': cost_per_unit,
            'total_cost': total_cost,
            'reason': reason,
            'notes': notes
        }
        
        log['waste_incidents'].append(incident)
        save_waste_log(log)
        print(f"✓ Waste logged: {ingredient} ({quantity} {unit}) - ${total_cost:.2f}")
    
    except ValueError:
        print("Invalid input")

def get_waste_summary(days=30):
    """Get waste summary for period."""
    log = load_waste_log()
    incidents = log.get('waste_incidents', [])
    
    cutoff_date = (datetime.now().date() - timedelta(days=days)).strftime('%Y-%m-%d')
    recent_incidents = [inc for inc in incidents if inc['timestamp'][:10] >= cutoff_date]
    
    total_cost = sum(inc['total_cost'] for inc in recent_incidents)
    total_quantity = sum(inc['quantity'] for inc in recent_incidents)
    
    # Group by reason
    by_reason = {}
    for inc in recent_incidents:
        reason = inc.get('reason', 'unknown')
        by_reason[reason] = by_reason.get(reason, {'cost': 0, 'count': 0})
        by_reason[reason]['cost'] += inc['total_cost']
        by_reason[reason]['count'] += 1
    
    # Group by ingredient
    by_ingredient = {}
    for inc in recent_incidents:
        ing = inc.get('ingredient', 'unknown')
        by_ingredient[ing] = by_ingredient.get(ing, {'cost': 0, 'count': 0})
        by_ingredient[ing]['cost'] += inc['total_cost']
        by_ingredient[ing]['count'] += 1
    
    return {
        'total_cost': total_cost,
        'total_incidents': len(recent_incidents),
        'by_reason': by_reason,
        'by_ingredient': by_ingredient
    }

def display_waste_report():
    """Display waste analysis report."""
    summary = get_waste_summary(30)
    
    print("\n" + "="*60)
    print("WASTE TRACKING REPORT (Last 30 Days)")
    print("="*60)
    print(f"Total Incidents: {summary['total_incidents']}")
    print(f"Total Cost: ${summary['total_cost']:.2f}")
    print()
    
    print("By Reason:")
    for reason, data in sorted(summary['by_reason'].items(), key=lambda x: x[1]['cost'], reverse=True):
        print(f"  {reason:<15} {data['count']:>3} incidents  ${data['cost']:>8.2f}")
    
    print("\nTop Wasted Items:")
    for ing, data in sorted(summary['by_ingredient'].items(), key=lambda x: x[1]['cost'], reverse=True)[:5]:
        print(f"  {ing:<20} {data['count']:>3} incidents  ${data['cost']:>8.2f}")

def menu():
    """Waste tracking menu."""
    while True:
        print("\n" + "="*50)
        print("WASTE TRACKING")
        print("="*50)
        print("1. Log waste")
        print("2. View report")
        print("3. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            log_waste()
        elif choice == '2':
            display_waste_report()
        elif choice == '3':
            break
        else:
            print("Invalid choice")
