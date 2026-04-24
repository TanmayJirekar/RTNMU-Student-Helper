import sqlite3
import os
import hashlib

DB_PATH = os.path.join("data", "rtmnu.db")

def get_db_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    conn = get_db_connection()
    c = conn.cursor()
    
    # Create Users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'student'
        )
    ''')
    
    # Create PYQs table
    c.execute('''
        CREATE TABLE IF NOT EXISTS pyqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course TEXT,
            semester INTEGER,
            subject TEXT,
            year TEXT,
            filename TEXT,
            filepath TEXT,
            uploaded_by TEXT
        )
    ''')
    
    # Create Answers table
    c.execute('''
        CREATE TABLE IF NOT EXISTS answers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_text TEXT,
            subject TEXT,
            model_answer TEXT,
            marks INTEGER,
            uploaded_by TEXT
        )
    ''')
    
    # Check if admin user exists, if not create default admin
    c.execute("SELECT * FROM users WHERE username='admin'")
    if not c.fetchone():
        # default admin:admin
        admin_hash = hashlib.sha256("admin".encode()).hexdigest()
        c.execute("INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)", 
                  ("admin", admin_hash, "admin"))
    
    conn.commit()
    conn.close()

def add_user(username, password):
    conn = get_db_connection()
    c = conn.cursor()
    try:
        pw_hash = hashlib.sha256(password.encode()).hexdigest()
        c.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, pw_hash))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def verify_user(username, password):
    conn = get_db_connection()
    c = conn.cursor()
    pw_hash = hashlib.sha256(password.encode()).hexdigest()
    c.execute("SELECT role FROM users WHERE username=? AND password_hash=?", (username, pw_hash))
    user = c.fetchone()
    conn.close()
    if user:
        return user['role']
    return None

def add_pyq(course, semester, subject, year, filename, filepath, uploaded_by):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO pyqs (course, semester, subject, year, filename, filepath, uploaded_by)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (course, semester, subject, year, filename, filepath, uploaded_by))
    conn.commit()
    conn.close()

def get_all_pyqs():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM pyqs ORDER BY year DESC")
    papers = c.fetchall()
    conn.close()
    return papers

def get_pyqs_by_filter(course=None, semester=None, subject=None):
    conn = get_db_connection()
    c = conn.cursor()
    
    query = "SELECT * FROM pyqs WHERE 1=1"
    params = []
    
    if course and course != "All":
        query += " AND course=?"
        params.append(course)
    if semester and semester != "All":
        query += " AND semester=?"
        params.append(semester)
    if subject and subject != "All":
        query += " AND subject=?"
        params.append(subject)
        
    query += " ORDER BY year DESC"
    
    c.execute(query, tuple(params))
    papers = c.fetchall()
    conn.close()
    return papers

def add_answer(question_text, subject, model_answer, marks, uploaded_by):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO answers (question_text, subject, model_answer, marks, uploaded_by)
        VALUES (?, ?, ?, ?, ?)
    """, (question_text, subject, model_answer, marks, uploaded_by))
    conn.commit()
    conn.close()

def search_answers(query_text=None, subject=None):
    conn = get_db_connection()
    c = conn.cursor()
    
    query = "SELECT * FROM answers WHERE 1=1"
    params = []
    
    if query_text:
        query += " AND question_text LIKE ?"
        params.append(f"%{query_text}%")
    if subject and subject != "All":
        query += " AND subject=?"
        params.append(subject)
        
    c.execute(query, tuple(params))
    results = c.fetchall()
    conn.close()
    return results

if __name__ == "__main__":
    initialize_database()
