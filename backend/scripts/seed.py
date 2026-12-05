import json
from pathlib import Path

from app.database import get_connection, init_db
from app.repositories import lessons as lessons_repo

LESSONS_FILE = Path(__file__).resolve().parent.parent / "app" / "data" / "lessons.json"


def main() -> None:
    connection = get_connection()
    init_db(connection)

    if lessons_repo.count(connection) > 0:
        print("La base ya tiene lecciones, no se hace nada.")
        return

    lessons = json.loads(LESSONS_FILE.read_text(encoding="utf-8"))
    lessons_repo.create_many(connection, lessons)
    print(f"{len(lessons)} lecciones cargadas.")


if __name__ == "__main__":
    main()