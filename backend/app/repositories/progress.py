import sqlite3
from typing import List

def get_completed_ids(connection: sqlite3.Connection) -> List[int]:
    rows = connection.execute(
        "SELECT lesson_id FROM progress ORDER BY lesson_id"
    ).fetchall()
    return [row["lesson_id"] for row in rows]

def add(connection: sqlite3.Connection, lesson_id: int) -> None:
    connection.execute(
        "INSERT OR IGNORE INTO progress (lesson_id) VALUES (?)", (lesson_id,)
    )
    connection.commit()


def remove(connection: sqlite3.Connection, lesson_id: int) -> None:
    connection.execute("DELETE FROM progress WHERE lesson_id = ?", (lesson_id,))
    connection.commit()