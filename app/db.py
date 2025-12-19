from __future__ import annotations
import sqlite3
from pathlib import Path


DB_PATH = Path("data") / "jobs.db"

def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    with connect() as conn:
        conn.execute("""
    CREATE TABLE  IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT NOT NULL,
        role TEXT NOT NULL,
        link TEXT,
        location TEXT, 
        status TEXT NOT NULL,
        date_applied TEXT NOT NULL,
        follow_up_date TEXT,
        notes TEXT,
        created_at TEXT NOT NULL DEFAULT (datetime('now')),
        updated_at TEXT NOT NULL DEFAULT (datetime('now')) 
    );
    """)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_app_status ON applications(status);")