#!/usr/bin/env python3
"""
Test script for invoice generation functionality
Verifies that professional invoices can be generated and saved
"""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from db.database import Database
from utils.billing import generate_invoice, generate_invoice_preview

def test_invoice_generation():
    """Test invoice generation functionality"""
    print("=== Testing Invoice Generation ===\n")
    
    try:
        # Initialize database
        print("1. Initializing database...")
        db = Database(clear_on_startup=False)
        print("✓ Database initialized successfully")
        
        # Check if we have items and orders
        items = db.get_all_items()
        orders = db.get_all_orders()
        
        print(f"✓ Found {len(items)} items and {len(orders)} orders in database")
        
        # If no items exist, create some test items first
        if not items:
            print("\n2. Creating test items...")
            test_items_data = [
                ('Test Burger', 12.99, 'Main Dish'),
                ('French Fries', 4.99, 'Side Dish'),
                ('Soft Drink', 2.99, 'Beverage')
            ]
            
            for name, price, category in test_items_data:
                db.add_item(name, price, category)
                print(f"✓ Created item: {name} - ${price}")
            
            # Refresh items list
            items = db.get_all_items()
        
        # If no orders exist, create a test order
        if not orders:
            print("\n3. Creating test order...")
            
            # Create order with existing items
            order_items = []
            for item in items[:2]:  # Use first 2 items
                order_items.append({
                    'item_id': item['item_id'],  # Fixed: use 'item_id' not 'id'
                    'name': item['name'],
                    'price': item['price'],
                    'quantity': 2,
                    'category': item['category']
                })
            
            order_id = db.create_order(order_items)
            print(f"✓ Created test order with ID: {order_id}")
        else:
            order_id = orders[0]['order_id']
            print(f"✓ Using existing order with ID: {order_id}")
        
        # Generate invoice
        print("\n4. Generating invoice...")
        invoice_path = generate_invoice(db, order_id)
        print(f"✓ Invoice generated successfully: {invoice_path}")
        
        # Check if file exists
        if Path(invoice_path).exists():
            print(f"✓ Invoice file exists: {Path(invoice_path).stat().st_size} bytes")
        else:
            print("✗ Invoice file not found")
            return False
        
        # Test preview generation
        print("\n5. Testing preview generation...")
        
        # Create test order data for preview
        preview_order = {
            'order_id': 'PREVIEW_TEST',
            'date': '2024-01-01 12:00:00',
            'total_price': 25.97
        }
        
        preview_items = [
            {
                'name': 'Preview Burger',
                'price': 15.99,
                'quantity': 1,
                'category': 'Main Dish'
            },
            {
                'name': 'Preview Drink',
                'price': 3.99,
                'quantity': 2,
                'category': 'Beverage'
            }
        ]
        
        preview_path = generate_invoice_preview(preview_order, preview_items)
        print(f"✓ Preview generated successfully: {preview_path}")
        
        # Check if preview file exists
        if Path(preview_path).exists():
            print(f"✓ Preview file exists: {Path(preview_path).stat().st_size} bytes")
        else:
            print("✗ Preview file not found")
            return False
        
        print("\n=== All Invoice Tests Passed! ===")
        print(f"Generated invoice: {invoice_path}")
        print(f"Generated preview: {preview_path}")
        return True
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Starting invoice generation tests...\n")
    
    success = test_invoice_generation()
    
    if success:
        print("\n🎉 Invoice generation is working correctly!")
        sys.exit(0)
    else:
        print("\n❌ Invoice generation tests failed. Please check the configuration.")
        sys.exit(1)
