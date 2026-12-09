
import streamlit as st
import sqlite3
import hashlib

DB_NAME = "grievance.db"


def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


def create_auth_tables():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS citizens (
            citizen_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mobile TEXT UNIQUE NOT NULL,
            email TEXT,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS officers (
            officer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            department TEXT
        )
    """)

    conn.commit()
    conn.close()


def register_citizen(name, mobile, email, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO citizens
            (name, mobile, email, password)
            VALUES (?, ?, ?, ?)
        """, (
            name,
            mobile,
            email,
            hash_password(password)
        ))

        conn.commit()
        return cursor.lastrowid

    except sqlite3.IntegrityError:
        return None

    finally:
        conn.close()


def citizen_login(mobile, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT citizen_id, name
        FROM citizens
        WHERE mobile = ? AND password = ?
    """, (mobile, hash_password(password)))

    result = cursor.fetchone()
    conn.close()

    return result


def officer_login(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT officer_id, name, department
        FROM officers
        WHERE username = ? AND password = ?
    """, (username, hash_password(password)))

    result = cursor.fetchone()
    conn.close()

    return result


def add_officer(name, username, password, department):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO officers
            (name, username, password, department)
            VALUES (?, ?, ?, ?)
        """, (
            name,
            username,
            hash_password(password),
            department
        ))

        conn.commit()
        return cursor.lastrowid

    except sqlite3.IntegrityError:
        return None

    finally:
        conn.close()
