#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Debug script for migration issues
"""

print("=== Debug Migration Script ===")
print("1. Checking imports...")

try:
    import sqlite3
    print("✓ sqlite3 imported successfully")
except ImportError as e:
    print(f"✗ sqlite3 import failed: {e}")

try:
    import pandas as pd
    print("✓ pandas imported successfully")
except ImportError as e:
    print(f"✗ pandas import failed: {e}")

try:
    from werkzeug.security import generate_password_hash
    print("✓ werkzeug imported successfully")
except ImportError as e:
    print(f"✗ werkzeug import failed: {e}")

print("\n2. Creating simple database...")

try:
    conn = sqlite3.connect('test_db.db')
    cursor = conn.cursor()
    
    # Create a simple test table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS test_table (
            id INTEGER PRIMARY KEY,
            name TEXT
        )
    ''')
    
    # Insert test data
    cursor.execute("INSERT INTO test_table (name) VALUES (?)", ('test',))
    conn.commit()
    
    # Verify data
    cursor.execute("SELECT * FROM test_table")
    result = cursor.fetchall()
    print(f"✓ Database operations successful: {result}")
    
    conn.close()
    print("✓ Database connection closed")
    
except Exception as e:
    print(f"✗ Database operation failed: {e}")

print("\n3. Attempting to create admin user...")

try:
    from werkzeug.security import generate_password_hash
    password_hash = generate_password_hash('admin123')
    print(f"✓ Password hash generated: {password_hash[:20]}...")
except Exception as e:
    print(f"✗ Password hashing failed: {e}")

print("\n=== Debug completed ===")
