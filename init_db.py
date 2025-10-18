import sqlite3

# Connect to SQLite (will create missing_children.db if it doesn't exist)
conn = sqlite3.connect('missing_children.db')
cursor = conn.cursor()

# Create user_requests table (stores uploaded child info)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS user_requests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        child_name TEXT NOT NULL,
        address TEXT NOT NULL,
        image BLOB NOT NULL
    )
''')

# Create users and authorities table for login (optional, can use hardcoded too)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS authorities (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL
    )
''')

# Add dummy login credentials (optional)
cursor.execute("INSERT OR IGNORE INTO users VALUES (?, ?)", ("user1", "pass123"))
cursor.execute("INSERT OR IGNORE INTO authorities VALUES (?, ?)", ("admin1", "admin123"))

conn.commit()
conn.close()

print("Database and tables initialized.")
