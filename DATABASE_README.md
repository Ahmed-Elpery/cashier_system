# Database Documentation - Restaurant Cashier System

## Overview

The Restaurant Cashier System uses SQLite for persistent data storage. All data (items, orders, invoices) is automatically saved to the database and persists between application sessions.

## Database Location

- **Development**: `cashier_system/data/cashier.db`
- **Installed Application**: `{install_dir}/data/cashier.db`

## Database Schema

### Tables

#### 1. `items` - Menu Items
```sql
CREATE TABLE items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    price REAL NOT NULL CHECK (price > 0),
    category TEXT DEFAULT 'General'
);
```

#### 2. `orders` - Orders/Invoices
```sql
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    total_price REAL NOT NULL CHECK (total_price >= 0),
    status TEXT DEFAULT 'completed'
);
```

#### 3. `order_details` - Order Items
```sql
CREATE TABLE order_details (
    detail_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL,
    item_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    price REAL NOT NULL CHECK (price >= 0),
    FOREIGN KEY (order_id) REFERENCES orders (order_id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES items (item_id) ON DELETE RESTRICT
);
```

## Data Persistence Features

### ✅ Automatic Data Saving
- **Items**: All CRUD operations (Create, Read, Update, Delete) are immediately saved to the database
- **Orders**: When an order is completed, it's automatically saved with all details
- **No Data Loss**: All changes are permanent and survive application restarts
- **Persistent Items**: All manually added items are preserved between application sessions

### ✅ Database Operations

#### Item Management
- `add_item(name, price, category)` - Add new menu item
- `update_item(item_id, name, price, category)` - Update existing item
- `delete_item(item_id)` - Delete item (prevents deletion if used in orders)
- `get_all_items()` - Get all menu items
- `get_item_by_id(item_id)` - Get specific item
- `search_items(search_term)` - Search items by name or category

#### Order Management
- `create_order(items_list)` - Create new order with items
- `get_order_by_id(order_id)` - Get order details
- `get_all_orders()` - Get all orders
- `get_orders_by_date(date)` - Get orders for specific date
- `delete_order(order_id)` - Delete order and its details

#### Data Integrity
- Foreign key constraints ensure data consistency
- Check constraints prevent invalid data (negative prices, zero quantities)
- Unique constraints prevent duplicate item names
- Cascade deletes ensure order details are removed when orders are deleted

## Application Startup Process

1. **Database Initialization**: Application checks if database exists
2. **Table Creation**: Creates tables if they don't exist
3. **Data Loading**: Loads all previously saved items and orders into the UI
4. **Ready State**: Application is ready for use

**Note**: The application preserves all manually added items between sessions. Items are only deleted when manually removed by the user.

## Database Utilities

### Backup and Maintenance
Located in `utils/db_utils.py`:

```bash
# Create database backup
python utils/db_utils.py backup

# Verify database integrity
python utils/db_utils.py verify

# Show database statistics
python utils/db_utils.py stats

# Reset database (WARNING: deletes all data)
python utils/db_utils.py reset
```

### Testing
Run the database test suite:

```bash
python test_database.py
```

This will test:
- All CRUD operations
- Data persistence between sessions
- Error handling
- Database integrity

## Installation and Deployment

### Development
1. Database is automatically created in `cashier_system/data/` directory
2. Sample data is inserted on first run
3. All changes are immediately saved

### Production Installation
1. The installer includes `cashier.db` in the `data/` folder
2. Database is automatically initialized on first run
3. User data persists between application updates

## Error Handling

The database system includes comprehensive error handling:

- **Connection Errors**: Graceful handling of database connection issues
- **Constraint Violations**: User-friendly error messages for data validation
- **File System Errors**: Proper handling of file permissions and disk space
- **Transaction Rollback**: Automatic rollback on failed operations

## Data Safety Features

### Backup Recommendations
- Regular backups using `db_utils.py backup`
- Database file is located in `data/cashier.db`
- Backup files include timestamps for version control

### Data Recovery
- Database uses SQLite's ACID compliance
- Automatic transaction management
- Foreign key constraints prevent data corruption
- Integrity checks available via `db_utils.py verify`

## Performance Considerations

- **Connection Pooling**: Each operation opens/closes connections as needed
- **Indexed Queries**: Primary keys and foreign keys are automatically indexed
- **Efficient Queries**: Optimized SQL statements for common operations
- **Memory Management**: Proper cleanup of database connections

## Troubleshooting

### Common Issues

1. **Database Not Found**
   - Check if `data/` directory exists
   - Verify file permissions
   - Run database initialization

2. **Permission Errors**
   - Ensure write permissions to `data/` directory
   - Check if database file is not locked by another process

3. **Data Not Persisting**
   - Verify database path is correct
   - Check for error messages in console
   - Run database integrity check

### Debug Information
The application provides debug output including:
- Database path and status
- Connection success/failure
- Operation results
- Error details

## Security Considerations

- **File Permissions**: Database file should have appropriate read/write permissions
- **Data Validation**: All input is validated before database operations
- **SQL Injection Prevention**: Parameterized queries prevent SQL injection
- **Access Control**: Application-level access control (no direct database access needed)

## Future Enhancements

Potential improvements for the database system:
- Database encryption
- Automated backup scheduling
- Data export/import functionality
- Multi-user support
- Audit logging
- Performance monitoring 