import sqlite3

from fastapi import APIRouter, Depends, Response, status

from app.database import get_db
from app.schemas import ProgressOut
from app.services import progress as progress_service

router = APIRouter(prefix="/progress", tags=["progress"])


@router.get("", response_model=ProgressOut)
def get_progress(connection: sqlite3.Connection = Depends(get_db)):
    return {"completed": progress_service.list_completed(connection)}


@router.put("/{lesson_id}", status_code=status.HTTP_204_NO_CONTENT)
def mark_completed(lesson_id: int, connection: sqlite3.Connection = Depends(get_db)):
    progress_service.mark_completed(connection, lesson_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.delete("/{lesson_id}", status_code=status.HTTP_204_NO_CONTENT)
def unmark_completed(lesson_id: int, connection: sqlite3.Connection = Depends(get_db)):
    progress_service.unmark_completed(connection, lesson_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)