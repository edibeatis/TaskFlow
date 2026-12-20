from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_task():
    response = client.post(
        "/tasks",
        json={"title": "Complete TaskFlow project"}
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Complete TaskFlow project"


def test_create_task_with_empty_title():
    response = client.post(
        "/tasks",
        json={"title": ""}
    )

    assert response.status_code == 422