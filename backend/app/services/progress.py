import sqlite3
from typing import List

from app.repositories import progress as progress_repo
from app.services import lessons as lessons_service


def list_completed(connection: sqlite3.Connection) -> List[int]:
    return progress_repo.get_completed_ids(connection)


def mark_completed(connection: sqlite3.Connection, lesson_id: int) -> None:
    lessons_service.get_lesson(connection, lesson_id)  # lanza error si no existe
    progress_repo.add(connection, lesson_id)


def unmark_completed(connection: sqlite3.Connection, lesson_id: int) -> None:
    lessons_service.get_lesson(connection, lesson_id)
    progress_repo.remove(connection, lesson_id)