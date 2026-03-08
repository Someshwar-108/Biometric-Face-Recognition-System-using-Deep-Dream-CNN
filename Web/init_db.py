"""
Initialize the SQLite database for the Attendance Management System.
Run from project root: python Web/init_db.py
Or from Web/: python init_db.py
"""
import sqlite3
import os
import sys

# Ensure Web/ is in path for config import
_web_dir = os.path.dirname(os.path.abspath(__file__))
if _web_dir not in sys.path:
    sys.path.insert(0, _web_dir)

DB_PATH = os.path.join(_web_dir, 'Database.db')

def init_database():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Attendance (
            RollNo TEXT PRIMARY KEY,
            p1 TEXT, p2 TEXT, p3 TEXT, p4 TEXT, p5 TEXT, p6 TEXT, p7 TEXT
        )
    """)
    # Insert default roll numbers (update to match Web/config.py CLASS_LABELS)
    from config import CLASS_LABELS
    roll_numbers = [CLASS_LABELS[i][0] for i in sorted(CLASS_LABELS)]
    for roll in roll_numbers:
        cur.execute("INSERT OR IGNORE INTO Attendance (RollNo) VALUES (?)", (roll,))
    conn.commit()
    conn.close()
    print(f"Database initialized at {DB_PATH}")

if __name__ == '__main__':
    init_database()
