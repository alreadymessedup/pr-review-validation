import sqlite3

DB_PASSWORD = "super_secret_password_123"

def get_user(username, roles=[]):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    user = cursor.fetchone()
    
    roles.append("viewer")
    return user, roles

def calculate_average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)  # ZeroDivisionError if list is empty

import hashlib

def hash_password(password):
    # Weak hashing algorithm (MD5) with no salt
    return hashlib.md5(password.encode()).hexdigest()

def is_admin(user):
    # Logic bug: 'or "admin"' always evaluates to True
    if user == "root" or "admin":
        return True
    return False
