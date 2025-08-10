#!/usr/bin/env python3
"""
Test script for clean startup behavior
Verifies that the application starts with no items and only loads manually added items
"""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from db.database import Database
from utils.db_utils import print_database_stats

def test_clean_startup():
    """Test that the application starts with a clean database"""
    print("=== Testing Clean Startup Behavior ===\n")
    
    try:
        # Initialize database (this should clear all items)
        print("1. Initializing database (should clear all items)...")
        db = Database(clear_on_startup=True)
        print("✓ Database initialized")
        
        # Check if items table is empty
        print("\n2. Checking if items table is empty...")
        items = db.get_all_items()
        if len(items) == 0:
            print("✓ Items table is empty (no default items loaded)")
        else:
            print(f"✗ Items table has {len(items)} items (should be empty)")
            for item in items:
                print(f"  - {item['name']} (${item['price']})")
            return False
        
        # Add a test item manually
        print("\n3. Adding a test item manually...")
        item_id = db.add_item("Test Pizza", 12.99, "Main Course")
        print(f"✓ Added item with ID: {item_id}")
        
        # Verify the item was added
        items = db.get_all_items()
        if len(items) == 1 and items[0]['name'] == "Test Pizza":
            print("✓ Item was added successfully and persists in database")
        else:
            print("✗ Item was not added correctly")
            return False
        
        # Create a new database instance to simulate app restart
        print("\n4. Simulating application restart...")
        db2 = Database(clear_on_startup=True)
        
        # Check if the item still exists after "restart"
        items = db2.get_all_items()
        if len(items) == 1 and items[0]['name'] == "Test Pizza":
            print("✓ Item persists after application restart")
        else:
            print("✗ Item was lost after restart")
            return False
        
        # Clean up
        print("\n5. Cleaning up test data...")
        db2.delete_item(item_id)
        items = db2.get_all_items()
        if len(items) == 0:
            print("✓ Cleanup successful")
        else:
            print("✗ Cleanup failed")
            return False
        
        print("\n=== Clean Startup Test Passed! ===")
        return True
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        return False

def test_no_default_items():
    """Test that no default items are loaded"""
    print("\n=== Testing No Default Items ===\n")
    
    try:
        # Initialize database
        db = Database(clear_on_startup=True)
        
        # Check items
        items = db.get_all_items()
        
        # Look for any default/sample items
        default_item_names = [
            'Burger', 'Pizza Margherita', 'Caesar Salad', 'French Fries',
            'Chicken Wings', 'Pasta Carbonara', 'Ice Cream', 'Coffee',
            'Soft Drink', 'Cheesecake'
        ]
        
        found_defaults = []
        for item in items:
            if item['name'] in default_item_names:
                found_defaults.append(item['name'])
        
        if found_defaults:
            print(f"✗ Found default items: {found_defaults}")
            return False
        else:
            print("✓ No default items found")
            return True
            
    except Exception as e:
        print(f"✗ Test failed: {e}")
        return False

if __name__ == "__main__":
    print("Starting clean startup tests...\n")
    
    # Show initial stats
    print("Initial database statistics:")
    print_database_stats()
    
    # Run tests
    success1 = test_clean_startup()
    success2 = test_no_default_items()
    
    # Show final stats
    print("\nFinal database statistics:")
    print_database_stats()
    
    if success1 and success2:
        print("\n🎉 All clean startup tests passed!")
        print("The application now:")
        print("  ✓ Starts with no items")
        print("  ✓ Only loads manually added items")
        print("  ✓ Persists user data between sessions")
        print("  ✓ Does not load any default items")
        sys.exit(0)
    else:
        print("\n❌ Some tests failed. Please check the implementation.")
        sys.exit(1) 