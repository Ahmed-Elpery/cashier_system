"""
Database operations for the Restaurant Cashier System
Handles SQLite database operations for items, orders, and order details
"""

import sqlite3
import os
import sys
from datetime import datetime
from pathlib import Path

class Database:
    def __init__(self, clear_on_startup=True):
        """Initialize database connection
        
        Args:
            clear_on_startup (bool): If True, clears all items on every startup.
                                   If False, preserves items between sessions.
        """
        # Handle both development and packaged environments
        if getattr(sys, 'frozen', False):
            # Running as compiled executable
            base_path = Path(sys.executable).parent
        else:
            # Running in development
            base_path = Path(__file__).parent.parent
        
        self.db_path = base_path / "data" / "cashier.db"
        self.db_path.parent.mkdir(exist_ok=True)
        self.conn = None
        self.cursor = None
        self.clear_on_startup = clear_on_startup
        
        # Ensure database exists and is initialized
        self.initialize_database()
    
    def connect(self):
        """Establish database connection"""
        try:
            self.conn = sqlite3.connect(str(self.db_path))
            self.conn.row_factory = sqlite3.Row
            self.cursor = self.conn.cursor()
            # Enable foreign key constraints
            self.cursor.execute("PRAGMA foreign_keys = ON")
        except Exception as e:
            raise Exception(f"Database connection failed: {str(e)}")
    
    def disconnect(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
    
    def initialize_database(self):
        """Create database tables if they don't exist"""
        try:
            self.connect()
            
            # Create items table
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS items (
                    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    price REAL NOT NULL CHECK (price > 0),
                    category TEXT DEFAULT 'General'
                )
            ''')
            
            # Create orders table
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS orders (
                    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    total_price REAL NOT NULL CHECK (total_price >= 0),
                    status TEXT DEFAULT 'completed'
                )
            ''')
            
            # Create order_details table
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS order_details (
                    detail_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    item_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL CHECK (quantity > 0),
                    price REAL NOT NULL CHECK (price >= 0),
                    FOREIGN KEY (order_id) REFERENCES orders (order_id) ON DELETE CASCADE,
                    FOREIGN KEY (item_id) REFERENCES items (item_id) ON DELETE RESTRICT
                )
            ''')
            
            # Check if we should clear items on startup
            if self.clear_on_startup:
                self.cursor.execute("SELECT COUNT(*) FROM items")
                items_count = self.cursor.fetchone()[0]
                
                if items_count > 0:
                    print(f"Clearing {items_count} items on startup (as configured)...")
                    self.clear_all_items()
                else:
                    print("No items to clear on startup.")
            else:
                print("Preserving existing items between sessions.")
            
            self.conn.commit()
        except Exception as e:
            raise Exception(f"Database initialization failed: {str(e)}")
        finally:
            self.disconnect()
    
    def clear_all_items(self):
        """Clear all items from the database on startup"""
        try:
            # Check if there are any orders that reference items
            self.cursor.execute("SELECT COUNT(*) FROM order_details")
            order_count = self.cursor.fetchone()[0]
            
            if order_count > 0:
                # If there are orders, we need to delete them first due to foreign key constraints
                print(f"Clearing {order_count} order details...")
                self.cursor.execute("DELETE FROM order_details")
                
                self.cursor.execute("SELECT COUNT(*) FROM orders")
                orders_count = self.cursor.fetchone()[0]
                print(f"Clearing {orders_count} orders...")
                self.cursor.execute("DELETE FROM orders")
            
            # Clear all items
            self.cursor.execute("SELECT COUNT(*) FROM items")
            items_count = self.cursor.fetchone()[0]
            if items_count > 0:
                print(f"Clearing {items_count} items from database...")
                self.cursor.execute("DELETE FROM items")
                print("All items cleared successfully.")
            else:
                print("No items to clear.")
                
        except Exception as e:
            print(f"Error clearing items: {e}")
            raise Exception(f"Failed to clear items: {str(e)}")
    
    # Item Management Methods
    def add_item(self, name, price, category="General"):
        """Add a new item to the menu"""
        self.connect()
        try:
            self.cursor.execute(
                "INSERT INTO items (name, price, category) VALUES (?, ?, ?)",
                (name, price, category)
            )
            self.conn.commit()
            return self.cursor.lastrowid
        except sqlite3.IntegrityError as e:
            if "UNIQUE constraint failed" in str(e):
                raise Exception(f"Item '{name}' already exists")
            else:
                raise Exception(f"Database constraint error: {str(e)}")
        except Exception as e:
            raise Exception(f"Failed to add item: {str(e)}")
        finally:
            self.disconnect()
    
    def get_all_items(self):
        """Get all items from the menu"""
        self.connect()
        try:
            self.cursor.execute("SELECT * FROM items ORDER BY category, name")
            return self.cursor.fetchall()
        except Exception as e:
            raise Exception(f"Failed to get items: {str(e)}")
        finally:
            self.disconnect()
    
    def get_item_by_id(self, item_id):
        """Get item by ID"""
        self.connect()
        try:
            self.cursor.execute("SELECT * FROM items WHERE item_id = ?", (item_id,))
            return self.cursor.fetchone()
        except Exception as e:
            raise Exception(f"Failed to get item: {str(e)}")
        finally:
            self.disconnect()
    
    def update_item(self, item_id, name, price, category):
        """Update an existing item"""
        self.connect()
        try:
            self.cursor.execute(
                "UPDATE items SET name = ?, price = ?, category = ? WHERE item_id = ?",
                (name, price, category, item_id)
            )
            self.conn.commit()
            if self.cursor.rowcount == 0:
                raise Exception("Item not found or no changes made")
            return True
        except sqlite3.IntegrityError as e:
            if "UNIQUE constraint failed" in str(e):
                raise Exception(f"Item '{name}' already exists")
            else:
                raise Exception(f"Database constraint error: {str(e)}")
        except Exception as e:
            raise Exception(f"Failed to update item: {str(e)}")
        finally:
            self.disconnect()
    
    def delete_item(self, item_id):
        """Delete an item from the menu"""
        self.connect()
        try:
            # Check if item is used in any orders
            self.cursor.execute(
                "SELECT COUNT(*) FROM order_details WHERE item_id = ?", 
                (item_id,)
            )
            if self.cursor.fetchone()[0] > 0:
                raise Exception("Cannot delete item: it is used in existing orders")
            
            self.cursor.execute("DELETE FROM items WHERE item_id = ?", (item_id,))
            self.conn.commit()
            if self.cursor.rowcount == 0:
                raise Exception("Item not found")
            return True
        except Exception as e:
            raise Exception(f"Failed to delete item: {str(e)}")
        finally:
            self.disconnect()
    
    # Order Management Methods
    def create_order(self, items_list):
        """Create a new order with items"""
        if not items_list:
            raise Exception("Cannot create empty order")
        
        self.connect()
        try:
            # Calculate total
            total_price = sum(item['price'] * item['quantity'] for item in items_list)
            
            # Insert order
            self.cursor.execute(
                "INSERT INTO orders (date, total_price) VALUES (?, ?)",
                (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), total_price)
            )
            order_id = self.cursor.lastrowid
            
            # Insert order details
            for item in items_list:
                self.cursor.execute(
                    "INSERT INTO order_details (order_id, item_id, quantity, price) VALUES (?, ?, ?, ?)",
                    (order_id, item['item_id'], item['quantity'], item['price'])
                )
            
            self.conn.commit()
            return order_id
        except Exception as e:
            self.conn.rollback()
            raise Exception(f"Failed to create order: {str(e)}")
        finally:
            self.disconnect()
    
    def get_order_by_id(self, order_id):
        """Get order details by order ID"""
        self.connect()
        try:
            # Get order info
            self.cursor.execute("SELECT * FROM orders WHERE order_id = ?", (order_id,))
            order = self.cursor.fetchone()
            
            if not order:
                return None
            
            # Get order items
            self.cursor.execute('''
                SELECT od.*, i.name, i.category 
                FROM order_details od 
                JOIN items i ON od.item_id = i.item_id 
                WHERE od.order_id = ?
            ''', (order_id,))
            items = self.cursor.fetchall()
            
            return {
                'order': order,
                'items': items
            }
        except Exception as e:
            raise Exception(f"Failed to get order: {str(e)}")
        finally:
            self.disconnect()
    
    def get_orders_by_date(self, date):
        """Get all orders for a specific date"""
        self.connect()
        try:
            self.cursor.execute(
                "SELECT * FROM orders WHERE date LIKE ? ORDER BY date DESC",
                (f"{date}%",)
            )
            return self.cursor.fetchall()
        except Exception as e:
            raise Exception(f"Failed to get orders by date: {str(e)}")
        finally:
            self.disconnect()
    
    def get_all_orders(self):
        """Get all orders"""
        self.connect()
        try:
            self.cursor.execute("SELECT * FROM orders ORDER BY date DESC")
            return self.cursor.fetchall()
        except Exception as e:
            raise Exception(f"Failed to get orders: {str(e)}")
        finally:
            self.disconnect()
    
    def delete_order(self, order_id):
        """Delete an order and its details"""
        self.connect()
        try:
            # Delete order details first (cascade will handle this, but explicit for clarity)
            self.cursor.execute("DELETE FROM order_details WHERE order_id = ?", (order_id,))
            # Delete order
            self.cursor.execute("DELETE FROM orders WHERE order_id = ?", (order_id,))
            self.conn.commit()
            if self.cursor.rowcount == 0:
                raise Exception("Order not found")
            return True
        except Exception as e:
            raise Exception(f"Failed to delete order: {str(e)}")
        finally:
            self.disconnect()
    
    # Search and Report Methods
    def search_items(self, search_term):
        """Search items by name or category"""
        self.connect()
        try:
            self.cursor.execute(
                "SELECT * FROM items WHERE name LIKE ? OR category LIKE ? ORDER BY name",
                (f"%{search_term}%", f"%{search_term}%")
            )
            return self.cursor.fetchall()
        except Exception as e:
            raise Exception(f"Failed to search items: {str(e)}")
        finally:
            self.disconnect()
    
    def get_daily_sales(self, date):
        """Get daily sales report"""
        self.connect()
        try:
            self.cursor.execute('''
                SELECT 
                    COUNT(*) as total_orders,
                    SUM(total_price) as total_sales
                FROM orders 
                WHERE date LIKE ?
            ''', (f"{date}%",))
            return self.cursor.fetchone()
        except Exception as e:
            raise Exception(f"Failed to get daily sales: {str(e)}")
        finally:
            self.disconnect()
    
    def backup_database(self, backup_path):
        """Create a backup of the database"""
        try:
            import shutil
            shutil.copy2(str(self.db_path), backup_path)
            return True
        except Exception as e:
            raise Exception(f"Failed to backup database: {str(e)}")
    
    def get_database_info(self):
        """Get database file information"""
        try:
            stat = self.db_path.stat()
            return {
                'path': str(self.db_path),
                'size': stat.st_size,
                'modified': datetime.fromtimestamp(stat.st_mtime),
                'exists': self.db_path.exists()
            }
        except Exception as e:
            return {
                'path': str(self.db_path),
                'error': str(e),
                'exists': False
            } 