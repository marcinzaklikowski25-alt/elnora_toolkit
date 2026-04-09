"""Loyalty Program Module - Manage customer rewards and loyalty."""

import json
from datetime import datetime
from .utils import load_json, save_json

LOYALTY_FILE = 'data/loyalty_program.json'

def load_loyalty_program():
    """Load loyalty program data."""
    return load_json(LOYALTY_FILE)

def save_loyalty_program(program):
    """Save loyalty program."""
    save_json(LOYALTY_FILE, program)

def enroll_customer(customer_id, customer_name):
    """Enroll customer in loyalty program."""
    program = load_loyalty_program()
    if 'members' not in program:
        program['members'] = {}
    
    if customer_id in program['members']:
        print("Customer already enrolled.")
        return False
    
    member = {
        'customer_id': customer_id,
        'name': customer_name,
        'points': 0,
        'tier': 'bronze',  # bronze, silver, gold, platinum
        'lifetime_spent': 0,
        'enrollment_date': datetime.now().strftime('%Y-%m-%d'),
        'joined_date': datetime.now().strftime('%Y-%m-%d'),
        'last_visit': None
    }
    
    program['members'][customer_id] = member
    save_loyalty_program(program)
    return True

def add_points(customer_id, points, reason=""):
    """Add loyalty points to a customer."""
    program = load_loyalty_program()
    
    if customer_id not in program.get('members', {}):
        print("Customer not in loyalty program.")
        return False
    
    if 'transactions' not in program:
        program['transactions'] = []
    
    member = program['members'][customer_id]
    member['points'] += points
    member['last_visit'] = datetime.now().strftime('%Y-%m-%d')
    
    # Check tier upgrade
    if member['points'] >= 1000 and member['tier'] == 'bronze':
        member['tier'] = 'silver'
        print(f"✓ {member['name']} upgraded to SILVER tier!")
    elif member['points'] >= 2500 and member['tier'] == 'silver':
        member['tier'] = 'gold'
        print(f"✓ {member['name']} upgraded to GOLD tier!")
    elif member['points'] >= 5000 and member['tier'] == 'gold':
        member['tier'] = 'platinum'
        print(f"✓ {member['name']} upgraded to PLATINUM tier!")
    
    transaction = {
        'customer_id': customer_id,
        'points': points,
        'reason': reason,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    program['transactions'].append(transaction)
    save_loyalty_program(program)
    return True

def redeem_points(customer_id, points):
    """Redeem loyalty points."""
    program = load_loyalty_program()
    
    if customer_id not in program.get('members', {}):
        print("Customer not in loyalty program.")
        return False
    
    member = program['members'][customer_id]
    if member['points'] < points:
        print(f"Insufficient points. Available: {member['points']}")
        return False
    
    member['points'] -= points
    
    if 'redemptions' not in program:
        program['redemptions'] = []
    
    redemption = {
        'customer_id': customer_id,
        'points_redeemed': points,
        'date': datetime.now().strftime('%Y-%m-%d'),
        'reward': input("Reward: ").strip()
    }
    
    program['redemptions'].append(redemption)
    save_loyalty_program(program)
    return True

def get_member_status(customer_id):
    """Get member loyalty status."""
    program = load_loyalty_program()
    
    if customer_id not in program.get('members', {}):
        return None
    
    return program['members'][customer_id]

def display_loyalty_summary():
    """Display loyalty program summary."""
    program = load_loyalty_program()
    members = program.get('members', {})
    
    if not members:
        print("No loyalty members.")
        return
    
    print("\n" + "="*70)
    print("LOYALTY PROGRAM SUMMARY")
    print("="*70)
    print(f"Total Members: {len(members)}")
    
    tiers = {'bronze': 0, 'silver': 0, 'gold': 0, 'platinum': 0}
    total_points = 0
    
    for member in members.values():
        tier = member.get('tier', 'bronze')
        tiers[tier] += 1
        total_points += member.get('points', 0)
    
    print("\nByTier:")
    for tier, count in tiers.items():
        print(f"  {tier.title():<10} {count:>5} members")
    
    print(f"\nTotal Points Issued: {total_points:,}")
    
    print("\nTop Members:")
    top = sorted(members.items(), key=lambda x: x[1].get('points', 0), reverse=True)[:5]
    for i, (cid, member) in enumerate(top, 1):
        print(f"  {i}. {member['name']:<20} {member['points']:>6} pts ({member['tier'].title()})")

def menu():
    """Loyalty program menu."""
    while True:
        print("\n" + "="*50)
        print("LOYALTY PROGRAM")
        print("="*50)
        print("1. Loyalty program summary")
        print("2. View member status")
        print("3. Enroll new member")
        print("4. Add points to member")
        print("5. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            display_loyalty_summary()
        elif choice == '2':
            cid = input("Customer ID: ").strip()
            member = get_member_status(cid)
            if member:
                print(f"\n{member['name']}")
                print(f"  Tier: {member['tier'].title()}")
                print(f"  Points: {member['points']}")
                print(f"  Lifetime Spent: ${member.get('lifetime_spent', 0):.2f}")
                print(f"  Joined: {member['enrollment_date']}")
            else:
                print("Member not found")
        elif choice == '3':
            cid = input("Customer ID: ").strip()
            name = input("Customer name: ").strip()
            if enroll_customer(cid, name):
                print("✓ Customer enrolled")
        elif choice == '4':
            cid = input("Customer ID: ").strip()
            try:
                points = int(input("Points to add: "))
                reason = input("Reason (optional): ").strip()
                if add_points(cid, points, reason):
                    print(f"✓ Added {points} points")
            except ValueError:
                print("Invalid points")
        elif choice == '5':
            break
        else:
            print("Invalid choice")
