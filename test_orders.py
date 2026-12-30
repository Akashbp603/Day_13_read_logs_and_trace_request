from fastapi.testclient import TestClient

from app import repository
from app.main import app


def test_order_saves_correct_values(tmp_path, monkeypatch):
    monkeypatch.setattr(repository, "DB_PATH", str(tmp_path / "test.db"))
    repository.init_db()
    client = TestClient(app)

    response = client.post("/orders", json={"email": "test@example.com", "quantity": 3})

    assert response.status_code == 201
    body = response.json()
    assert body["quantity"] == 3
    assert body["total"] == 1500