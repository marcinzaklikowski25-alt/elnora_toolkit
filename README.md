# ELNORA BAKERY OPERATIONS TOOLKIT

A comprehensive bakery management system with both Command Line Interface (CLI) and Graphical User Interface (GUI) options.

## Features

### 🏪 Complete Bakery Management
- **Order Management**: Professional POS system with order tracking, status management, and payment processing
- **Customer Management**: Customer database with loyalty tracking and contact information
- **Recipe Management**: Recipe scaling, nutritional analysis, and menu integration
- **Ingredient Management**: Inventory tracking, cost management, and supplier information
- **Unit Converter**: Professional baking unit conversions with baker's percentages
- **Batch Costing**: Production cost calculations for large batches
- **Nutrition Database**: Comprehensive nutritional information for ingredients
- **Business Analytics**: Sales reports, customer analytics, and business intelligence

### 📊 Order Management System
- Sequential order numbering (ORD-0001, ORD-0002, etc.)
- Order status tracking (pending → confirmed → preparing → ready → completed)
- Payment processing (cash, card, account, online, check)
- Order types (dine-in, takeout, delivery, catering, phone, online)
- Customer integration with loyalty points
- Recipe-based ordering with automatic pricing
- Professional receipt generation
- Order history and analytics

## Installation

1. Ensure Python 3.6+ is installed
2. No additional dependencies required (uses built-in Tkinter for GUI)
3. Run the toolkit from the project directory

## Usage

### Launcher (Recommended)
```bash
python launcher.py
```
Choose between CLI and GUI versions.

### Direct CLI Version
```bash
python cli.py
```

### Direct GUI Version
```bash
python gui.py
```

## Interface Comparison

### CLI Version (cli.pi)
- **Best for**: Power users, keyboard navigation, detailed operations
- **Features**: Full functionality, all advanced features available
- **Advantages**: Fast navigation, comprehensive options, no GUI overhead

### GUI Version (gui.py)
- **Best for**: New users, visual interface, quick operations
- **Features**: Dashboard, order creation wizard, visual order management
- **Advantages**: User-friendly, visual feedback, modern interface

## Module Overview

### 1. Recipes 🍞
- Create and manage recipes
- Scale recipes for different batch sizes
- Nutritional analysis
- Pizza size scaling (Small/Medium/Large/XL)
- Recipe search and categorization

### 2. Batch Costing 📊
- Calculate production costs
- Ingredient cost analysis
- Profit margin calculations
- Recipe-based costing

### 3. Ingredient Manager 📦
- Inventory management
- Cost tracking and history
- Supplier management
- Low stock alerts
- Category organization

### 4. Unit Converter ⚖️
- Professional baking conversions
- Baker's percentage calculator
- Custom conversion favorites
- Ingredient-specific conversions

### 5. Customer Manager 👥
- Customer database
- Loyalty program management
- Contact information
- Order history per customer
- Customer categories

### 6. Order Manager 📝
- Complete POS system
- Order creation and tracking
- Status management
- Payment processing
- Receipt generation
- Customer analytics- Employee login and role-based access control
- Time clock support with clock in/out and timesheets
### 7. Nutrition Database 🥗
- Comprehensive ingredient database
- Nutritional information
- Search and filtering
- Custom ingredient addition

## Data Storage

All data is stored in JSON files in the `data/` directory:
- `orders.json` - Order history and details
- `customers.json` - Customer information
- `recipes.json` - Recipe database
- `ingredients.json` - Ingredient inventory
- `custom_conversions.json` - Custom unit conversions
- `order_templates.json` - Saved order templates

Reports and exports are saved to the `exports/` directory.

## Keyboard Shortcuts (CLI)

- Use number keys to navigate menus
- Press Enter to confirm selections
- Type 'back' or 'exit' to return to previous menu
- Use Ctrl+C to exit at any time

## GUI Features

### Dashboard
- Key metrics overview
- Recent orders display
- Quick access to main functions
- Secure employee login with role-based module access

### Order Creation Wizard
- Customer selection
- Recipe-based item addition
- Custom item entry
- Delivery information
- Special instructions
- Automatic calculations

### Order Management
- Visual order list with filtering
- Double-click for order details
- Status updates
- Payment processing
- Receipt printing

## Business Intelligence

### Analytics Available
- Daily/weekly/monthly sales
- Customer spending patterns
- Popular items analysis
- Order type distribution
- Payment method trends
- Peak business hours

### Export Options
- CSV exports for orders
- Customer history reports
- Summary analytics
- Professional receipts

## Support

For issues or questions:
1. Check the data files are not corrupted
2. Ensure proper Python installation
3. Verify file permissions for data directory
4. Use CLI version for troubleshooting

## Version History

- **v2.0**: Complete GUI implementation, enhanced Order Manager
- **v1.5**: Order Manager overhaul, recipe integration
- **v1.0**: Initial toolkit with all core modules

---

**ELNORA BAKERY** - Professional Bakery Management Solutions 🏪✨