"""REST contract for messages: happy path, validation, not found, pagination."""

from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from .factories import make_message, minutes_ago


def test_create_message_returns_201_and_trims_content(client: TestClient) -> None:
    response = client.post("/api/messages", json={"content": "  hi there  "})

    assert response.status_code == 201
    body = response.json()
    assert body["content"] == "hi there"
    assert body["id"]
    assert body["created_at"].endswith("Z") or "+00:00" in body["created_at"]


def test_create_message_rejects_blank_content(client: TestClient) -> None:
    response = client.post("/api/messages", json={"content": "   "})

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "validation_error"


def test_create_message_rejects_content_over_limit(client: TestClient) -> None:
    response = client.post("/api/messages", json={"content": "x" * 256})

    assert response.status_code == 422


def test_get_message_by_id(client: TestClient, db: Session) -> None:
    message = make_message(db, content="find me")

    response = client.get(f"/api/messages/{message.id}")

    assert response.status_code == 200
    assert response.json()["content"] == "find me"


def test_get_unknown_message_returns_404_envelope(client: TestClient) -> None:
    response = client.get(f"/api/messages/{uuid4()}")

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "not_found"


def test_list_messages_is_paginated_newest_first(client: TestClient, db: Session) -> None:
    make_message(db, content="old", created_at=minutes_ago(10))
    make_message(db, content="mid", created_at=minutes_ago(5))
    make_message(db, content="new", created_at=minutes_ago(1))

    first = client.get("/api/messages", params={"limit": 2}).json()
    second = client.get("/api/messages", params={"limit": 2, "offset": 2}).json()

    assert [m["content"] for m in first["items"]] == ["new", "mid"]
    assert [m["content"] for m in second["items"]] == ["old"]
    assert first["total"] == 3


def test_list_messages_rejects_limit_above_max(client: TestClient) -> None:
    assert client.get("/api/messages", params={"limit": 1000}).status_code == 422


def test_latest_messages(client: TestClient, db: Session) -> None:
    make_message(db, content="a", created_at=minutes_ago(2))
    make_message(db, content="b", created_at=minutes_ago(1))

    response = client.get("/api/messages/latest", params={"limit": 1})

    assert [m["content"] for m in response.json()] == ["b"]


def test_health(client: TestClient) -> None:
    assert client.get("/api/health").json() == {"status": "ok"}
