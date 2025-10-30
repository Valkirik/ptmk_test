import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("employees.db")

class Database:
    def __init__(self, path: Path = DB_PATH):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.cur = self.conn.cursor()

    def create_table(self):
        self.cur.execute("""CREATE TABLE IF NOT EXISTS employees(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        last_name TEXT NOT NULL,
        first_name TEXT NOT NULL,
        middle_name TEXT NOT NULL,
        birthdate TEXT NOT NULL, --ISO 'YYY-MM-DD'
        gender TEXT NOT NULL CHECK (gender IN ('Male', 'Female')),
        UNIQUE(last_name, first_name, middle_name, birthdate) 
        );""")

    def close(self):
        self.conn.close()