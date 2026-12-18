import pytest

import app as app_module


@pytest.fixture(autouse=True)
def reset_tasks():
    app_module.tasks.clear()
    app_module.task_id_control = 1
    app_module.app.config["TESTING"] = True


@pytest.fixture
def client():
    return app_module.app.test_client()


def test_create_task(client):
    response = client.post(
        "/tasks",
        json={"title": "nova tarefa", "description": "descrição teste"},
    )

    assert response.status_code == 200
    response_json = response.get_json()
    assert response_json["message"] == "Nova tarefa criada com sucesso"
    assert response_json["id"] == 1


def test_get_tasks(client):
    client.post("/tasks", json={"title": "nova tarefa", "description": "teste"})

    response = client.get("/tasks")

    assert response.status_code == 200
    response_json = response.get_json()
    assert len(response_json["tasks"]) == 1
    assert response_json["total_tasks"] == 1


def test_get_task(client):
    created = client.post(
        "/tasks",
        json={"title": "nova tarefa", "description": "teste"},
    ).get_json()

    response = client.get(f"/tasks/{created['id']}")

    assert response.status_code == 200
    assert response.get_json()["id"] == created["id"]


def test_update_task(client):
    created = client.post(
        "/tasks",
        json={"title": "nova tarefa", "description": "teste"},
    ).get_json()
    payload = {
        "completed": True,
        "description": "nova descrição",
        "title": "novo titulo",
    }

    response = client.put(f"/tasks/{created['id']}", json=payload)

    assert response.status_code == 200
    assert "message" in response.get_json()
    updated = client.get(f"/tasks/{created['id']}").get_json()
    assert updated["title"] == payload["title"]
    assert updated["description"] == payload["description"]
    assert updated["completed"] is True


def test_delete_task(client):
    created = client.post(
        "/tasks",
        json={"title": "nova tarefa", "description": "teste"},
    ).get_json()

    response = client.delete(f"/tasks/{created['id']}")

    assert response.status_code == 200
    assert "message" in response.get_json()
    assert client.get("/tasks").get_json()["total_tasks"] == 0
        