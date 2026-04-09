"""Quality Control Module - Track temperature, quality checks, compliance."""

import json
from datetime import datetime
from .utils import load_json, save_json

QC_FILE = 'data/quality_control.json'

def load_qc_log():
    """Load quality control log."""
    return load_json(QC_FILE)

def save_qc_log(log):
    """Save QC log."""
    save_json(QC_FILE, log)

def log_temperature_check():
    """Log temperature check for refrigeration/oven."""
    log = load_qc_log()
    if 'temperature_logs' not in log:
        log['temperature_logs'] = []
    
    location = input("Location (Fridge/Freezer/Walk-in/Oven): ").strip()
    try:
        temp = float(input("Temperature (F): "))
        min_temp = float(input("Min acceptable temp (F): ") or "-40")
        max_temp = float(input("Max acceptable temp (F): ") or "41")
        
        status = "✓ PASS"if min_temp <= temp <= max_temp else "⚠️ FAIL"
        
        entry = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'location': location,
            'temperature': temp,
            'min_temp': min_temp,
            'max_temp': max_temp,
            'status': 'PASS' if min_temp <= temp <= max_temp else 'FAIL',
            'employee': input("Employee: ").strip()
        }
        
        log['temperature_logs'].append(entry)
        save_qc_log(log)
        print(f"{status} - {location}: {temp}°F")
    
    except ValueError:
        print("Invalid input")

def log_product_quality_check():
    """Log product quality check."""
    log = load_qc_log()
    if 'product_checks' not in log:
        log['product_checks'] = []
    
    product = input("Product name: ").strip()
    batch = input("Batch ID (or date): ").strip()
    
    print("Quality indicators (1-5, 5 being best):")
    try:
        appearance = int(input("Appearance: "))
        texture = int(input("Texture: "))
        taste = int(input("Taste: "))
        color = int(input("Color: "))
        
        avg_score = (appearance + texture + taste + color) / 4
        
        entry = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'product': product,
            'batch': batch,
            'appearance': appearance,
            'texture': texture,
            'taste': taste,
            'color': color,
            'average_score': avg_score,
            'notes': input("Notes: ").strip(),
            'passed': avg_score >= 4.0
        }
        
        log['product_checks'].append(entry)
        save_qc_log(log)
        result = "✓ PASS" if avg_score >= 4.0 else "⚠️ REVIEW"
        print(f"{result} - Average score: {avg_score:.1f}/5")
    
    except ValueError:
        print("Invalid input")

def log_sanitation_check():
    """Log sanitation/hygiene check."""
    log = load_qc_log()
    if 'sanitation_logs' not in log:
        log['sanitation_logs'] = []
    
    area = input("Area (Kitchen/Storage/Counter): ").strip()
    print("Sanitation checklist:")
    
    checks = {
        'Clean surfaces': input("  Clean surfaces? (y/n): ").lower() == 'y',
        'No pests': input("  No pests visible? (y/n): ").lower() == 'y',
        'Proper storage': input("  Proper food storage? (y/n): ").lower() == 'y',
        'Equipment clean': input("  Equipment clean? (y/n): ").lower() == 'y',
        'Proper labeling': input("  Proper date labels? (y/n): ").lower() == 'y'
    }
    
    passed = sum(checks.values())
    total = len(checks)
    
    entry = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'area': area,
        'checks': checks,
        'passed': passed,
        'total': total,
        'score': passed / total * 100,
        'employee': input("Inspector: ").strip()
    }
    
    log['sanitation_logs'].append(entry)
    save_qc_log(log)
    print(f"\n✓ Result: {passed}/{total} checks passed ({entry['score']:.0f}%)")

def display_qc_report():
    """Display QC compliance report."""
    log = load_qc_log()
    
    print("\n" + "="*60)
    print("QUALITY CONTROL REPORT")
    print("="*60)
    
    # Temperature logs
    temp_logs = log.get('temperature_logs', [])
    if temp_logs:
        print(f"\nTemperature Checks: {len(temp_logs)} total")
        failed_temps = sum(1 for t in temp_logs if t['status'] == 'FAIL')
        print(f"  Passed: {len(temp_logs) - failed_temps}")
        print(f"  Failed: {failed_temps}")
        if temp_logs:
            print("\n  Recent:")
            for entry in temp_logs[-5:]:
                print(f"    {entry['timestamp']} {entry['location']}: {entry['temperature']}°F {entry['status']}")
    
    # Product checks
    product_checks = log.get('product_checks', [])
    if product_checks:
        print(f"\nProduct QC Checks: {len(product_checks)} total")
        passed = sum(1 for p in product_checks if p['passed'])
        print(f"  Passed: {passed}")
        print(f"  Review needed: {len(product_checks) - passed}")
        avg_score = sum(p['average_score'] for p in product_checks) / len(product_checks)
        print(f"  Average Score: {avg_score:.1f}/5.0")
    
    # Sanitation
    san_logs = log.get('sanitation_logs', [])
    if san_logs:
        print(f"\nSanitation Checks: {len(san_logs)} total")
        avg_san = sum(s['score'] for s in san_logs) / len(san_logs)
        print(f"  Average Score: {avg_san:.0f}%")

def menu():
    """Quality control menu."""
    while True:
        print("\n" + "="*50)
        print("QUALITY CONTROL")
        print("="*50)
        print("1. Log temperature check")
        print("2. Log product quality")
        print("3. Log sanitation check")
        print("4. View QC report")
        print("5. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            log_temperature_check()
        elif choice == '2':
            log_product_quality_check()
        elif choice == '3':
            log_sanitation_check()
        elif choice == '4':
            display_qc_report()
        elif choice == '5':
            break
        else:
            print("Invalid choice")
