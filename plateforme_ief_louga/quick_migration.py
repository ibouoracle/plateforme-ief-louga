import sys
print("Starting migration...")
sys.stdout.flush()

try:
    import sqlite3
    print("SQLite imported successfully")
    
    from werkzeug.security import generate_password_hash
    print("Werkzeug imported successfully")
    
    import os
    print("OS module imported successfully")
    
    # Create database
    db_path = 'plateforme_ief_louga.db'
    if os.path.exists(db_path):
        os.remove(db_path)
        print("Old database removed")
    
    conn = sqlite3.connect(db_path)
    print("Database connection established")
    
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(80) UNIQUE NOT NULL,
            email VARCHAR(120) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            role VARCHAR(50) NOT NULL DEFAULT 'user',
            is_active BOOLEAN NOT NULL DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("Users table created")
    
    # Create admin user
    password_hash = generate_password_hash('admin123')
    cursor.execute('''
        INSERT INTO users (username, email, password_hash, role, is_active)
        VALUES (?, ?, ?, ?, ?)
    ''', ('admin', 'admin@ief-louga.sn', password_hash, 'admin', True))
    print("Admin user created")
    
    conn.commit()
    conn.close()
    print("Migration completed successfully!")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
