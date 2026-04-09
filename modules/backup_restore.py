"""Backup & Restore Module - Automated data backups and recovery."""

import json
import shutil
import os
from datetime import datetime
from pathlib import Path

def create_backup():
    """Create a full backup of all data files."""
    data_dir = Path('data')
    backup_dir = Path('backups')
    
    # Create backups folder if not exists
    backup_dir.mkdir(exist_ok=True)
    
    # Create timestamped backup folder
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_folder = backup_dir / f'backup_{timestamp}'
    backup_folder.mkdir(exist_ok=True)
    
    if not data_dir.exists():
        print("No data to backup.")
        return False
    
    # Copy all JSON files
    backup_count = 0
    for file in data_dir.glob('*.json'):
        try:
            shutil.copy2(file, backup_folder / file.name)
            backup_count += 1
        except Exception as e:
            print(f"Error backing up {file.name}: {e}")
    
    # Create manifest
    manifest = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'files_backed_up': backup_count,
        'backup_folder': str(backup_folder)
    }
    
    with open(backup_folder / 'manifest.json', 'w') as f:
        json.dump(manifest, f, indent=2)
    
    print(f"✓ Backup created: {backup_folder}")
    print(f"  Files backed up: {backup_count}")
    return True

def list_backups():
    """List all available backups."""
    backup_dir = Path('backups')
    
    if not backup_dir.exists():
        print("No backups found.")
        return []
    
    backups = sorted([d for d in backup_dir.iterdir() if d.is_dir()], reverse=True)
    
    if not backups:
        print("No backups found.")
        return []
    
    print("\nAvailable Backups:")
    for i, backup in enumerate(backups, 1):
        manifest_file = backup / 'manifest.json'
        if manifest_file.exists():
            with open(manifest_file) as f:
                manifest = json.load(f)
                print(f"{i}. {backup.name} ({manifest.get('timestamp', 'N/A')}) - {manifest.get('files_backed_up', 0)} files")
        else:
            print(f"{i}. {backup.name}")
    
    return backups

def restore_backup():
    """Restore data from a backup."""
    backups = list_backups()
    
    if not backups:
        return
    
    try:
        choice = int(input("Select backup to restore (or 0 to cancel): ")) - 1
        if choice == -1:
            print("Cancelled")
            return
        
        if 0 <= choice < len(backups):
            backup_folder = backups[choice]
            data_dir = Path('data')
            
            confirm = input(f"Restore from {backup_folder.name}? This will overwrite current data. (yes/no): ")
            if confirm.lower() in ['yes', 'y']:
                # Backup current data first
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                manual_backup = Path('backups') / f'pre_restore_{timestamp}'
                manual_backup.mkdir(parents=True, exist_ok=True)
                
                for file in data_dir.glob('*.json'):
                    shutil.copy2(file, manual_backup / file.name)
                
                # Restore from selected backup
                restored_count = 0
                for file in backup_folder.glob('*.json'):
                    if file.name != 'manifest.json':
                        shutil.copy2(file, data_dir / file.name)
                        restored_count += 1
                
                print(f"✓ Restored {restored_count} files from {backup_folder.name}")
                print(f"  Previous data saved to: {manual_backup.name}")
    
    except (ValueError, IndexError):
        print("Invalid selection")

def auto_backup_check():
    """Check if auto-backup is needed (daily backup)."""
    backups_dir = Path('backups')
    if not backups_dir.exists():
        return True
    
    backups = sorted(backups_dir.glob('backup_*'), reverse=True)
    
    if not backups:
        return True
    
    # Check if last backup is older than 1 day
    last_backup = backups[0]
    last_backup_time = datetime.strptime(last_backup.name.split('_')[1] + '_' + last_backup.name.split('_')[2], '%Y%m%d_%H%M%S')
    
    time_diff = datetime.now() - last_backup_time
    return time_diff.total_seconds() > 86400  # 24 hours

def menu():
    """Backup/Restore menu."""
    while True:
        print("\n" + "="*50)
        print("BACKUP & RESTORE")
        print("="*50)
        print("1. Create backup now")
        print("2. View backups")
        print("3. Restore from backup")
        print("4. Back")
        
        choice = input("\nSelect: ").strip()
        
        if choice == '1':
            create_backup()
        elif choice == '2':
            list_backups()
        elif choice == '3':
            restore_backup()
        elif choice == '4':
            break
        else:
            print("Invalid choice")
