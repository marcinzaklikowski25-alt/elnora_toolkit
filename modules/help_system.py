"""Help & Documentation System - In-app help and user guides."""

HELP_TOPICS = {
    'inventory': {
        'title': 'Inventory Management',
        'description': 'Track ingredient stock, monitor reorder points, manage suppliers.',
        'tips': [
            'Set reorder points based on typical usage patterns',
            'Track cost per unit for accurate inventory valuation',
            'Review inventory weekly to identify slow-moving items',
            'Use low-stock alerts to prevent production delays'
        ]
    },
    'production': {
        'title': 'Production Planning',
        'description': 'Plan daily production, track status, manage recipes.',
        'tips': [
            'Plan production the day before based on orders',
            'Update recipe status regularly to track progress',
            'Log any production issues for continuous improvement',
            'Review daily summaries to optimize production runs'
        ]
    },
    'analytics': {
        'title': 'Analytics & Reports',
        'description': 'View dashboard metrics, sales reports, profitability analysis.',
        'tips': [
            'Check dashboard daily for key metrics',
            'Generate weekly sales reports to track trends',
            'Monitor profit margins to optimize pricing',
            'Identify top sellers for promotional opportunities'
        ]
    },
    'quality': {
        'title': 'Quality Control',
        'description': 'Log temperature checks, product quality, sanitation compliance.',
        'tips': [
            'Check temperatures at least twice daily',
            'Log quality checks after major production runs',
            'Maintain detailed sanitation logs for compliance',
            'Address failed checks immediately'
        ]
    },
    'employees': {
        'title': 'Employee Management',
        'description': 'Manage accounts, time tracking, scheduling, roles.',
        'tips': [
            'Require strong passwords for security',
            'Review timesheets weekly for accuracy',
            'Use RFID tags for quick clock-in/out',
            'Change default admin password immediately',
            'Regularly audit employee access levels'
        ]
    },
    'security': {
        'title': 'Security & Access Control',
        'description': 'System security, password management, access control.',
        'tips': [
            'Change default admin/admin password immediately after setup',
            'Use strong, unique passwords for all accounts',
            'Regularly review employee access permissions',
            'Enable RFID authentication for enhanced security',
            'Monitor login attempts and account changes'
        ]
    },
    'recipes': {
        'title': 'Recipe Management',
        'description': 'Store recipes, calculate nutrition, scale batches.',
        'tips': [
            'Include detailed ingredient lists with units',
            'Use nutrition database for ingredient info',
            'Test recipes before adding to bestsellers',
            'Update recipes based on customer feedback'
        ]
    },
    'orders': {
        'title': 'Order Management',
        'description': 'Create, track, and manage customer orders.',
        'tips': [
            'Get deposits for large orders',
            'Set realistic delivery times',
            'Track order status for customer updates',
            'Follow up after delivery for feedback'
        ]
    },
    'loyalty': {
        'title': 'Loyalty Program',
        'description': 'Manage customer rewards and tier progression.',
        'tips': [
            'Award points for each purchase (1 point per $1 spent)',
            'Offer bonus points for referrals',
            'Create tier-specific perks (discounts, free items)',
            'Reset tiers quarterly to maintain engagement'
        ]
    },
    'marketing': {
        'title': 'Marketing & Promotions',
        'description': 'Create promo codes, manage campaigns, track promotions.',
        'tips': [
            'Create seasonal campaigns around holidays',
            'Use promo codes to track marketing ROI',
            'Limit uses to prevent excessive discounting',
            'Combine with loyalty program for higher value'
        ]
    },
    'backup': {
        'title': 'Backup & Restore',
        'description': 'Automated backups and data recovery.',
        'tips': [
            'Create daily backups automatically',
            'Keep backups on separate storage (cloud)',
            'Test restore procedures quarterly',
            'Maintain at least 2 weeks of backup history'
        ]
    }
}

def display_help_topic(topic):
    """Display help for a specific topic."""
    if topic not in HELP_TOPICS:
        print("Topic not found.")
        return
    
    help_info = HELP_TOPICS[topic]
    
    print("\n" + "="*60)
    print(f"HELP: {help_info['title']}")
    print("="*60)
    print(f"\n{help_info['description']}\n")
    
    print("Tips:")
    for i, tip in enumerate(help_info['tips'], 1):
        print(f"  {i}. {tip}")

def list_all_topics():
    """List all available help topics."""
    print("\n" + "="*60)
    print("HELP TOPICS")
    print("="*60)
    for i, (topic, info) in enumerate(HELP_TOPICS.items(), 1):
        print(f"{i}. {info['title']}")
        print(f"   {info['description']}\n")

def get_quick_start_guide():
    """Display quick start guide for new users."""
    guide = """
╔════════════════════════════════════════════════════════════════╗
║          ELNORA BAKERY TOOLKIT - QUICK START GUIDE             ║
╚════════════════════════════════════════════════════════════════╝

FIRST TIME SETUP:
  1. Create an admin account (done automatically)
  2. Add employees with appropriate roles
  3. Set up inventory by entering ingredient stock levels
  4. Create or import recipes (use bestsellers library!)
  5. Configure suppliers for procurement

DAILY OPERATIONS:
  1. Check dashboard for daily metrics
  2. Review production plan for the day
  3. Monitor low-stock alerts
  4. Log orders as they come in
  5. Track production status
  6. Log quality checks
  7. Update inventory as items are used

WEEKLY TASKS:
  1. Generate sales reports
  2. Review top sellers
  3. Check supplier performance
  4. Analyze profit margins
  5. Review employee timesheets

KEY FEATURES:
  ✓ Inventory Management - Track stock and reorder points
  ✓ Production Planning - Schedule daily production
  ✓ Analytics Dashboard - View sales and profit metrics
  ✓ Quality Control - Log temperatures and quality checks
  ✓ Employee Management - Time tracking and roles
  ✓ Recipe Management - Store and scale recipes
  ✓ Supplier Management - Track vendors and delivery
  ✓ Loyalty Program - Manage customer rewards
  ✓ Marketing Tools - Create promo codes and campaigns
  ✓ Backup & Restore - Automated data protection
  ✓ Waste Tracking - Monitor food waste and costs
  ✓ Order Management - Process and track orders

NEED HELP?
  Type 'help' in any prompt, use Help & Documentation menu,
  or refer to specific module help topics.
"""
    print(guide)

def menu():
    """Help and documentation menu."""
    while True:
        print("\n" + "="*50)
        print("HELP & DOCUMENTATION")
        print("="*50)
        print("1. Quick start guide")
        print("2. Browse topics")
        print("3. Get help on specific topic")
        print("4. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            get_quick_start_guide()
        
        elif choice == '2':
            list_all_topics()
        
        elif choice == '3':
            print("\nAvailable topics:")
            topics = list(HELP_TOPICS.keys())
            for i, t in enumerate(topics, 1):
                print(f"  {i}. {HELP_TOPICS[t]['title']}")
            
            try:
                topic_idx = int(input("Select topic: ")) - 1
                if 0 <= topic_idx < len(topics):
                    display_help_topic(topics[topic_idx])
            except ValueError:
                print("Invalid selection")
        
        elif choice == '4':
            break
        
        else:
            print("Invalid choice")
