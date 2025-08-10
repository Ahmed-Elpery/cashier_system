#!/usr/bin/env python3
"""
Desktop Restaurant Cashier System
Main entry point for the application
"""

import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from db.database import Database
from ui.cashier_window import CashierWindow
import tkinter as tk
from tkinter import messagebox

def check_database_status(db):
    """Check and display database status"""
    try:
        db_info = db.get_database_info()
        if db_info['exists']:
            print(f"Database found at: {db_info['path']}")
            print(f"Database size: {db_info['size']} bytes")
            print(f"Last modified: {db_info['modified']}")
            return True
        else:
            print(f"Database not found at: {db_info['path']}")
            return False
    except Exception as e:
        print(f"Error checking database status: {e}")
        return False

def main():
    """Main application entry point"""
    try:
        print("Starting Restaurant Cashier System...")
        print("Initializing database...")
        
        # Initialize database (preserves all items between sessions)
        db = Database(clear_on_startup=False)
        
        # Check database status
        if check_database_status(db):
            print("Database initialized successfully!")
            print("Note: All previously added items are preserved.")
        else:
            print("Warning: Database may not be properly initialized")
        
        # Create main window
        root = tk.Tk()
        root.title("نظام نقاط البيع للمطعم")  # Arabic title
        root.geometry("1200x800")
        root.configure(bg='#f0f0f0')
        
        # Set window icon if available
        try:
            icon_path = os.path.join(project_root, "assets", "icon.ico")
            if os.path.exists(icon_path) and os.path.getsize(icon_path) > 1000:  # Check if file has content
                root.iconbitmap(icon_path)
            else:
                print("Icon file not found or too small, using default icon")
        except Exception as e:
            print(f"Warning: Could not load icon: {e}")
            # Continue without custom icon
        
        # Create and run the cashier window with Arabic language
        app = CashierWindow(root, db, language='ar')
        
        # Center the window
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
        y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
        root.geometry(f"+{x}+{y}")
        
        print("Application started successfully!")
        
        # Start the application
        root.mainloop()
        
    except Exception as e:
        error_msg = f"Failed to start application: {str(e)}"
        print(f"ERROR: {error_msg}")
        messagebox.showerror("Startup Error", error_msg)
        sys.exit(1)

if __name__ == "__main__":
    main() 