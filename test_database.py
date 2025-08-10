#!/usr/bin/env python3
"""
Test script for database operations
Verifies that all CRUD operations work correctly and data persists
"""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from db.database import Database
from utils.db_utils import print_database_stats

def test_database_operations():
    """Test all database operations"""
    print("=== Testing Database Operations ===\n")
    
    try:
        # Initialize database
        print("1. Initializing database...")
        db = Database(clear_on_startup=False)  # Don't clear for this test
        print("✓ Database initialized successfully")
        
        # Test adding items
        print("\n2. Testing item operations...")
        
        # Add a test item
        item_id = db.add_item("Test Burger", 9.99, "Test Category")
        print(f"✓ Added item with ID: {item_id}")
        
        # Get the item
        item = db.get_item_by_id(item_id)
        if item:
            print(f"✓ Retrieved item: {item['name']} - ${item['price']}")
        else:
            print("✗ Failed to retrieve item")
            return False
        
        # Update the item
        success = db.update_item(item_id, "Updated Test Burger", 10.99, "Updated Category")
        if success:
            print("✓ Updated item successfully")
        else:
            print("✗ Failed to update item")
            return False
        
        # Verify update
        updated_item = db.get_item_by_id(item_id)
        if updated_item and updated_item['name'] == "Updated Test Burger":
            print("✓ Update verified")
        else:
            print("✗ Update verification failed")
            return False
        
        # Test order operations
        print("\n3. Testing order operations...")
        
        # Create an order
        order_items = [
            {
                'item_id': item_id,
                'name': updated_item['name'],
                'price': updated_item['price'],
                'quantity': 2
            }
        ]
        
        order_id = db.create_order(order_items)
        print(f"✓ Created order with ID: {order_id}")
        
        # Get the order
        order_data = db.get_order_by_id(order_id)
        if order_data:
            print(f"✓ Retrieved order: ${order_data['order']['total_price']}")
        else:
            print("✗ Failed to retrieve order")
            return False
        
        # Test search functionality
        print("\n4. Testing search functionality...")
        search_results = db.search_items("Test")
        if search_results:
            print(f"✓ Search found {len(search_results)} items")
        else:
            print("✗ Search failed")
            return False
        
        # Test getting all items and orders
        print("\n5. Testing data retrieval...")
        all_items = db.get_all_items()
        all_orders = db.get_all_orders()
        print(f"✓ Retrieved {len(all_items)} items and {len(all_orders)} orders")
        
        # Test delete operations
        print("\n6. Testing delete operations...")
        
        # Delete the order
        success = db.delete_order(order_id)
        if success:
            print("✓ Deleted order successfully")
        else:
            print("✗ Failed to delete order")
            return False
        
        # Delete the item
        success = db.delete_item(item_id)
        if success:
            print("✓ Deleted item successfully")
        else:
            print("✗ Failed to delete item")
            return False
        
        # Verify deletion
        deleted_item = db.get_item_by_id(item_id)
        if deleted_item is None:
            print("✓ Item deletion verified")
        else:
            print("✗ Item deletion verification failed")
            return False
        
        print("\n=== All Tests Passed! ===")
        return True
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        return False

def test_data_persistence():
    """Test that data persists between database connections"""
    print("\n=== Testing Data Persistence ===\n")
    
    try:
        # Create a new database instance
        db1 = Database(clear_on_startup=False)  # Don't clear for persistence test
        
        # Add an item
        item_id = db1.add_item("Persistence Test Item", 15.99, "Test")
        print(f"✓ Added item with ID: {item_id}")
        
        # Disconnect
        db1.disconnect()
        
        # Create another database instance
        db2 = Database(clear_on_startup=False)  # Don't clear for persistence test
        
        # Try to retrieve the item
        item = db2.get_item_by_id(item_id)
        if item and item['name'] == "Persistence Test Item":
            print("✓ Data persistence verified")
            
            # Clean up
            db2.delete_item(item_id)
            print("✓ Cleanup completed")
            return True
        else:
            print("✗ Data persistence failed")
            return False
            
    except Exception as e:
        print(f"✗ Persistence test failed: {e}")
        return False

if __name__ == "__main__":
    print("Starting database tests...\n")
    
    # Show initial stats
    print("Initial database statistics:")
    print_database_stats()
    
    # Run tests
    success1 = test_database_operations()
    success2 = test_data_persistence()
    
    # Show final stats
    print("\nFinal database statistics:")
    print_database_stats()
    
    if success1 and success2:
        print("\n🎉 All tests passed! Database is working correctly.")
        sys.exit(0)
    else:
        print("\n❌ Some tests failed. Please check the database configuration.")
        sys.exit(1) 