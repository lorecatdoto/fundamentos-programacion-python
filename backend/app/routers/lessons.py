import sqlite3
from typing import List

from fastapi import APIRouter, Depends

from app.database import get_db
from app.schemas import Lesson
from app.services import lessons as lessons_service

router = APIRouter(prefix="/lessons", tags=["lessons"])


@router.get("", response_model=List[Lesson])
def list_lessons(connection: sqlite3.Connection = Depends(get_db)):
    return lessons_service.list_lessons(connection)


@router.get("/{lesson_id}", response_model=Lesson)
def get_lesson(lesson_id: int, connection: sqlite3.Connection = Depends(get_db)):
    return lessons_service.get_lesson(connection, lesson_id)