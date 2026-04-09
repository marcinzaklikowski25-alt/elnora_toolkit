"""Marketing Tools Module - Manage promotions, discounts, and campaigns."""

import json
from datetime import datetime, timedelta
from .utils import load_json, save_json

MARKETING_FILE = 'data/marketing_campaigns.json'

def load_campaigns():
    """Load marketing campaigns."""
    return load_json(MARKETING_FILE)

def save_campaigns(campaigns):
    """Save campaigns."""
    save_json(MARKETING_FILE, campaigns)

def create_promo_code():
    """Create a promotional discount code."""
    campaigns = load_campaigns()
    if 'promo_codes' not in campaigns:
        campaigns['promo_codes'] = {}
    
    code = input("Promo code (e.g., SUMMER20): ").strip().upper()
    if code in campaigns['promo_codes']:
        print("Code already exists.")
        return
    
    try:
        discount_type = input("Type (percentage/fixed): ").strip().lower()
        discount_value = float(input("Discount value: "))
        min_purchase = float(input("Min purchase ($): ") or "0")
        max_uses = int(input("Max uses (0 for unlimited): ") or "0")
        
        start_date = input("Start date (YYYY-MM-DD): ").strip()
        end_date = input("End date (YYYY-MM-DD): ").strip()
        
        promo = {
            'code': code,
            'discount_type': discount_type,  # 'percentage' or 'fixed'
            'discount_value': discount_value,
            'min_purchase': min_purchase,
            'max_uses': max_uses,
            'current_uses': 0,
            'start_date': start_date,
            'end_date': end_date,
            'active': True,
            'created': datetime.now().strftime('%Y-%m-%d'),
            'description': input("Description: ").strip()
        }
        
        campaigns['promo_codes'][code] = promo
        save_campaigns(campaigns)
        print(f"✓ Promo code created: {code}")
    
    except ValueError:
        print("Invalid input")

def validate_promo_code(code, purchase_amount):
    """Validate if a promo code can be used."""
    campaigns = load_campaigns()
    promo_codes = campaigns.get('promo_codes', {})
    
    code_upper = code.strip().upper()
    if code_upper not in promo_codes:
        return {'valid': False, 'message': 'Code not found'}
    
    promo = promo_codes[code_upper]
    today = datetime.now().strftime('%Y-%m-%d')
    
    if not promo.get('active'):
        return {'valid': False, 'message': 'Code is inactive'}
    
    if today < promo.get('start_date') or today > promo.get('end_date'):
        return {'valid': False, 'message': 'Code expired or not yet active'}
    
    if purchase_amount < promo.get('min_purchase', 0):
        return {'valid': False, 'message': f"Minimum purchase ${promo['min_purchase']} required"}
    
    if promo.get('max_uses') > 0 and promo.get('current_uses', 0) >= promo['max_uses']:
        return {'valid': False, 'message': 'Code usage limit reached'}
    
    # Calculate discount
    if promo['discount_type'] == 'percentage':
        discount = purchase_amount * (promo['discount_value'] / 100)
    else:
        discount = promo['discount_value']
    
    return {
        'valid': True,
        'discount': discount,
        'final_amount': purchase_amount - discount
    }

def apply_promo_code(code):
    """Apply a promo code to an order."""
    campaigns = load_campaigns()
    promo = campaigns['promo_codes'].get(code.upper())
    
    if promo:
        promo['current_uses'] += 1
        save_campaigns(campaigns)

def create_seasonal_campaign():
    """Create a seasonal marketing campaign."""
    campaigns = load_campaigns()
    if 'campaigns' not in campaigns:
        campaigns['campaigns'] = {}
    
    campaign_name = input("Campaign name (e.g., Holiday Special): ").strip()
    
    campaign = {
        'name': campaign_name,
        'start_date': input("Start date (YYYY-MM-DD): ").strip(),
        'end_date': input("End date (YYYY-MM-DD): ").strip(),
        'description': input("Description: ").strip(),
        'featured_items': [],
        'discount_percent': float(input("Campaign discount (%): ") or "0"),
        'budget': float(input("Marketing budget ($): ") or "0"),
        'created': datetime.now().strftime('%Y-%m-%d')
    }
    
    campaigns['campaigns'][campaign_name] = campaign
    save_campaigns(campaigns)
    print(f"✓ Campaign created: {campaign_name}")

def display_active_promotions():
    """Display currently active promotions."""
    campaigns = load_campaigns()
    today = datetime.now().strftime('%Y-%m-%d')
    
    print("\n" + "="*70)
    print("ACTIVE PROMOTIONS")
    print("="*70)
    
    promo_codes = campaigns.get('promo_codes', {})
    active_promos = [p for p in promo_codes.values() 
                    if p.get('active') and p['start_date'] <= today <= p['end_date']]
    
    if not active_promos:
        print("No active promotions.")
        return
    
    print(f"\nPromo Codes ({len(active_promos)} active):")
    for promo in active_promos:
        if promo['discount_type'] == 'percentage':
            discount_str = f"{promo['discount_value']:.0f}%"
        else:
            discount_str = f"${promo['discount_value']:.2f}"
        
        print(f"  {promo['code']:<15} {discount_str:<10} (Uses: {promo['current_uses']}/{promo['max_uses'] or '∞'})")
        if promo.get('description'):
            print(f"    {promo['description']}")
    
    campaigns_list = campaigns.get('campaigns', {})
    active_campaigns = [c for c in campaigns_list.values() 
                       if c['start_date'] <= today <= c['end_date']]
    
    if active_campaigns:
        print(f"\nCampaigns ({len(active_campaigns)} active):")
        for camp in active_campaigns:
            print(f"  {camp['name']:<30} -{camp['discount_percent']:.0f}% (Budget: ${camp['budget']:.2f})")

def menu():
    """Marketing menu."""
    while True:
        print("\n" + "="*50)
        print("MARKETING TOOLS")
        print("="*50)
        print("1. View active promotions")
        print("2. Create promo code")
        print("3. Create campaign")
        print("4. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            display_active_promotions()
        elif choice == '2':
            create_promo_code()
        elif choice == '3':
            create_seasonal_campaign()
        elif choice == '4':
            break
        else:
            print("Invalid choice")
