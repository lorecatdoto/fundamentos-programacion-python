def test_progress_starts_empty(client):
    response = client.get("/progress")

    assert response.status_code == 200
    assert response.json() == {"completed": []}


def test_mark_completed_saves_progress(client):
    response = client.put("/progress/1")

    assert response.status_code == 204
    assert client.get("/progress").json() == {"completed": [1]}


def test_mark_completed_twice_is_idempotent(client):
    client.put("/progress/1")
    response = client.put("/progress/1")

    assert response.status_code == 204
    assert client.get("/progress").json() == {"completed": [1]}


def test_mark_unknown_lesson_returns_404(client):
    response = client.put("/progress/999")

    assert response.status_code == 404


def test_unmark_removes_progress(client):
    client.put("/progress/1")
    response = client.delete("/progress/1")

    assert response.status_code == 204
    assert client.get("/progress").json() == {"completed": []}