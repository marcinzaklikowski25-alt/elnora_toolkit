"""Production Planner Module - Schedule daily production, manage production runs."""

import json
from datetime import datetime, timedelta
from .utils import load_json, save_json

PRODUCTION_FILE = 'data/production_schedule.json'

def load_production_schedule():
    """Load production schedule."""
    return load_json(PRODUCTION_FILE)

def save_production_schedule(schedule):
    """Save production schedule."""
    save_json(PRODUCTION_FILE, schedule)

def plan_production_day():
    """Plan production for a specific day."""
    schedule = load_production_schedule()
    
    plan_date = input("Plan date (YYYY-MM-DD) or 'today': ").strip()
    if plan_date.lower() == 'today':
        plan_date = datetime.now().strftime('%Y-%m-%d')
    
    try:
        datetime.strptime(plan_date, '%Y-%m-%d')
    except ValueError:
        print("Invalid date format")
        return
    
    if plan_date not in schedule:
        schedule[plan_date] = {
            'date': plan_date,
            'recipes': {},
            'notes': '',
            'status': 'planned',
            'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    day_plan = schedule[plan_date]
    
    print(f"\nPlanning production for {plan_date}")
    print("="*50)
    print("Add recipes to today's production plan:")
    
    while True:
        recipe_name = input("Recipe name (or 'done'): ").strip()
        if recipe_name.lower() == 'done':
            break
        
        try:
            qty = int(input(f"Quantity of {recipe_name} to make: "))
            notes = input("Notes (optional): ").strip()
            
            day_plan['recipes'][recipe_name] = {
                'quantity': qty,
                'notes': notes,
                'status': 'queued',
                'started': None,
                'completed': None,
                'completed_qty': 0,
                'issues': []
            }
            print(f"✓ Added {qty} x {recipe_name}")
        
        except ValueError:
            print("Invalid quantity")
    
    day_plan['notes'] = input("Day notes (optional): ").strip()
    save_production_schedule(schedule)
    print(f"✓ Production plan for {plan_date} saved")

def update_production_status():
    """Update production status for a recipe."""
    schedule = load_production_schedule()
    
    if not schedule:
        print("No production schedules.")
        return
    
    plan_date = input("Date (YYYY-MM-DD): ").strip()
    if plan_date not in schedule:
        print("No plan for this date")
        return
    
    day_plan = schedule[plan_date]
    if not day_plan['recipes']:
        print("No recipes in this plan")
        return
    
    print(f"\nRecipes for {plan_date}:")
    recipes = list(day_plan['recipes'].keys())
    for i, recipe in enumerate(recipes, 1):
        info = day_plan['recipes'][recipe]
        print(f"{i}. {recipe} (qty: {info['quantity']}, status: {info['status']})")
    
    try:
        idx = int(input("Select recipe: ")) - 1
        recipe_name = recipes[idx]
        recipe_data = day_plan['recipes'][recipe_name]
        
        print(f"\n{recipe_name}:")
        print("1. Start production")
        print("2. Complete production")
        print("3. Log issue")
        print("4. Back")
        
        choice = input("Select: ").strip()
        
        if choice == '1':
            recipe_data['status'] = 'in_progress'
            recipe_data['started'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            print(f"✓ {recipe_name} production started")
        
        elif choice == '2':
            try:
                completed_qty = int(input(f"Quantity completed (of {recipe_data['quantity']}): "))
                if completed_qty > recipe_data['quantity']:
                    print("Cannot exceed planned quantity")
                    return
                recipe_data['completed_qty'] = completed_qty
                recipe_data['status'] = 'completed'
                recipe_data['completed'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                print(f"✓ {recipe_name} marked complete ({completed_qty}/{recipe_data['quantity']})")
            except ValueError:
                print("Invalid quantity")
        
        elif choice == '3':
            issue = input("Issue encountered: ").strip()
            recipe_data['issues'].append({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'description': issue
            })
            print("✓ Issue logged")
        
        save_production_schedule(schedule)
    
    except (ValueError, IndexError):
        print("Invalid selection")

def get_daily_summary(date_str):
    """Get production summary for a specific date."""
    schedule = load_production_schedule()
    
    if date_str not in schedule:
        return None
    
    day_plan = schedule[date_str]
    total_recipes = len(day_plan['recipes'])
    completed = sum(1 for r in day_plan['recipes'].values() if r['status'] == 'completed')
    in_progress = sum(1 for r in day_plan['recipes'].values() if r['status'] == 'in_progress')
    
    return {
        'date': date_str,
        'total_recipes': total_recipes,
        'completed': completed,
        'in_progress': in_progress,
        'planned': total_recipes - completed - in_progress,
        'recipes': day_plan['recipes']
    }

def display_production_dashboard():
    """Display production dashboard for today."""
    today = datetime.now().strftime('%Y-%m-%d')
    summary = get_daily_summary(today)
    
    print("\n" + "="*60)
    print("PRODUCTION DASHBOARD - TODAY")
    print("="*60)
    
    if not summary:
        print("No production plan for today")
        return
    
    print(f"Date: {summary['date']}")
    print(f"Total recipes: {summary['total_recipes']}")
    print(f"  ✓ Completed: {summary['completed']}")
    print(f"  ⏳ In Progress: {summary['in_progress']}")
    print(f"  ⏱ Queued: {summary['planned']}")
    print()
    
    print("Recipe Details:")
    print("-"*60)
    for recipe_name, recipe_data in summary['recipes'].items():
        status_icon = {'queued': '⏱', 'in_progress': '⏳', 'completed': '✓'}
        status = status_icon.get(recipe_data['status'], '?')
        print(f"{status} {recipe_name}")
        print(f"    Planned: {recipe_data['quantity']} | Completed: {recipe_data['completed_qty']}")
        if recipe_data['issues']:
            print(f"    ⚠️ Issues: {len(recipe_data['issues'])}")
            for issue in recipe_data['issues']:
                print(f"       - {issue['description']}")

def generate_production_report():
    """Generate production report."""
    schedule = load_production_schedule()
    
    if not schedule:
        print("No production data.")
        return
    
    # Analyze last 7 days
    today = datetime.now()
    total_completed = 0
    total_planned = 0
    issues_count = 0
    
    print("\n" + "="*60)
    print("PRODUCTION REPORT - Last 30 Days")
    print("="*60)
    
    for date_str, day_plan in sorted(schedule.items())[-30:]:
        total_recipes = len(day_plan['recipes'])
        completed = sum(1 for r in day_plan['recipes'].values() if r['status'] == 'completed')
        total_planned += total_recipes
        total_completed += completed
        day_issues = sum(len(r.get('issues', [])) for r in day_plan['recipes'].values())
        issues_count += day_issues
        
        completion_rate = (completed / total_recipes * 100) if total_recipes > 0 else 0
        print(f"{date_str}: {completed}/{total_recipes} recipes ({completion_rate:.0f}%) | Issues: {day_issues}")
    
    if total_planned > 0:
        overall_rate = total_completed / total_planned * 100
        print(f"\nOverall Completion Rate: {overall_rate:.1f}%")
        print(f"Total Issues: {issues_count}")

def menu():
    """Production planner menu."""
    while True:
        print("\n" + "="*50)
        print("PRODUCTION PLANNER")
        print("="*50)
        print("1. View daily dashboard")
        print("2. Plan production day")
        print("3. Update recipe status")
        print("4. View production report")
        print("5. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            display_production_dashboard()
        
        elif choice == '2':
            plan_production_day()
        
        elif choice == '3':
            update_production_status()
        
        elif choice == '4':
            generate_production_report()
        
        elif choice == '5':
            break
        
        else:
            print("Invalid choice")
