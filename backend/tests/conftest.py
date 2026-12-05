import pytest
from fastapi.testclient import TestClient

from app.database import get_connection, get_db, init_db
from app.main import app
from app.repositories import lessons as lessons_repo

SAMPLE_LESSONS = [
    {
        "title": "Lección uno",
        "icon": "A",
        "desc": "Descripción uno",
        "intro": "Intro uno",
        "body": "Cuerpo uno",
        "tip": "Tip uno",
        "code": ["py", "java", "go"],
        "q": "¿Pregunta uno?",
        "options": ["a", "b", "c"],
        "answer": 1,
        "explain": "Explicación uno",
    },
    {
        "title": "Lección dos",
        "icon": "B",
        "desc": "Descripción dos",
        "intro": "Intro dos",
        "body": "Cuerpo dos",
        "tip": "Tip dos",
        "code": ["py", "java", "go"],
        "q": "¿Pregunta dos?",
        "options": ["a", "b", "c"],
        "answer": 0,
        "explain": "Explicación dos",
    },
]


@pytest.fixture
def connection():
    conn = get_connection(":memory:")
    init_db(conn)
    lessons_repo.create_many(conn, SAMPLE_LESSONS)
    yield conn
    conn.close()


@pytest.fixture
def client(connection):
    app.dependency_overrides[get_db] = lambda: connection
    yield TestClient(app)
    app.dependency_overrides.clear()