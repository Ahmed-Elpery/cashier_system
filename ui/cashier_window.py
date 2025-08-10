"""
Main GUI interface for the Restaurant Cashier System
Provides order entry, item management, and search functionality
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
import os
from pathlib import Path
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("Warning: PIL/Pillow not available. Images will not be displayed.")

from .languages import get_text, get_language_config, is_rtl, get_font, DEFAULT_LANGUAGE

class CashierWindow:
    def __init__(self, root, database, language=DEFAULT_LANGUAGE):
        self.root = root
        self.db = database
        self.language = language
        self.current_order = []
        self.current_total = 0.0
        
        # Get language configuration
        self.lang_config = get_language_config(language)
        self.is_rtl = is_rtl(language)
        
        # Configure styles
        self.setup_styles()
        
        # Create main interface
        self.create_widgets()
        
        # Load initial data
        self.load_items()
        self.load_orders()
    
    def setup_styles(self):
        """Configure ttk styles for better appearance"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors with language-specific fonts
        title_font = get_font(self.language, 'title_font')
        header_font = get_font(self.language, 'header_font')
        button_font = get_font(self.language, 'button_font')
        
        style.configure('Title.TLabel', font=title_font)
        style.configure('Header.TLabel', font=header_font)
        style.configure('Total.TLabel', font=header_font, foreground='green')
        style.configure('TButton', font=button_font)
    
    def change_language(self, new_language):
        """Change the application language and refresh the interface"""
        if new_language != self.language:
            self.language = new_language
            self.lang_config = get_language_config(new_language)
            self.is_rtl = is_rtl(new_language)
            
            # Update styles
            self.setup_styles()
            
            # Refresh the interface
            self.refresh_interface()
            
            # Update language switcher
            if hasattr(self, 'language_switcher'):
                self.language_switcher.update_language(new_language)
    
    def refresh_interface(self):
        """Refresh the interface with new language"""
        # Update title
        if hasattr(self, 'title_label'):
            self.title_label.config(
                text=get_text('app_title', self.language),
                font=get_font(self.language, 'title_font')
            )
        
        # Update menu section
        if hasattr(self, 'menu_title'):
            self.menu_title.config(
                text=get_text('menu_title', self.language),
                font=get_font(self.language, 'header_font')
            )
        
        # Update order section
        if hasattr(self, 'order_title'):
            self.order_title.config(
                text=get_text('current_order_title', self.language),
                font=get_font(self.language, 'header_font')
            )
        
        # Update table headers
        if hasattr(self, 'menu_tree'):
            self.menu_tree.heading('ID', text=get_text('id_header', self.language))
            self.menu_tree.heading('Name', text=get_text('name_header', self.language))
            self.menu_tree.heading('Price', text=get_text('price_header', self.language))
            self.menu_tree.heading('Category', text=get_text('category_header', self.language))
        
        if hasattr(self, 'order_tree'):
            self.order_tree.heading('Name', text=get_text('name_header', self.language))
            self.order_tree.heading('Qty', text=get_text('quantity_header', self.language))
            self.order_tree.heading('Price', text=get_text('price_header', self.language))
            self.order_tree.heading('Total', text=get_text('total_header', self.language))
        
        if hasattr(self, 'orders_tree'):
            self.orders_tree.heading('ID', text=get_text('order_id_header', self.language))
            self.orders_tree.heading('Date', text=get_text('date_header', self.language))
            self.orders_tree.heading('Total', text=get_text('total_header', self.language))
            self.orders_tree.heading('Status', text=get_text('status_header', self.language))
        
        # Reload items to update placeholder text
        self.load_items()
    
    def create_widgets(self):
        """Create the main interface widgets"""
        # Main title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        title_frame.pack(fill='x', padx=5, pady=5)
        title_frame.pack_propagate(False)
        
        # Add logo above the title (if available)
        if PIL_AVAILABLE:
            logo_path = Path(__file__).parent.parent / 'assets' / 'logo.png'
            if logo_path.exists() and logo_path.stat().st_size > 100:  # Check if file exists and has content
                try:
                    logo_img = Image.open(logo_path)
                    logo_img = logo_img.resize((80, 40), Image.ANTIALIAS)
                    self.logo_photo = ImageTk.PhotoImage(logo_img)
                    logo_label = tk.Label(title_frame, image=self.logo_photo, bg='#2c3e50')
                    logo_label.pack(side='top', pady=(5, 0))
                except Exception as e:
                    print(f"Warning: Could not load logo image: {e}")
                    # Continue without logo
            else:
                print("Logo file not found or too small, continuing without logo")
        else:
            print("PIL not available, skipping logo display")

        self.title_label = tk.Label(
            title_frame, 
            text=get_text('app_title', self.language), 
            font=get_font(self.language, 'title_font'),
            fg='white',
            bg='#2c3e50'
        )
        self.title_label.pack(expand=True)
        
        # Main content area
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Create panels with RTL support
        left_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        right_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        
        if self.is_rtl:
            # Arabic RTL layout: Order panel on left, Menu on right
            right_frame.pack(side='left', fill='y', padx=(0, 5))
            left_frame.pack(side='right', fill='both', expand=True, padx=(5, 0))
        else:
            # English LTR layout: Menu on left, Order panel on right
            left_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))
            right_frame.pack(side='right', fill='y', padx=(5, 0))
        
        # Add language switcher
        from .language_switcher import LanguageSwitcher
        self.language_switcher = LanguageSwitcher(
            main_frame, 
            self.language, 
            self.change_language
        )
        self.language_switcher.pack(fill='x', pady=2)
        
        self.create_menu_section(left_frame)
        self.create_order_section(right_frame)
        self.create_tabs_section(main_frame)
    
    def create_menu_section(self, parent):
        """Create the menu items section"""
        # Menu title
        self.menu_title = tk.Label(
            parent, 
            text=get_text('menu_title', self.language), 
            font=get_font(self.language, 'header_font'),
            bg='white'
        )
        self.menu_title.pack(pady=10)
        
        # Search frame
        search_frame = tk.Frame(parent, bg='white')
        search_frame.pack(fill='x', padx=10, pady=5)
        
        # Search label and entry with RTL support
        search_label = tk.Label(search_frame, text=get_text('search_label', self.language), bg='white')
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.on_search)
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=20)
        
        if self.is_rtl:
            search_label.pack(side='right')
            search_entry.pack(side='right', padx=(0, 5))
        else:
            search_label.pack(side='left')
            search_entry.pack(side='left', padx=5)
        
        # Menu items treeview
        menu_frame = tk.Frame(parent, bg='white')
        menu_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Create treeview for menu items
        columns = ('ID', 'Name', 'Price', 'Category')
        self.menu_tree = ttk.Treeview(menu_frame, columns=columns, show='headings', height=15)
        
        # Configure columns with Arabic text
        self.menu_tree.heading('ID', text=get_text('id_header', self.language))
        self.menu_tree.heading('Name', text=get_text('name_header', self.language))
        self.menu_tree.heading('Price', text=get_text('price_header', self.language))
        self.menu_tree.heading('Category', text=get_text('category_header', self.language))
        
        # Adjust column widths for Arabic text
        if self.is_rtl:
            self.menu_tree.column('ID', width=60)
            self.menu_tree.column('Name', width=250)
            self.menu_tree.column('Price', width=120)
            self.menu_tree.column('Category', width=120)
        else:
            self.menu_tree.column('ID', width=50)
            self.menu_tree.column('Name', width=200)
            self.menu_tree.column('Price', width=100)
            self.menu_tree.column('Category', width=100)
        
        # Scrollbar with RTL support
        menu_scrollbar = ttk.Scrollbar(menu_frame, orient='vertical', command=self.menu_tree.yview)
        self.menu_tree.configure(yscrollcommand=menu_scrollbar.set)
        
        if self.is_rtl:
            self.menu_tree.pack(side='right', fill='both', expand=True)
            menu_scrollbar.pack(side='left', fill='y')
        else:
            self.menu_tree.pack(side='left', fill='both', expand=True)
            menu_scrollbar.pack(side='right', fill='y')
        
        # Bind double-click to add item to order
        self.menu_tree.bind('<Double-1>', self.add_item_to_order)
        
        # Menu buttons frame
        menu_buttons_frame = tk.Frame(parent, bg='white')
        menu_buttons_frame.pack(fill='x', padx=10, pady=10)
        
        # Create buttons with Arabic text and RTL support
        add_btn = tk.Button(
            menu_buttons_frame, 
            text=get_text('add_item_btn', self.language), 
            command=self.add_item_dialog,
            bg='#27ae60',
            fg='white',
            font=get_font(self.language, 'button_font')
        )
        
        edit_btn = tk.Button(
            menu_buttons_frame, 
            text=get_text('edit_item_btn', self.language), 
            command=self.edit_item_dialog,
            bg='#f39c12',
            fg='white',
            font=get_font(self.language, 'button_font')
        )
        
        delete_btn = tk.Button(
            menu_buttons_frame, 
            text=get_text('delete_item_btn', self.language), 
            command=self.delete_item_dialog,
            bg='#e74c3c',
            fg='white',
            font=get_font(self.language, 'button_font')
        )
        
        # Pack buttons with RTL support
        if self.is_rtl:
            add_btn.pack(side='right', padx=5)
            edit_btn.pack(side='right', padx=5)
            delete_btn.pack(side='right', padx=5)
        else:
            add_btn.pack(side='left', padx=5)
            edit_btn.pack(side='left', padx=5)
            delete_btn.pack(side='left', padx=5)
    
    def create_order_section(self, parent):
        """Create the current order section"""
        # Order title
        self.order_title = tk.Label(
            parent, 
            text=get_text('current_order_title', self.language), 
            font=get_font(self.language, 'header_font'),
            bg='white'
        )
        self.order_title.pack(pady=10)
        
        # Order items treeview
        order_frame = tk.Frame(parent, bg='white')
        order_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Create treeview for order items
        columns = ('Name', 'Qty', 'Price', 'Total')
        self.order_tree = ttk.Treeview(order_frame, columns=columns, show='headings', height=12)
        
        # Configure columns with Arabic text
        self.order_tree.heading('Name', text=get_text('name_header', self.language))
        self.order_tree.heading('Qty', text=get_text('quantity_header', self.language))
        self.order_tree.heading('Price', text=get_text('price_header', self.language))
        self.order_tree.heading('Total', text=get_text('total_header', self.language))
        
        self.order_tree.column('Name', width=150)
        self.order_tree.column('Qty', width=50)
        self.order_tree.column('Price', width=80)
        self.order_tree.column('Total', width=80)
        
        # Scrollbar
        order_scrollbar = ttk.Scrollbar(order_frame, orient='vertical', command=self.order_tree.yview)
        self.order_tree.configure(yscrollcommand=order_scrollbar.set)
        
        self.order_tree.pack(side='left', fill='both', expand=True)
        order_scrollbar.pack(side='right', fill='y')
        
        # Bind double-click to remove item from order
        self.order_tree.bind('<Double-1>', self.remove_item_from_order)
        
        # Total display
        total_frame = tk.Frame(parent, bg='white')
        total_frame.pack(fill='x', padx=10, pady=10)
        
        total_label = tk.Label(
            total_frame, 
            text=get_text('total_label', self.language), 
            font=get_font(self.language, 'header_font'),
            bg='white'
        )
        
        # Pack total label with RTL support
        if self.is_rtl:
            total_label.pack(side='right')
        else:
            total_label.pack(side='left')
        
        self.total_label = tk.Label(
            total_frame, 
            text="$0.00", 
            font=get_font(self.language, 'title_font'),
            fg='green',
            bg='white'
        )
        
        # Pack total value with RTL support
        if self.is_rtl:
            self.total_label.pack(side='left')
        else:
            self.total_label.pack(side='right')
        
        # Action buttons
        buttons_frame = tk.Frame(parent, bg='white')
        buttons_frame.pack(fill='x', padx=10, pady=10)
        
        complete_btn = tk.Button(
            buttons_frame, 
            text=get_text('complete_order_btn', self.language), 
            command=self.complete_order,
            bg='#3498db',
            fg='white',
            font=get_font(self.language, 'button_font'),
            height=2
        )
        complete_btn.pack(fill='x', pady=5)
        
        clear_btn = tk.Button(
            buttons_frame, 
            text=get_text('clear_order_btn', self.language), 
            command=self.clear_order,
            bg='#95a5a6',
            fg='white',
            font=get_font(self.language, 'button_font'),
            height=2
        )
        clear_btn.pack(fill='x', pady=5)
        
        # Print preview button (for current order)
        print_preview_btn = tk.Button(
            buttons_frame, 
            text=get_text('print_preview_btn', self.language), 
            command=self.print_current_order_preview,
            bg='#34495e', 
            fg='white',
            font=get_font(self.language, 'button_font'),
            height=2
        )
        print_preview_btn.pack(fill='x', pady=5)
    
    def create_tabs_section(self, parent):
        """Create tabs for orders history and reports"""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill='both', expand=True, pady=10)
        
        # Orders tab
        orders_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(orders_frame, text=get_text('orders_history_tab', self.language))
        
        # Orders treeview
        orders_tree_frame = tk.Frame(orders_frame, bg='white')
        orders_tree_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ('ID', 'Date', 'Total', 'Status')
        self.orders_tree = ttk.Treeview(orders_tree_frame, columns=columns, show='headings', height=10)
        
        self.orders_tree.heading('ID', text=get_text('order_id_header', self.language))
        self.orders_tree.heading('Date', text=get_text('date_header', self.language))
        self.orders_tree.heading('Total', text=get_text('total_header', self.language))
        self.orders_tree.heading('Status', text=get_text('status_header', self.language))
        
        self.orders_tree.column('ID', width=100)
        self.orders_tree.column('Date', width=200)
        self.orders_tree.column('Total', width=100)
        self.orders_tree.column('Status', width=100)
        
        orders_scrollbar = ttk.Scrollbar(orders_tree_frame, orient='vertical', command=self.orders_tree.yview)
        self.orders_tree.configure(yscrollcommand=orders_scrollbar.set)
        
        self.orders_tree.pack(side='left', fill='both', expand=True)
        orders_scrollbar.pack(side='right', fill='y')
        
        # Bind double-click to view order details
        self.orders_tree.bind('<Double-1>', self.view_order_details)
        
        # Orders buttons
        orders_buttons_frame = tk.Frame(orders_frame, bg='white')
        orders_buttons_frame.pack(fill='x', padx=10, pady=10)
        
        view_btn = tk.Button(
            orders_buttons_frame, 
            text=get_text('view_details_btn', self.language), 
            command=self.view_order_details,
            bg='#9b59b6',
            fg='white',
            font=get_font(self.language, 'button_font')
        )
        
        delete_order_btn = tk.Button(
            orders_buttons_frame, 
            text=get_text('delete_order_btn', self.language), 
            command=self.delete_order_dialog,
            bg='#e74c3c',
            fg='white',
            font=get_font(self.language, 'button_font')
        )
        
        print_btn = tk.Button(
            orders_buttons_frame, 
            text=get_text('print_invoice_btn', self.language), 
            command=self.print_invoice,
            bg='#34495e',
            fg='white',
            font=get_font(self.language, 'button_font')
        )
        
        # Pack buttons with RTL support
        if self.is_rtl:
            view_btn.pack(side='right', padx=5)
            delete_order_btn.pack(side='right', padx=5)
            print_btn.pack(side='right', padx=5)
        else:
            view_btn.pack(side='left', padx=5)
            delete_order_btn.pack(side='left', padx=5)
            print_btn.pack(side='left', padx=5)
    
    def load_items(self):
        """Load menu items into the treeview"""
        # Clear existing items
        for item in self.menu_tree.get_children():
            self.menu_tree.delete(item)
        
        # Load items from database
        items = self.db.get_all_items()
        
        if not items:
            # Show a helpful message when no items exist
            placeholder_id = self.menu_tree.insert('', 'end', values=(
                get_text('no_items_message', self.language),
                get_text('no_items_hint', self.language),
                '',
                ''
            ))
            # Disable the item (make it non-selectable)
            self.menu_tree.item(placeholder_id, tags=('disabled',))
        else:
            for item in items:
                self.menu_tree.insert('', 'end', values=(
                    item['item_id'],
                    item['name'],
                    f"${item['price']:.2f}",
                    item['category']
                ))
    
    def load_orders(self):
        """Load orders into the treeview"""
        # Clear existing items
        for item in self.orders_tree.get_children():
            self.orders_tree.delete(item)
        
        # Load orders from database
        orders = self.db.get_all_orders()
        for order in orders:
            self.orders_tree.insert('', 'end', values=(
                order['order_id'],
                order['date'],
                f"${order['total_price']:.2f}",
                order['status']
            ))
    
    def on_search(self, *args):
        """Handle search functionality"""
        search_term = self.search_var.get().strip()
        
        # Clear existing items
        for item in self.menu_tree.get_children():
            self.menu_tree.delete(item)
        
        if search_term:
            # Search items
            items = self.db.search_items(search_term)
        else:
            # Load all items
            items = self.db.get_all_items()
        
        if not items:
            # Show a helpful message when no items exist
            placeholder_id = self.menu_tree.insert('', 'end', values=(
                get_text('no_items_message', self.language),
                get_text('no_items_hint', self.language),
                '',
                ''
            ))
            # Disable the item (make it non-selectable)
            self.menu_tree.item(placeholder_id, tags=('disabled',))
        else:
            for item in items:
                self.menu_tree.insert('', 'end', values=(
                    item['item_id'],
                    item['name'],
                    f"${item['price']:.2f}",
                    item['category']
                ))
    
    def add_item_to_order(self, event):
        """Add selected item to current order"""
        selection = self.menu_tree.selection()
        if not selection:
            return
        
        item_values = self.menu_tree.item(selection[0])['values']
        item_id = item_values[0]
        item_name = item_values[1]
        
        # Check if this is the "No Items" placeholder
        if item_id == 'No Items' or item_name == 'Click "Add Item" to add your first menu item':
            messagebox.showinfo("No Items", "Please add items to the menu first using the 'Add Item' button.")
            return
        
        # Additional safety check for empty or invalid values
        if not item_id or not item_name:
            messagebox.showinfo("Invalid Item", "Please select a valid menu item.")
            return
        
        try:
            item_price = float(item_values[2].replace('$', ''))
        except (ValueError, IndexError):
            messagebox.showerror("Error", "Invalid item price format.")
            return
        
        # Ask for quantity
        quantity = simpledialog.askinteger("Quantity", f"Enter quantity for {item_name}:", minvalue=1, maxvalue=99)
        if quantity is None:
            return
        
        # Check if item already in order
        for order_item in self.current_order:
            if order_item['item_id'] == item_id:
                order_item['quantity'] += quantity
                self.update_order_display()
                return
        
        # Add new item to order
        self.current_order.append({
            'item_id': item_id,
            'name': item_name,
            'price': item_price,
            'quantity': quantity
        })
        
        self.update_order_display()
    
    def remove_item_from_order(self, event):
        """Remove selected item from current order"""
        selection = self.order_tree.selection()
        if not selection:
            return
        
        index = int(selection[0])
        if 0 <= index < len(self.current_order):
            del self.current_order[index]
            self.update_order_display()
    
    def update_order_display(self):
        """Update the order display and total"""
        # Clear current display
        for item in self.order_tree.get_children():
            self.order_tree.delete(item)
        
        # Add items to display
        self.current_total = 0.0
        for i, item in enumerate(self.current_order):
            total = item['price'] * item['quantity']
            self.current_total += total
            
            self.order_tree.insert('', 'end', iid=str(i), values=(
                item['name'],
                item['quantity'],
                f"${item['price']:.2f}",
                f"${total:.2f}"
            ))
        
        # Update total label
        self.total_label.config(text=f"${self.current_total:.2f}")
    
    def clear_order(self):
        """Clear the current order"""
        self.current_order = []
        self.update_order_display()
        messagebox.showinfo("Order Cleared", "Current order has been cleared.")
    
    def complete_order(self):
        """Complete the current order"""
        if not self.current_order:
            messagebox.showwarning("Empty Order", "Please add items to the order first.")
            return
        
        try:
            # Save order to database
            order_id = self.db.create_order(self.current_order)
            
            # Ask if user wants to print invoice
            print_choice = messagebox.askyesno(
                get_text('print_invoice_dialog_title', self.language), 
                f"Order #{order_id} has been completed successfully!\nTotal: ${self.current_total:.2f}\n\nWould you like to print the invoice now?"
            )
            
            if print_choice:
                try:
                    from utils.billing import print_invoice
                    invoice_path = print_invoice(self.db, order_id)
                    messagebox.showinfo(
                        "Invoice Printed", 
                        f"{get_text('invoice_printed_success', self.language)}\nSaved to: {invoice_path}"
                    )
                except Exception as e:
                    messagebox.showerror("Print Error", f"Failed to print invoice: {str(e)}")
            
            # Clear order and reload orders list
            self.clear_order()
            self.load_orders()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to complete order: {str(e)}")
    
    def add_item_dialog(self):
        """Dialog to add a new menu item"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Item")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Form fields
        tk.Label(dialog, text="Item Name:").pack(pady=5)
        name_entry = tk.Entry(dialog, width=40)
        name_entry.pack(pady=5)
        
        tk.Label(dialog, text="Price:").pack(pady=5)
        price_entry = tk.Entry(dialog, width=40)
        price_entry.pack(pady=5)
        
        tk.Label(dialog, text="Category:").pack(pady=5)
        category_entry = tk.Entry(dialog, width=40)
        category_entry.pack(pady=5)
        
        def save_item():
            name = name_entry.get().strip()
            price = price_entry.get().strip()
            category = category_entry.get().strip()
            
            if not name or not price:
                messagebox.showwarning("Validation Error", "Name and price are required.")
                return
            
            try:
                price = float(price)
                if price <= 0:
                    raise ValueError("Price must be positive")
            except ValueError:
                messagebox.showerror("Invalid Price", "Please enter a valid price.")
                return
            
            try:
                self.db.add_item(name, price, category or "General")
                self.load_items()
                dialog.destroy()
                messagebox.showinfo("Success", "Item added successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to add item: {str(e)}")
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Save", command=save_item, bg='#27ae60', fg='white').pack(side='left', padx=5)
        tk.Button(button_frame, text="Cancel", command=dialog.destroy, bg='#95a5a6', fg='white').pack(side='left', padx=5)
    
    def edit_item_dialog(self):
        """Dialog to edit a menu item"""
        selection = self.menu_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an item to edit.")
            return
        
        item_values = self.menu_tree.item(selection[0])['values']
        item_id = item_values[0]
        
        # Get item details from database
        item = self.db.get_item_by_id(item_id)
        if not item:
            messagebox.showerror("Error", "Item not found.")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Item")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Form fields
        tk.Label(dialog, text="Item Name:").pack(pady=5)
        name_entry = tk.Entry(dialog, width=40)
        name_entry.insert(0, item['name'])
        name_entry.pack(pady=5)
        
        tk.Label(dialog, text="Price:").pack(pady=5)
        price_entry = tk.Entry(dialog, width=40)
        price_entry.insert(0, str(item['price']))
        price_entry.pack(pady=5)
        
        tk.Label(dialog, text="Category:").pack(pady=5)
        category_entry = tk.Entry(dialog, width=40)
        category_entry.insert(0, item['category'])
        category_entry.pack(pady=5)
        
        def save_changes():
            name = name_entry.get().strip()
            price = price_entry.get().strip()
            category = category_entry.get().strip()
            
            if not name or not price:
                messagebox.showwarning("Validation Error", "Name and price are required.")
                return
            
            try:
                price = float(price)
                if price <= 0:
                    raise ValueError("Price must be positive")
            except ValueError:
                messagebox.showerror("Invalid Price", "Please enter a valid price.")
                return
            
            try:
                self.db.update_item(item_id, name, price, category or "General")
                self.load_items()
                dialog.destroy()
                messagebox.showinfo("Success", "Item updated successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update item: {str(e)}")
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Save", command=save_changes, bg='#27ae60', fg='white').pack(side='left', padx=5)
        tk.Button(button_frame, text="Cancel", command=dialog.destroy, bg='#95a5a6', fg='white').pack(side='left', padx=5)
    
    def delete_item_dialog(self):
        """Dialog to delete a menu item"""
        selection = self.menu_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an item to delete.")
            return
        
        item_values = self.menu_tree.item(selection[0])['values']
        item_name = item_values[1]
        
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete '{item_name}'?"):
            try:
                item_id = item_values[0]
                self.db.delete_item(item_id)
                self.load_items()
                messagebox.showinfo("Success", "Item deleted successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete item: {str(e)}")
    
    def view_order_details(self, event=None):
        """View details of selected order"""
        selection = self.orders_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an order to view.")
            return
        
        order_id = self.orders_tree.item(selection[0])['values'][0]
        
        # Get order details from database
        order_data = self.db.get_order_by_id(order_id)
        if not order_data:
            messagebox.showerror("Error", "Order not found.")
            return
        
        # Create details window
        details_window = tk.Toplevel(self.root)
        details_window.title(f"Order #{order_id} Details")
        details_window.geometry("600x400")
        details_window.transient(self.root)
        
        # Order info
        order = order_data['order']
        info_frame = tk.Frame(details_window)
        info_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(info_frame, text=f"Order ID: {order['order_id']}", font=('Arial', 12, 'bold')).pack(anchor='w')
        tk.Label(info_frame, text=f"Date: {order['date']}", font=('Arial', 10)).pack(anchor='w')
        tk.Label(info_frame, text=f"Total: ${order['total_price']:.2f}", font=('Arial', 12, 'bold')).pack(anchor='w')
        
        # Items list
        items_frame = tk.Frame(details_window)
        items_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ('Name', 'Qty', 'Price', 'Total')
        items_tree = ttk.Treeview(items_frame, columns=columns, show='headings', height=10)
        
        items_tree.heading('Name', text='Item Name')
        items_tree.heading('Qty', text='Quantity')
        items_tree.heading('Price', text='Price')
        items_tree.heading('Total', text='Total')
        
        items_tree.column('Name', width=200)
        items_tree.column('Qty', width=100)
        items_tree.column('Price', width=100)
        items_tree.column('Total', width=100)
        
        items_scrollbar = ttk.Scrollbar(items_frame, orient='vertical', command=items_tree.yview)
        items_tree.configure(yscrollcommand=items_scrollbar.set)
        
        items_tree.pack(side='left', fill='both', expand=True)
        items_scrollbar.pack(side='right', fill='y')
        
        # Add items to treeview
        for item in order_data['items']:
            total = item['price'] * item['quantity']
            items_tree.insert('', 'end', values=(
                item['name'],
                item['quantity'],
                f"${item['price']:.2f}",
                f"${total:.2f}"
            ))
    
    def delete_order_dialog(self):
        """Dialog to delete an order"""
        selection = self.orders_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an order to delete.")
            return
        
        order_id = self.orders_tree.item(selection[0])['values'][0]
        
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete Order #{order_id}?"):
            try:
                self.db.delete_order(order_id)
                self.load_orders()
                messagebox.showinfo("Success", "Order deleted successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete order: {str(e)}")
    
    def print_invoice(self):
        """Print invoice for selected order"""
        selection = self.orders_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an order to print.")
            return
        
        order_id = self.orders_tree.item(selection[0])['values'][0]
        
        try:
            from utils.billing import print_invoice
            print(f"Attempting to print invoice for order {order_id}...")
            invoice_path = print_invoice(self.db, order_id)
            print(f"Invoice generated successfully: {invoice_path}")
            messagebox.showinfo("Success", f"{get_text('invoice_printed_success', self.language)}\nSaved to: {invoice_path}")
        except Exception as e:
            print(f"Error in print_invoice: {str(e)}")
            import traceback
            traceback.print_exc()
            messagebox.showerror("Error", f"Failed to print invoice: {str(e)}")
    
    def print_current_order_preview(self):
        """Print preview for current order (before completion)"""
        if not self.current_order:
            messagebox.showwarning("Empty Order", "Please add items to the order first.")
            return
        
        try:
            # Create a temporary order structure for preview
            temp_order = {
                'order_id': 'PREVIEW',
                'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'total_price': self.current_total
            }
            
            temp_items = []
            for item in self.current_order:
                temp_items.append({
                    'name': item['name'],
                    'price': item['price'],
                    'quantity': item['quantity'],
                    'category': item.get('category', 'General')
                })
            
            # Generate preview invoice
            from utils.billing import generate_invoice_preview
            invoice_path = generate_invoice_preview(temp_order, temp_items)
            
            # Open the preview
            import platform
            import subprocess
            import os
            
            system = platform.system()
            try:
                if system == "Windows":
                    # Try multiple methods for Windows
                    try:
                        os.startfile(invoice_path)
                        print(f"Preview opened using os.startfile: {invoice_path}")
                    except Exception as startfile_error:
                        print(f"os.startfile failed: {startfile_error}")
                        subprocess.run(["start", str(invoice_path)], shell=True, check=True)
                        print(f"Preview opened using subprocess start: {invoice_path}")
                elif system == "Darwin":  # macOS
                    subprocess.run(["open", invoice_path], check=True)
                    print(f"Preview opened on macOS: {invoice_path}")
                else:  # Linux
                    subprocess.run(["xdg-open", invoice_path], check=True)
                    print(f"Preview opened on Linux: {invoice_path}")
                    
                messagebox.showinfo("Preview Generated", f"{get_text('preview_generated_success', self.language)}\nSaved to: {invoice_path}")
            except Exception as open_error:
                print(f"Failed to open preview: {open_error}")
                messagebox.showwarning("Preview Generated", f"Preview saved to: {invoice_path}\nBut failed to open automatically. Please open the file manually.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate preview: {str(e)}") 