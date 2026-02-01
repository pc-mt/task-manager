"""
Database module for Task Manager
Handles SQLite database initialization and connection management
"""

import sqlite3
from pathlib import Path

# Database file path (in data folder)
PROJECT_ROOT = Path(__file__).parent.parent
DB_PATH = PROJECT_ROOT / "data" / "tasks.db"
SCHEMA_PATH = PROJECT_ROOT / "schema.sql"

def get_connection():
    """
    Get a database connection with foreign keys enabled and row factory.
    
    The connection supports context manager protocol:
        with get_connection() as conn:
            cursor = conn.cursor()
            # ... operations ...
            conn.commit()
    
    Returns:
        sqlite3.Connection: Database connection with foreign keys enabled
                           and row_factory set to sqlite3.Row
        
    Raises:
        sqlite3.Error: If connection fails
    """
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """
    Initialize the database by creating tables from schema.sql.
    Creates the database file if it doesn't exist.
    
    Returns:
        bool: True if initialization successful, False otherwise
        
    Raises:
        FileNotFoundError: If schema.sql doesn't exist
        sqlite3.Error: If database operations fail
    """
    try:
        # Check if schema file exists
        if not SCHEMA_PATH.exists():
            raise FileNotFoundError(f"Schema file not found: {SCHEMA_PATH}")
        
        # Create data directory if it doesn't exist
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        
        # Read schema file
        with open(SCHEMA_PATH, 'r', encoding='utf-8') as f:
            schema_sql = f.read()
        
        # Create database connection (using context manager)
        with get_connection() as conn:
            cursor = conn.cursor()
            
            # Execute schema SQL
            cursor.executescript(schema_sql)
            
            # Commit changes
            conn.commit()
        
        print(f"Database initialized successfully: {DB_PATH}")
        return True
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return False
    except sqlite3.Error as e:
        print(f"Database error during initialization: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error during initialization: {e}")
        return False


def check_tables_exist():
    """
    Check if required tables (projects and tasks) exist in the database.
    
    Returns:
        bool: True if both tables exist, False otherwise
    """
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            
            # Check if tables exist
            cursor.execute("""
                SELECT name FROM sqlite_master 
                WHERE type='table' AND name IN ('projects', 'tasks')
            """)
            
            tables = {row[0] for row in cursor.fetchall()}
        
        required_tables = {'projects', 'tasks'}
        return required_tables.issubset(tables)
        
    except sqlite3.Error as e:
        print(f"Error checking tables: {e}")
        return False


def verify_database():
    """
    Verify that the database exists and has the required tables.
    If not, attempt to initialize it.
    
    Returns:
        bool: True if database is ready, False otherwise
    """
    # Check if database file exists
    if not DB_PATH.exists():
        print(f"Database file not found: {DB_PATH}")
        print("Initializing database...")
        return init_database()
    
    # Check if tables exist
    if not check_tables_exist():
        print("Required tables not found. Initializing database...")
        return init_database()
    
    return True


if __name__ == "__main__":
    # Allow running this module directly to initialize the database
    if verify_database():
        print("Database is ready!")
    else:
        print("Database initialization failed!")
