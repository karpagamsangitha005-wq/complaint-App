import sqlite3
from datetime import datetime

DB_NAME = "smart_government.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        mobile TEXT NOT NULL,
        category TEXT NOT NULL,
        dept TEXT NOT NULL,
        location TEXT NOT NULL,
        status TEXT DEFAULT 'Pending',
        description TEXT NOT NULL,
        date TEXT NOT NULL,
        priority TEXT DEFAULT 'Medium'
    )
    """)
    conn.commit()
    conn.close()

def add_complaint(name, mobile, category, dept, location, description, priority="Medium"):
    conn = get_connection()
    cur = conn.cursor()
    date_str = datetime.now().strftime("%d-%m-%Y %I:%M %p")
    cur.execute("""
    INSERT INTO complaints (name, mobile, category, dept, location, status, description, date, priority)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, mobile, category, dept, location, 'Pending', description, date_str, priority))
    conn.commit()
    last_id = cur.lastrowid
    conn.close()
    return last_id

def get_all_complaints():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM complaints ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows

def get_complaint_by_id(cid):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM complaints WHERE id=?", (cid,))
    row = cur.fetchone()
    conn.close()
    return row

def update_status(cid, new_status):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE complaints SET status=? WHERE id=?", (new_status, cid))
    conn.commit()
    conn.close()

def get_department_stats():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT dept, COUNT(*) as count FROM complaints GROUP BY dept")
        dept_data = cur.fetchall()
        cur.execute("SELECT status, COUNT(*) as count FROM complaints GROUP BY status")
        status_data = cur.fetchall()
        cur.execute("SELECT category, COUNT(*) as count FROM complaints GROUP BY category")
        category_data = cur.fetchall()
        cur.execute("SELECT COUNT(*) as total FROM complaints")
        total = cur.fetchone()['total']
        conn.close()
        return {
            "dept": [dict(row) for row in dept_data],
            "status": [dict(row) for row in status_data],
            "category": [dict(row) for row in category_data],
            "total": total
        }
    except Exception as e:
        print(f"Error: {e}")
        conn.close()
        return {"dept": [], "status": [], "category": [], "total": 0}

def get_stats_summary():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM complaints")
    total = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM complaints WHERE status='Pending'")
    pending = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM complaints WHERE status='Resolved'")
    resolved = cur.fetchone()[0]
    conn.close()
    return total, pending, resolved

init_db()