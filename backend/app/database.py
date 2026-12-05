import os
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = os.getenv("DB_PATH", str(BASE_DIR / "app.db"))

SCHEMA = """
CREATE TABLE IF NOT EXISTS lessons (
    id          INTEGER PRIMARY KEY,
    title       TEXT NOT NULL,
    icon        TEXT NOT NULL,
    description TEXT NOT NULL,
    intro       TEXT NOT NULL,
    body        TEXT NOT NULL,
    tip         TEXT NOT NULL,
    code        TEXT NOT NULL,
    question    TEXT NOT NULL,
    options     TEXT NOT NULL,
    answer      INTEGER NOT NULL,
    explanation TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS progress (
    lesson_id INTEGER PRIMARY KEY REFERENCES lessons(id)
);
"""

def init_db(connection: sqlite3.Connection) -> None:
    connection.executescript(SCHEMA)
    
def get_connection(path: str = DB_PATH) -> sqlite3.Connection:
    connection = sqlite3.connect(path, check_same_thread=False)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON") 
    return connection

def initialize_database(connection: sqlite3.Connection) -> None:
    connection.executescript(SCHEMA)

def get_db():
    connection = get_connection()
    try:
        yield connection
    finally:
        connection.close()