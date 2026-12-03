import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("assessments.db")

def _connect():
    return sqlite3.connect(DB_PATH)

def save_assessment(data):
    with _connect() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS assessments
            (id INTEGER PRIMARY KEY AUTOINCREMENT, assessed_at TEXT,
             business_name TEXT, business_type TEXT, employee_count INTEGER,
             score INTEGER, risk_level TEXT)""")
        from datetime import datetime
        conn.execute("""INSERT INTO assessments
            (assessed_at, business_name, business_type, employee_count, score, risk_level)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (datetime.now().isoformat(timespec="seconds"), data["business_name"],
             data["business_type"], data["employee_count"], data["score"], data["level"]))

def load_assessments():
    with _connect() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS assessments
            (id INTEGER PRIMARY KEY AUTOINCREMENT, assessed_at TEXT,
             business_name TEXT, business_type TEXT, employee_count INTEGER,
             score INTEGER, risk_level TEXT)""")
        rows = conn.execute("""SELECT assessed_at, business_name, business_type,
            employee_count, score, risk_level FROM assessments ORDER BY id DESC LIMIT 50""").fetchall()
    keys = ["Assessed at", "Business", "Type", "Employees", "Score", "Risk level"]
    return [dict(zip(keys, row)) for row in rows]
