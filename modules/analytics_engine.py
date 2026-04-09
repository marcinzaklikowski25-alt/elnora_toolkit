"""Analytics Engine - Dashboard metrics, sales reports, profitability analysis."""

import json
from datetime import datetime, timedelta
from .utils import load_json, save_json
from .order_manager import load_orders

ANALYTICS_FILE = 'data/analytics.json'

def load_analytics():
    """Load analytics data."""
    return load_json(ANALYTICS_FILE)

def save_analytics(analytics):
    """Save analytics data."""
    save_json(ANALYTICS_FILE, analytics)

def calculate_daily_metrics(date_str=None):
    """Calculate metrics for a specific day."""
    if date_str is None:
        date_str = datetime.now().strftime('%Y-%m-%d')
    
    orders = load_orders()
    daily_orders = [o for o in orders if o.get('order_date', '').startswith(date_str)]
    
    total_revenue = sum(o.get('total_price', 0) for o in daily_orders if o.get('status') in ['completed', 'paid'])
    total_items = sum(len(o.get('items', [])) for o in daily_orders)
    completed_orders = sum(1 for o in daily_orders if o.get('status') in ['completed', 'paid'])
    pending_orders = sum(1 for o in daily_orders if o.get('status') not in ['completed', 'paid', 'cancelled'])
    
    return {
        'date': date_str,
        'total_revenue': total_revenue,
        'total_orders': len(daily_orders),
        'completed_orders': completed_orders,
        'pending_orders': pending_orders,
        'total_items_sold': total_items,
        'avg_order_value': total_revenue / len(daily_orders) if daily_orders else 0,
        'orders': daily_orders
    }

def get_top_sellers(days=30):
    """Get top selling items in the last N days."""
    orders = load_orders()
    item_sales = {}
    item_revenue = {}
    
    cutoff_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
    
    for order in orders:
        if order.get('order_date', '') >= cutoff_date and order.get('status') in ['completed', 'paid']:
            for item in order.get('items', []):
                item_name = item.get('recipe_name', 'Unknown')
                qty = item.get('quantity', 0)
                price = item.get('price', 0)
                
                item_sales[item_name] = item_sales.get(item_name, 0) + qty
                item_revenue[item_name] = item_revenue.get(item_name, 0) + (qty * price)
    
    # Sort by revenue
    sorted_items = sorted(item_revenue.items(), key=lambda x: x[1], reverse=True)
    return sorted_items[:10]  # Top 10

