"""
Database utility functions for the Restaurant Cashier System
Provides tools for database backup, verification, and maintenance
"""

import sqlite3
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from db.database import Database

def backup_database(backup_dir=None):
    """Create a backup of the database"""
    try:
        db = Database(clear_on_startup=False)  # Don't clear for utility operations
        db_info = db.get_database_info()
        
        if not db_info['exists']:
            print("Error: Database file not found")
            return False
        
        # Create backup directory if not specified
        if backup_dir is None:
            backup_dir = Path(__file__).parent.parent / "backups"
        
        backup_dir = Path(backup_dir)
        backup_dir.mkdir(exist_ok=True)
        
        # Create backup filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"cashier_backup_{timestamp}.db"
        backup_path = backup_dir / backup_filename
        
        # Copy database file
        shutil.copy2(db_info['path'], backup_path)
        
        print(f"Database backed up successfully to: {backup_path}")
        return True
        
    except Exception as e:
        print(f"Error creating backup: {e}")
        return False

def verify_database_integrity():
    """Verify database integrity using SQLite's integrity check"""
    try:
        db = Database(clear_on_startup=False)  # Don't clear for utility operations
        db_info = db.get_database_info()
        
        if not db_info['exists']:
            print("Error: Database file not found")
            return False
        
        db.connect()
        
        # Run integrity check
        db.cursor.execute("PRAGMA integrity_check")
        result = db.cursor.fetchone()
        
        if result[0] == "ok":
            print("Database integrity check passed")
            return True
        else:
            print(f"Database integrity check failed: {result[0]}")
            return False
            
    except Exception as e:
        print(f"Error verifying database integrity: {e}")
        return False
    finally:
        db.disconnect()

def get_database_stats():
    """Get database statistics"""
    try:
        db = Database(clear_on_startup=False)  # Don't clear for utility operations
        db_info = db.get_database_info()
        
        if not db_info['exists']:
            print("Error: Database file not found")
            return None
        
        db.connect()
        
        # Get table statistics
        stats = {}
        
        # Items count
        db.cursor.execute("SELECT COUNT(*) FROM items")
        stats['items_count'] = db.cursor.fetchone()[0]
        
        # Orders count
        db.cursor.execute("SELECT COUNT(*) FROM orders")
        stats['orders_count'] = db.cursor.fetchone()[0]
        
        # Total sales
        db.cursor.execute("SELECT SUM(total_price) FROM orders")
        total_sales = db.cursor.fetchone()[0]
        stats['total_sales'] = total_sales if total_sales else 0
        
        # Database size
        stats['file_size'] = db_info['size']
        stats['last_modified'] = db_info['modified']
        
        return stats
        
    except Exception as e:
        print(f"Error getting database stats: {e}")
        return None
    finally:
        db.disconnect()

def print_database_stats():
    """Print database statistics to console"""
    stats = get_database_stats()
    
    if stats is None:
        return
    
    print("\n=== Database Statistics ===")
    print(f"Total Items: {stats['items_count']}")
    print(f"Total Orders: {stats['orders_count']}")
    print(f"Total Sales: ${stats['total_sales']:.2f}")
    print(f"Database Size: {stats['file_size']} bytes")
    print(f"Last Modified: {stats['last_modified']}")
    print("==========================\n")

def reset_database():
    """Reset database to initial state (WARNING: This will delete all data)"""
    try:
        db = Database(clear_on_startup=False)  # Don't clear for utility operations
        db_info = db.get_database_info()
        
        if db_info['exists']:
            # Create backup before reset
            print("Creating backup before reset...")
            backup_database()
            
            # Remove existing database
            os.remove(db_info['path'])
            print("Existing database removed")
        
        # Reinitialize database
        print("Reinitializing database...")
        db.initialize_database()
        
        print("Database reset successfully!")
        return True
        
    except Exception as e:
        print(f"Error resetting database: {e}")
        return False

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python db_utils.py [command]")
        print("Commands:")
        print("  backup     - Create database backup")
        print("  verify     - Verify database integrity")
        print("  stats      - Show database statistics")
        print("  reset      - Reset database (WARNING: deletes all data)")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "backup":
        backup_database()
    elif command == "verify":
        verify_database_integrity()
    elif command == "stats":
        print_database_stats()
    elif command == "reset":
        confirm = input("WARNING: This will delete all data. Are you sure? (yes/no): ")
        if confirm.lower() == "yes":
            reset_database()
        else:
            print("Reset cancelled")
    else:
        print(f"Unknown command: {command}")
        sys.exit(1) 