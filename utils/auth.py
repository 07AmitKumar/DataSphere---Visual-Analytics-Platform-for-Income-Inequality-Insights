import hashlib
from utils.db import get_db_connection

def hash_pw(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password, full_name, email):
    try:
        conn = get_db_connection()
        c = conn.cursor()
        c.execute("INSERT INTO users (username, password, full_name, email) VALUES (?, ?, ?, ?)",
                  (username, hash_pw(password), full_name, email))
        conn.commit()
        conn.close()
        return True, "Registration successful!"
    except Exception as e:
        return False, str(e)

def login_user(username, password):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT password, full_name, email, is_admin FROM users WHERE username = ?", (username,))
    res = c.fetchone()
    conn.close()

    if res and res[0] == hash_pw(password):
        return True, {"username": username, "full_name": res[1], "email": res[2], "is_admin": bool(res[3])}
    return False, "Invalid username or password."