def get_revenue_trends(days=30):
    """Get revenue trends over time."""
    orders = load_orders()
    daily_revenue = {}
    
    for i in range(days):
        date = (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d')
        daily_orders = [o for o in orders if o.get('order_date', '').startswith(date) and o.get('status') in ['completed', 'paid']]
        daily_revenue[date] = sum(o.get('total_price', 0) for o in daily_orders)
    
    return dict(sorted(daily_revenue.items()))

def get_customer_metrics(days=30):
    """Get customer metrics."""
    orders = load_orders()
    
    cutoff_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
    recent_orders = [o for o in orders if o.get('order_date', '') >= cutoff_date]
    
    unique_customers = len(set(o.get('customer_id', '') for o in recent_orders))
    repeat_customers = {}
    
    for order in recent_orders:
        customer_id = order.get('customer_id', '')
        if customer_id:
            repeat_customers[customer_id] = repeat_customers.get(customer_id, 0) + 1
    
    repeat_customer_count = sum(1 for count in repeat_customers.values() if count > 1)
    
    return {
        'new_customers': unique_customers,
        'repeat_customers': repeat_customer_count,
        'repeat_rate': (repeat_customer_count / unique_customers * 100) if unique_customers > 0 else 0
    }

def calculate_profit_margins():
    """Calculate profitability metrics (requires recipe costing)."""
    try:
        from .recipe_scaler import calculate_recipe_cost
        orders = load_orders()
        
        total_revenue = 0
        total_cost = 0
        
        for order in orders:
            if order.get('status') in ['completed', 'paid']:
                total_revenue += order.get('total_price', 0)
                # Add up estimated costs
                for item in order.get('items', []):
                    # Estimate: use order item price as proxy
                    total_cost += item.get('price', 0) * 0.4  # Assume 40% COGS
        
        gross_profit = total_revenue - total_cost
        margin = (gross_profit / total_revenue * 100) if total_revenue > 0 else 0
        
        return {
            'total_revenue': total_revenue,
            'total_cost': total_cost,
            'gross_profit': gross_profit,
            'profit_margin': margin
        }
    except Exception as e:
        return {'error': str(e)}

def display_dashboard():
    """Display executive dashboard."""
    today_metrics = calculate_daily_metrics()
    top_sellers = get_top_sellers()
    revenue_7d = get_revenue_trends(7)
    customer_metrics = get_customer_metrics(30)
    profit_data = calculate_profit_margins()
    
    print("\n" + "="*70)
    print("📊 EXECUTIVE DASHBOARD")
    print("="*70)
    
    print(f"\n📅 TODAY ({today_metrics['date']}):")
    print(f"  Revenue:        ${today_metrics['total_revenue']:.2f}")
    print(f"  Orders:         {today_metrics['completed_orders']} completed, {today_metrics['pending_orders']} pending")
    print(f"  Items Sold:     {today_metrics['total_items_sold']}")
    print(f"  Avg Order:      ${today_metrics['avg_order_value']:.2f}")
    
    print(f"\n💰 FINANCIAL (Last 30 days):")
    print(f"  Total Revenue:  ${profit_data.get('total_revenue', 0):.2f}")
    print(f"  Est. COGS:      ${profit_data.get('total_cost', 0):.2f}")
    print(f"  Gross Profit:   ${profit_data.get('gross_profit', 0):.2f}")
    print(f"  Profit Margin:  {profit_data.get('profit_margin', 0):.1f}%")
    
    print(f"\n👥 CUSTOMERS (Last 30 days):")
    print(f"  New Customers:  {customer_metrics['new_customers']}")
    print(f"  Repeat Cust:    {customer_metrics['repeat_customers']}")
    print(f"  Repeat Rate:    {customer_metrics['repeat_rate']:.1f}%")
    
    print(f"\n⭐ TOP SELLERS (Last 30 days):")
    for i, (item, revenue) in enumerate(top_sellers[:5], 1):
        print(f"  {i}. {item:<30} ${revenue:.2f}")
    
    print(f"\n📈 DAILY REVENUE (Last 7 days):")
    for date, revenue in sorted(revenue_7d.items()):
        bar = "█" * int(revenue / 50)  # Scale bar
        print(f"  {date}: {bar} ${revenue:.2f}")

def generate_sales_report():
    """Generate detailed sales report."""
    start_date = input("Start date (YYYY-MM-DD): ").strip()
    end_date = input("End date (YYYY-MM-DD): ").strip()
    
    orders = load_orders()
    period_orders = [o for o in orders if start_date <= o.get('order_date', '') <= end_date 
                     and o.get('status') in ['completed', 'paid']]
    
    if not period_orders:
        print("No orders in this period.")
        return
    
    total_revenue = sum(o.get('total_price', 0) for o in period_orders)
    avg_order = total_revenue / len(period_orders)
    
    print("\n" + "="*60)
    print(f"SALES REPORT: {start_date} to {end_date}")
    print("="*60)
    print(f"Total Orders:     {len(period_orders)}")
    print(f"Total Revenue:    ${total_revenue:.2f}")
    print(f"Average Order:    ${avg_order:.2f}")
    print(f"Period Duration:  {(datetime.strptime(end_date, '%Y-%m-%d') - datetime.strptime(start_date, '%Y-%m-%d')).days + 1} days")
    print()
    
    # Item breakdown
    item_breakdown = {}
    for order in period_orders:
        for item in order.get('items', []):
            recipe = item.get('recipe_name', 'Unknown')
            item_breakdown[recipe] = item_breakdown.get(recipe, {'qty': 0, 'revenue': 0})
            item_breakdown[recipe]['qty'] += item.get('quantity', 0)
            item_breakdown[recipe]['revenue'] += item.get('quantity', 0) * item.get('price', 0)
    
    print("Item Breakdown:")
    print("-"*60)
    for recipe, data in sorted(item_breakdown.items(), key=lambda x: x[1]['revenue'], reverse=True):
        print(f"{recipe:<30} {data['qty']:>5} units  ${data['revenue']:>10.2f}")

def generate_profit_analysis():
    """Generate profitability analysis."""
    profit_data = calculate_profit_margins()
    
    print("\n" + "="*60)
    print("PROFIT & LOSS ANALYSIS")
    print("="*60)
    print(f"Total Revenue:    ${profit_data.get('total_revenue', 0):.2f}")
    print(f"Total COGS:       ${profit_data.get('total_cost', 0):.2f}")
    print(f"Gross Profit:     ${profit_data.get('gross_profit', 0):.2f}")
    print(f"Profit Margin:    {profit_data.get('profit_margin', 0):.1f}%")
    print()
    print("Estimated Expenses (typical bakery):")
    print(f"  Labor (30%):     ${profit_data.get('total_revenue', 0) * 0.30:.2f}")
    print(f"  Overhead (20%):  ${profit_data.get('total_revenue', 0) * 0.20:.2f}")
    print(f"  Other (10%):     ${profit_data.get('total_revenue', 0) * 0.10:.2f}")
    
    est_net_profit = profit_data.get('gross_profit', 0) - (profit_data.get('total_revenue', 0) * 0.60)
    print(f"\nEstimated Net Profit: ${est_net_profit:.2f}")

def menu():
    """Analytics menu."""
    while True:
        print("\n" + "="*50)
        print("ANALYTICS & REPORTS")
        print("="*50)
        print("1. View dashboard")
        print("2. Generate sales report")
        print("3. Profitability analysis")
        print("4. Top sellers")
        print("5. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            display_dashboard()
        
        elif choice == '2':
            generate_sales_report()
        
        elif choice == '3':
            generate_profit_analysis()
        
        elif choice == '4':
            top_sellers = get_top_sellers()
            print("\n" + "="*60)
            print("TOP SELLING ITEMS (Last 30 Days)")
            print("="*60)
            for i, (item, revenue) in enumerate(top_sellers, 1):
                print(f"{i}. {item:<30} ${revenue:.2f}")
        
        elif choice == '5':
            break
        
        else:
            print("Invalid choice")
