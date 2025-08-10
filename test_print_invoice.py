#!/usr/bin/env python3
"""
Test script to debug print_invoice functionality
"""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from db.database import Database
from utils.billing import print_invoice

def test_print_invoice():
    """Test the print_invoice function"""
    try:
        # Initialize database
        db = Database(clear_on_startup=False)
        
        # Get the first available order
        orders = db.get_all_orders()
        if not orders:
            print("No orders found in database. Please create an order first.")
            return
        
        order_id = orders[0]['order_id']
        print(f"Testing print_invoice with order ID: {order_id}")
        
        # Test print_invoice function
        result = print_invoice(db, order_id)
        print(f"Print invoice result: {result}")
        
    except Exception as e:
        print(f"Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_print_invoice()
