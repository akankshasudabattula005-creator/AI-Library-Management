# ============================================================
#  AI Library Management System
#  Author : Akanksha Sudabattula
#  File   : database/db.py — DB connection & initialization
# ============================================================

import sqlite3
import os

DB_PATH     = os.path.join(os.path.dirname(__file__), "library.db")
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "schema.sql")


def get_connection():
    """Return a connection with foreign key support enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row          # access columns by name
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_database():
    """Create tables and insert sample data if DB does not exist."""
    if os.path.exists(DB_PATH):
        return  # already initialized

    with get_connection() as conn:
        with open(SCHEMA_PATH, "r") as f:
            sql = f.read()
        conn.executescript(sql)
    print("  [INFO] Database initialized successfully.")


def run_query(sql: str, params: tuple = (), fetch: str = "all"):
    """
    Execute a SQL query safely.
    fetch = 'all'  → returns list of rows
    fetch = 'one'  → returns single row
    fetch = 'none' → for INSERT/UPDATE/DELETE
    """
    with get_connection() as conn:
        cursor = conn.execute(sql, params)
        if fetch == "all":
            return cursor.fetchall()
        elif fetch == "one":
            return cursor.fetchone()
        else:
            conn.commit()
            return cursor.lastrowid
