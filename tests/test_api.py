"""Endpoint tests for the Module 05 API."""
import pytest
from fastapi.testclient import TestClient

import database
from main import app

TEST_HEADERS = {"X-API-Key": "test-api-key"}


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Use a temporary database and API key for each test."""
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test_items.sqlite3")
    monkeypatch.setenv("API_KEY", "test-api-key")
    with TestClient(app) as test_client:
        yield test_client


def test_health_is_public(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_items_require_api_key(client):
    response = client.get("/items")
    assert response.status_code == 401


def test_create_list_update_and_delete_item(client):
    payload = {"name": "Notebook", "description": "A5 ruled", "quantity": 12, "price": 45.5}

    created = client.post("/items", json=payload, headers=TEST_HEADERS)
    assert created.status_code == 201
    item_id = created.json()["id"]
    assert created.json()["name"] == "Notebook"

    listed = client.get("/items", headers=TEST_HEADERS)
    assert len(listed.json()) == 1

    updated = client.put(
        f"/items/{item_id}",
        json={"name": "Notebook XL", "description": None, "quantity": 8, "price": 60},
        headers=TEST_HEADERS,
    )
    assert updated.status_code == 200
    assert updated.json()["name"] == "Notebook XL"

    deleted = client.delete(f"/items/{item_id}", headers=TEST_HEADERS)
    assert deleted.status_code == 204
    missing = client.get(f"/items/{item_id}", headers=TEST_HEADERS)
    assert missing.status_code == 404


def test_schema_rejects_negative_quantity(client):
    response = client.post(
        "/items",
        json={"name": "Pen", "quantity": -2, "price": 10},
        headers=TEST_HEADERS,
    )
    assert response.status_code == 422
