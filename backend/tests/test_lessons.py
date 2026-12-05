def test_list_lessons_returns_all(client):
    response = client.get("/lessons")

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 2
    assert body[0]["id"] == 1
    assert body[0]["title"] == "Lección uno"


def test_get_lesson_returns_it(client):
    response = client.get("/lessons/2")

    assert response.status_code == 200
    assert response.json()["title"] == "Lección dos"
    assert response.json()["options"] == ["a", "b", "c"]


def test_get_lesson_not_found_returns_404(client):
    response = client.get("/lessons/999")

    assert response.status_code == 404