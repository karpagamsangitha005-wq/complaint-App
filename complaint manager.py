
import sqlite3
from datetime import datetime

DB_NAME = "grievance.db"


def create_complaint_tables():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS smart_complaints (
            complaint_id INTEGER PRIMARY KEY AUTOINCREMENT,
            citizen_id INTEGER NOT NULL,
            category TEXT NOT NULL,
            department TEXT NOT NULL,
            location TEXT NOT NULL,
            description TEXT NOT NULL,
            priority TEXT DEFAULT 'MEDIUM',
            status TEXT DEFAULT 'Pending',
            officer_id INTEGER,
            created_at TEXT,
            FOREIGN KEY(citizen_id) REFERENCES citizens(citizen_id),
            FOREIGN KEY(officer_id) REFERENCES officers(officer_id)
        )
    """)

    conn.commit()
    conn.close()


def register_complaint(
    citizen_id,
    category,
    department,
    location,
    description,
    priority="MEDIUM"
):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO smart_complaints (
            citizen_id,
            category,
            department,
            location,
            description,
            priority,
            status,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, 'Pending', ?)
    """, (
        citizen_id,
        category,
        department,
        location,
        description,
        priority,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    complaint_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return f"TN2026-{complaint_id:05d}"


def get_citizen_complaints(citizen_id):

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM smart_complaints
        WHERE citizen_id = ?
        ORDER BY complaint_id DESC
    """, (citizen_id,))

    result = cursor.fetchall()
    conn.close()

    return result


def assign_officer(complaint_id, officer_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE smart_complaints
        SET officer_id = ?
        WHERE complaint_id = ?
    """, (officer_id, complaint_id))

    conn.commit()
    conn.close()


def get_officer_complaints(officer_id):

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM smart_complaints
        WHERE officer_id = ?
        ORDER BY complaint_id DESC
    """, (officer_id,))

    result = cursor.fetchall()
    conn.close()

    return result


def update_complaint_status(complaint_id, status):

    allowed_status = [
        "Pending",
        "In Progress",
        "Resolved"
    ]

    if status not in allowed_status:
        return False

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE smart_complaints
        SET status = ?
        WHERE complaint_id = ?
    """, (status, complaint_id))

    conn.commit()

    updated = cursor.rowcount > 0

    conn.close()

    return updated
