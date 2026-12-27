import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).parent / "maintenance.db"


def save(record, path=DB_PATH):
    with closing(sqlite3.connect(path)) as con, con:
        con.execute("""CREATE TABLE IF NOT EXISTS maintenance_complaints(
            id INTEGER PRIMARY KEY AUTOINCREMENT, complaint TEXT NOT NULL,
            category TEXT NOT NULL, priority TEXT NOT NULL,
            method TEXT NOT NULL, created_at DATETIME NOT NULL)""")
        cursor = con.execute(
            "INSERT INTO maintenance_complaints"
            "(complaint, category, priority, method, created_at) VALUES (?,?,?,?,?)",
            (record.complaint, record.category, record.priority,
             record.method, record.created_at))
        return cursor.lastrowid


def recent(limit=10, path=DB_PATH):
    with closing(sqlite3.connect(path)) as con:
        return con.execute(
            "SELECT id, category, priority, complaint FROM maintenance_complaints "
            "ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
