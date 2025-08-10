"""
Language support for the Restaurant Cashier System
Supports Arabic and English with RTL layout support
"""

# Language configuration
LANGUAGES = {
    'ar': {
        'name': 'العربية',
        'rtl': True,
        'font': ('Arial', 12),
        'title_font': ('Arial', 20, 'bold'),
        'header_font': ('Arial', 14, 'bold'),
        'button_font': ('Arial', 10, 'bold'),
    },
    'en': {
        'name': 'English',
        'rtl': False,
        'font': ('Arial', 12),
        'title_font': ('Arial', 20, 'bold'),
        'header_font': ('Arial', 14, 'bold'),
        'button_font': ('Arial', 10, 'bold'),
    }
}

# Text translations
TEXTS = {
    'ar': {
        # Main title
        'app_title': '🍽️ نظام نقاط البيع للمطعم',
        
        # Menu section
        'menu_title': '📋 عناصر القائمة',
        'search_label': 'بحث:',
        'search_placeholder': 'ابحث عن عنصر...',
        'no_items_message': 'لا توجد عناصر',
        'no_items_hint': 'اضغط "إضافة عنصر" لإضافة أول عنصر في القائمة',
        
        # Table headers
        'id_header': 'الرقم',
        'name_header': 'اسم العنصر',
        'price_header': 'السعر',
        'category_header': 'الفئة',
        'quantity_header': 'الكمية',
        'total_header': 'المجموع',
        'order_id_header': 'رقم الطلب',
        'date_header': 'التاريخ/الوقت',
        'status_header': 'الحالة',
        
        # Buttons
        'add_item_btn': '+ إضافة عنصر',
        'edit_item_btn': 'تعديل العنصر',
        'delete_item_btn': 'حذف العنصر',
        'complete_order_btn': 'إكمال الطلب',
        'clear_order_btn': 'مسح الطلب',
        'view_details_btn': 'عرض التفاصيل',
        'delete_order_btn': 'حذف الطلب',
        'print_invoice_btn': 'طباعة الفاتورة',
        'print_preview_btn': '🖨️ معاينة الطباعة',
        'print_invoice_dialog_title': 'طباعة الفاتورة',
        'print_preview_dialog_title': 'معاينة الطباعة',
        
        # Order section
        'current_order_title': '🛒 الطلب الحالي',
        'total_label': 'المجموع:',
        'no_items_in_order': 'لا توجد عناصر في الطلب',
        
        # Tabs
        'orders_history_tab': '📊 سجل الطلبات',
        'daily_sales_tab': '💰 المبيعات اليومية',
        
        # Dialogs
        'add_item_dialog_title': 'إضافة عنصر جديد',
        'edit_item_dialog_title': 'تعديل العنصر',
        'item_name_label': 'اسم العنصر:',
        'item_price_label': 'السعر:',
        'item_category_label': 'الفئة:',
        'quantity_label': 'الكمية:',
        'save_btn': 'حفظ',
        'cancel_btn': 'إلغاء',
        'delete_btn': 'حذف',
        'ok_btn': 'موافق',
        
        # Messages
        'item_added_success': 'تم إضافة العنصر بنجاح!',
        'item_updated_success': 'تم تحديث العنصر بنجاح!',
        'item_deleted_success': 'تم حذف العنصر بنجاح!',
        'order_completed_success': 'تم إكمال الطلب بنجاح!',
        'order_deleted_success': 'تم حذف الطلب بنجاح!',
        'invoice_printed_success': 'تم إنشاء الفاتورة وفتحها للطباعة!',
        'preview_generated_success': 'تم إنشاء معاينة الطلب وفتحها!',
        'confirm_delete_item': 'هل أنت متأكد من حذف هذا العنصر؟',
        'confirm_delete_order': 'هل أنت متأكد من حذف هذا الطلب؟',
        'no_items_selected': 'يرجى اختيار عنصر أولاً',
        'invalid_price': 'السعر غير صحيح',
        'item_exists': 'العنصر موجود بالفعل',
        'item_not_found': 'العنصر غير موجود',
        'order_empty': 'لا يمكن إنشاء طلب فارغ',
        'quantity_required': 'يرجى إدخال الكمية',
        
        # Categories
        'general_category': 'عام',
        'main_dish': 'طبق رئيسي',
        'appetizer': 'مقبلات',
        'dessert': 'حلويات',
        'beverage': 'مشروبات',
        'side_dish': 'طبق جانبي',
        
        # Status
        'completed_status': 'مكتمل',
        'pending_status': 'قيد الانتظار',
        'cancelled_status': 'ملغي',
        
        # Database
        'database_initialized': 'تم تهيئة قاعدة البيانات بنجاح!',
        'database_error': 'خطأ في قاعدة البيانات',
        'connection_failed': 'فشل الاتصال بقاعدة البيانات',
        
        # General
        'loading': 'جاري التحميل...',
        'error': 'خطأ',
        'warning': 'تحذير',
        'info': 'معلومات',
        'success': 'نجح',
        'failed': 'فشل',
        'yes': 'نعم',
        'no': 'لا',
        'close': 'إغلاق',
        'back': 'رجوع',
        'next': 'التالي',
        'previous': 'السابق',
    },
    
    'en': {
        # Main title
        'app_title': '🍽️ Restaurant Cashier System',
        
        # Menu section
        'menu_title': '📋 Menu Items',
        'search_label': 'Search:',
        'search_placeholder': 'Search for item...',
        'no_items_message': 'No Items',
        'no_items_hint': 'Click "Add Item" to add your first menu item',
        
        # Table headers
        'id_header': 'ID',
        'name_header': 'Item Name',
        'price_header': 'Price',
        'category_header': 'Category',
        'quantity_header': 'Qty',
        'total_header': 'Total',
        'order_id_header': 'Order ID',
        'date_header': 'Date/Time',
        'status_header': 'Status',
        
        # Buttons
        'add_item_btn': '+ Add Item',
        'edit_item_btn': 'Edit Item',
        'delete_item_btn': 'Delete Item',
        'complete_order_btn': 'Complete Order',
        'clear_order_btn': 'Clear Order',
        'view_details_btn': 'View Details',
        'delete_order_btn': 'Delete Order',
        'print_invoice_btn': 'Print Invoice',
        'print_preview_btn': '🖨️ Print Preview',
        'print_invoice_dialog_title': 'Print Invoice',
        'print_preview_dialog_title': 'Print Preview',
        
        # Order section
        'current_order_title': '🛒 Current Order',
        'total_label': 'Total:',
        'no_items_in_order': 'No items in order',
        
        # Tabs
        'orders_history_tab': '📊 Orders History',
        'daily_sales_tab': '💰 Daily Sales',
        
        # Dialogs
        'add_item_dialog_title': 'Add New Item',
        'edit_item_dialog_title': 'Edit Item',
        'item_name_label': 'Item Name:',
        'item_price_label': 'Price:',
        'item_category_label': 'Category:',
        'quantity_label': 'Quantity:',
        'save_btn': 'Save',
        'cancel_btn': 'Cancel',
        'delete_btn': 'Delete',
        'ok_btn': 'OK',
        
        # Messages
        'item_added_success': 'Item added successfully!',
        'item_updated_success': 'Item updated successfully!',
        'item_deleted_success': 'Item deleted successfully!',
        'order_completed_success': 'Order completed successfully!',
        'order_deleted_success': 'Order deleted successfully!',
        'invoice_printed_success': 'Invoice has been generated and opened for printing!',
        'preview_generated_success': 'Order preview has been generated and opened!',
        'confirm_delete_item': 'Are you sure you want to delete this item?',
        'confirm_delete_order': 'Are you sure you want to delete this order?',
        'no_items_selected': 'Please select an item first',
        'invalid_price': 'Invalid price',
        'item_exists': 'Item already exists',
        'item_not_found': 'Item not found',
        'order_empty': 'Cannot create empty order',
        'quantity_required': 'Please enter quantity',
        
        # Categories
        'general_category': 'General',
        'main_dish': 'Main Dish',
        'appetizer': 'Appetizer',
        'dessert': 'Dessert',
        'beverage': 'Beverage',
        'side_dish': 'Side Dish',
        
        # Status
        'completed_status': 'Completed',
        'pending_status': 'Pending',
        'cancelled_status': 'Cancelled',
        
        # Database
        'database_initialized': 'Database initialized successfully!',
        'database_error': 'Database error',
        'connection_failed': 'Database connection failed',
        
        # General
        'loading': 'Loading...',
        'error': 'Error',
        'warning': 'Warning',
        'info': 'Information',
        'success': 'Success',
        'failed': 'Failed',
        'yes': 'Yes',
        'no': 'No',
        'close': 'Close',
        'back': 'Back',
        'next': 'Next',
        'previous': 'Previous',
    }
}

# Default language
DEFAULT_LANGUAGE = 'ar'

def get_text(key, language=DEFAULT_LANGUAGE):
    """Get translated text for the given key and language"""
    if language in TEXTS and key in TEXTS[language]:
        return TEXTS[language][key]
    elif key in TEXTS['en']:
        return TEXTS['en'][key]  # Fallback to English
    else:
        return key  # Return key if no translation found

def get_language_config(language=DEFAULT_LANGUAGE):
    """Get language configuration for the given language"""
    if language in LANGUAGES:
        return LANGUAGES[language]
    else:
        return LANGUAGES['en']  # Fallback to English

def is_rtl(language=DEFAULT_LANGUAGE):
    """Check if the language is right-to-left"""
    config = get_language_config(language)
    return config.get('rtl', False)

def get_font(language=DEFAULT_LANGUAGE, font_type='font'):
    """Get font configuration for the given language and font type"""
    config = get_language_config(language)
    return config.get(font_type, config['font'])
