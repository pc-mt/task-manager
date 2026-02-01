"""
Initialize the Task Manager database
Run this script to create the database and tables from schema.sql
"""

import sys
from pathlib import Path

# Add src to path to import db module
sys.path.insert(0, str(Path(__file__).parent / "src"))

from db import verify_database


if __name__ == "__main__":
    print("Initializing Task Manager database...")
    print("-" * 50)
    
    if verify_database():
        print("-" * 50)
        print("Database initialization completed successfully!")
        sys.exit(0)
    else:
        print("-" * 50)
        print("Database initialization failed!")
        sys.exit(1)
