import sqlite3
from typing import List

from app.errors import LessonNotFoundError
from app.repositories import lessons as lessons_repo


def list_lessons(connection: sqlite3.Connection) -> List[dict]:
    return lessons_repo.get_all(connection)


def get_lesson(connection: sqlite3.Connection, lesson_id: int) -> dict:
    lesson = lessons_repo.get_by_id(connection, lesson_id)
    if lesson is None:
        raise LessonNotFoundError(lesson_id)
    return lesson