import json
import sqlite3
from typing import List, Optional


def _row_to_lesson(row: sqlite3.Row) -> dict:
    lesson = dict(row)
    lesson["code"] = json.loads(lesson["code"])
    lesson["options"] = json.loads(lesson["options"])
    return lesson


def get_all(connection: sqlite3.Connection) -> List[dict]:
    rows = connection.execute("SELECT * FROM lessons ORDER BY id").fetchall()
    return [_row_to_lesson(row) for row in rows]


def get_by_id(connection: sqlite3.Connection, lesson_id: int) -> Optional[dict]:
    row = connection.execute(
        "SELECT * FROM lessons WHERE id = ?", (lesson_id,)
    ).fetchone()
    return _row_to_lesson(row) if row else None


def count(connection: sqlite3.Connection) -> int:
    return connection.execute("SELECT COUNT(*) FROM lessons").fetchone()[0]


def create_many(connection: sqlite3.Connection, lessons: List[dict]) -> None:
    """Recibe lecciones con las claves del JSON original (desc, q, explain)."""
    for position, lesson in enumerate(lessons, start=1):
        connection.execute(
            """
            INSERT INTO lessons
                (id, title, icon, description, intro, body, tip,
                 code, question, options, answer, explanation)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                position,
                lesson["title"],
                lesson["icon"],
                lesson["desc"],
                lesson["intro"],
                lesson["body"],
                lesson["tip"],
                json.dumps(lesson["code"], ensure_ascii=False),
                lesson["q"],
                json.dumps(lesson["options"], ensure_ascii=False),
                lesson["answer"],
                lesson["explain"],
            ),
        )
    connection.commit()