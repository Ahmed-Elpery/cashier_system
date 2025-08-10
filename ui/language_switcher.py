"""
Language switcher utility for the Restaurant Cashier System
Allows users to switch between Arabic and English
"""

import tkinter as tk
from tkinter import ttk, messagebox
from .languages import get_text, LANGUAGES, DEFAULT_LANGUAGE

class LanguageSwitcher:
    def __init__(self, parent, current_language, on_language_change):
        """
        Initialize the language switcher
        
        Args:
            parent: Parent widget
            current_language: Current language code ('ar' or 'en')
            on_language_change: Callback function when language changes
        """
        self.parent = parent
        self.current_language = current_language
        self.on_language_change = on_language_change
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create the language switcher interface"""
        # Create frame for language switcher
        self.frame = tk.Frame(self.parent, bg='#ecf0f1', relief='raised', bd=1)
        self.frame.pack(fill='x', padx=5, pady=2)
        
        # Language label
        lang_label = tk.Label(
            self.frame,
            text="🌐 اللغة / Language:",
            font=('Arial', 10, 'bold'),
            bg='#ecf0f1'
        )
        lang_label.pack(side='left', padx=(10, 5))
        
        # Language selection combobox
        self.language_var = tk.StringVar(value=self.current_language)
        self.language_combo = ttk.Combobox(
            self.frame,
            textvariable=self.language_var,
            values=[(code, lang['name']) for code, lang in LANGUAGES.items()],
            state='readonly',
            width=15,
            font=('Arial', 10)
        )
        self.language_combo.pack(side='left', padx=5)
        
        # Set display values for combobox
        self.language_combo['values'] = [f"{lang['name']} ({code.upper()})" for code, lang in LANGUAGES.items()]
        
        # Set current selection
        current_lang_name = LANGUAGES[self.current_language]['name']
        self.language_combo.set(f"{current_lang_name} ({self.current_language.upper()})")
        
        # Bind selection change
        self.language_combo.bind('<<ComboboxSelected>>', self.on_language_selected)
        
        # Apply button
        self.apply_btn = tk.Button(
            self.frame,
            text="تطبيق / Apply",
            command=self.apply_language_change,
            bg='#3498db',
            fg='white',
            font=('Arial', 9, 'bold'),
            padx=10
        )
        self.apply_btn.pack(side='left', padx=5)
        
        # Current language indicator
        self.status_label = tk.Label(
            self.frame,
            text=f"الحالي / Current: {current_lang_name}",
            font=('Arial', 9),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        self.status_label.pack(side='right', padx=10)
    
    def on_language_selected(self, event=None):
        """Handle language selection change"""
        selected = self.language_combo.get()
        # Extract language code from selection (e.g., "العربية (AR)" -> "ar")
        for code, lang in LANGUAGES.items():
            if f"({code.upper()})" in selected:
                self.current_language = code
                break
    
    def apply_language_change(self):
        """Apply the selected language change"""
        try:
            # Call the callback to change language
            self.on_language_change(self.current_language)
            
            # Update status
            current_lang_name = LANGUAGES[self.current_language]['name']
            self.status_label.config(text=f"الحالي / Current: {current_lang_name}")
            
            # Show success message
            success_msg = f"تم تغيير اللغة إلى {current_lang_name} / Language changed to {current_lang_name}"
            messagebox.showinfo("Language Changed", success_msg)
            
        except Exception as e:
            error_msg = f"فشل في تغيير اللغة / Failed to change language: {str(e)}"
            messagebox.showerror("Error", error_msg)
    
    def get_current_language(self):
        """Get the currently selected language code"""
        return self.current_language
    
    def update_language(self, new_language):
        """Update the language switcher to reflect a new language"""
        self.current_language = new_language
        current_lang_name = LANGUAGES[new_language]['name']
        
        # Update combobox selection
        self.language_combo.set(f"{current_lang_name} ({new_language.upper()})")
        
        # Update status
        self.status_label.config(text=f"الحالي / Current: {current_lang_name}")
    
    def pack(self, **kwargs):
        """Pack the language switcher"""
        self.frame.pack(**kwargs)
    
    def pack_forget(self):
        """Unpack the language switcher"""
        self.frame.pack_forget()
