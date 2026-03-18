import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def get_db_connection():
    return sqlite3.connect(DB_PATH)

# Alias for backwards compat
get_connection = get_db_connection

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL,
            full_name TEXT,
            email TEXT,
            is_admin INTEGER DEFAULT 0
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            email TEXT,
            dashboard TEXT,
            rating INTEGER,
            comment TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            subject TEXT,
            message TEXT,
            username TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS dashboards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            url TEXT
        )
    """)
    
    # Schema migration: check if is_admin column exists, add it if not
    try:
        c.execute("SELECT is_admin FROM users LIMIT 1")
    except sqlite3.OperationalError:
        c.execute("ALTER TABLE users ADD COLUMN is_admin INTEGER DEFAULT 0")

    # Schema migration: check if URL column exists in dashboards, add it if not
    try:
        c.execute("SELECT url FROM dashboards LIMIT 1")
    except sqlite3.OperationalError:
        c.execute("ALTER TABLE dashboards ADD COLUMN url TEXT")
        c.execute("UPDATE dashboards SET url = 'https://app.powerbi.com/view?r=eyJrIjoiNTI0Y2EwMTktNjZiYS00Yzc5LWIwOWYtN2M0ZjgyYjUxNGRiIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9&pageName=ea1390e4feddc406cdce' WHERE id=1")
        c.execute("UPDATE dashboards SET url = 'https://app.powerbi.com/view?r=eyJrIjoiNTI0Y2EwMTktNjZiYS00Yzc5LWIwOWYtN2M0ZjgyYjUxNGRiIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9&pageName=3b4514900cd80813d20a' WHERE id=2")
        c.execute("UPDATE dashboards SET url = 'https://app.powerbi.com/view?r=eyJrIjoiNTI0Y2EwMTktNjZiYS00Yzc5LWIwOWYtN2M0ZjgyYjUxNGRiIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9&pageName=5472b00120977a0a43c5' WHERE id=3")

    # Create default admin if not exists
    c.execute("SELECT * FROM users WHERE username='admin'")
    if not c.fetchone():
        import hashlib
        hashed_pw = hashlib.sha256('admin123'.encode()).hexdigest()
        c.execute(
            "INSERT INTO users (username, password, full_name, email, is_admin) VALUES (?, ?, ?, ?, ?)",
            ("admin", hashed_pw, "Administrator", "admin@datasphere.com", 1)
        )
        
    conn.commit()
    conn.close()

# Initialize on import
init_db()
