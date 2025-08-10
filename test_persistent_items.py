#!/usr/bin/env python3
"""
Test script for persistent items behavior
Verifies that items are preserved between application restarts
"""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from db.database import Database
from utils.db_utils import print_database_stats

def test_persistent_items():
    """Test that items persist between application restarts"""
    print("=== Testing Persistent Items Behavior ===\n")
    
    try:
        # Initialize database (should preserve items)
        print("1. Initializing database (should preserve existing items)...")
        db = Database(clear_on_startup=False)
        print("✓ Database initialized")
        
        # Check current items
        print("\n2. Checking current items...")
        items = db.get_all_items()
        print(f"✓ Found {len(items)} existing items")
        
        # Add a test item
        print("\n3. Adding a test item...")
        item_id = db.add_item("Persistent Test Burger", 15.99, "Main Course")
        print(f"✓ Added item with ID: {item_id}")
        
        # Verify the item was added
        items = db.get_all_items()
        test_item = None
        for item in items:
            if item['name'] == "Persistent Test Burger":
                test_item = item
                break
        
        if test_item:
            print("✓ Item was added successfully and persists in database")
        else:
            print("✗ Item was not added correctly")
            return False
        
        # Simulate application restart
        print("\n4. Simulating application restart...")
        db2 = Database(clear_on_startup=False)
        
        # Check if the item still exists after "restart"
        items = db2.get_all_items()
        test_item = None
        for item in items:
            if item['name'] == "Persistent Test Burger":
                test_item = item
                break
        
        if test_item:
            print("✓ Item persists after application restart")
        else:
            print("✗ Item was lost after restart")
            return False
        
        # Add another item to test multiple items
        print("\n5. Adding another test item...")
        item_id2 = db2.add_item("Persistent Test Pizza", 18.99, "Main Course")
        print(f"✓ Added second item with ID: {item_id2}")
        
        # Simulate another restart
        print("\n6. Simulating another application restart...")
        db3 = Database(clear_on_startup=False)
        
        # Check if both items exist
        items = db3.get_all_items()
        burger_found = False
        pizza_found = False
        
        for item in items:
            if item['name'] == "Persistent Test Burger":
                burger_found = True
            elif item['name'] == "Persistent Test Pizza":
                pizza_found = True
        
        if burger_found and pizza_found:
            print("✓ Both items persist after multiple restarts")
        else:
            print("✗ Some items were lost after restart")
            return False
        
        # Test manual deletion
        print("\n7. Testing manual item deletion...")
        db3.delete_item(item_id)
        items = db3.get_all_items()
        
        burger_found = False
        for item in items:
            if item['name'] == "Persistent Test Burger":
                burger_found = True
                break
        
        if not burger_found:
            print("✓ Manual deletion works correctly")
        else:
            print("✗ Manual deletion failed")
            return False
        
        # Clean up remaining test item
        print("\n8. Cleaning up remaining test data...")
        db3.delete_item(item_id2)
        items = db3.get_all_items()
        
        pizza_found = False
        for item in items:
            if item['name'] == "Persistent Test Pizza":
                pizza_found = True
                break
        
        if not pizza_found:
            print("✓ Cleanup successful")
        else:
            print("✗ Cleanup failed")
            return False
        
        print("\n=== Persistent Items Test Passed! ===")
        return True
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        return False

def test_no_automatic_clearing():
    """Test that items are not automatically cleared on startup"""
    print("\n=== Testing No Automatic Clearing ===\n")
    
    try:
        # Add some test items
        db = Database(clear_on_startup=False)
        item1_id = db.add_item("Test Item 1", 10.99, "Test")
        item2_id = db.add_item("Test Item 2", 12.99, "Test")
        print(f"✓ Added 2 test items")
        
        # Simulate restart
        db2 = Database(clear_on_startup=False)
        items = db2.get_all_items()
        
        # Count test items
        test_items = [item for item in items if item['name'].startswith("Test Item")]
        
        if len(test_items) == 2:
            print("✓ Items were not automatically cleared on startup")
            
            # Clean up
            for item in test_items:
                db2.delete_item(item['item_id'])
            print("✓ Cleanup completed")
            return True
        else:
            print(f"✗ Expected 2 test items, found {len(test_items)}")
            return False
            
    except Exception as e:
        print(f"✗ Test failed: {e}")
        return False

if __name__ == "__main__":
    print("Starting persistent items tests...\n")
    
    # Show initial stats
    print("Initial database statistics:")
    print_database_stats()
    
    # Run tests
    success1 = test_persistent_items()
    success2 = test_no_automatic_clearing()
    
    # Show final stats
    print("\nFinal database statistics:")
    print_database_stats()
    
    if success1 and success2:
        print("\n🎉 All persistent items tests passed!")
        print("The application now:")
        print("  ✓ Preserves all items between sessions")
        print("  ✓ Does not clear items on startup")
        print("  ✓ Only deletes items when manually deleted")
        print("  ✓ Maintains data persistence across restarts")
        sys.exit(0)
    else:
        print("\n❌ Some tests failed. Please check the implementation.")
        sys.exit(1) 