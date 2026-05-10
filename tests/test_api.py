from fastapi.testclient import TestClient
from backend.main import app
from backend.database import create_db_and_tables, engine
from sqlmodel import SQLModel
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)

def test_create_task():
    response = client.post(
        "/tasks/",
        json={"title": "Test Task", "duration": 45, "priority": "High"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["duration"] == 45
    assert data["priority"] == "High"

def test_get_schedule():
    # Add a task first
    client.post(
        "/tasks/",
        json={"title": "Schedule Task", "duration": 30, "priority": "Medium"},
    )
    response = client.get("/schedule/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Schedule Task"

def test_analytics():
    # Add one completed and one incomplete task
    client.post("/tasks/", json={"title": "Done", "duration": 60, "priority": "High", "completed": True})
    client.post("/tasks/", json={"title": "Todo", "duration": 60, "priority": "Low", "completed": False})

    response = client.get("/analytics/")
    assert response.status_code == 200
    data = response.json()
    assert data["total_tasks"] == 2
    assert data["completed_tasks"] == 1
