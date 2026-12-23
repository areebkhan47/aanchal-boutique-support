import sqlite3
import pytest

from fastapi.testclient import TestClient
from requests.exceptions import RequestException

import main


@pytest.fixture
def client(tmp_path, monkeypatch):

    # Create a temporary SQLite database.
    database_path = tmp_path / "test_tickets.db"

    connection = sqlite3.connect(database_path)

    connection.execute("""
        CREATE TABLE tickets (
            id INTEGER PRIMARY KEY,
            customer_name TEXT,
            customer_email TEXT,
            subject TEXT,
            body TEXT,
            date TEXT
        )
    """)

    connection.execute("""
        INSERT INTO tickets
        VALUES (
            1,
            'Ali',
            'ali@example.com',
            'Size Exchange',
            'I want to exchange my dress.',
            '2026-12-20'
        )
    """)

    connection.commit()
    connection.close()

    monkeypatch.setattr(main, "DATABASE_PATH", database_path)

    return TestClient(main.app)


# Test 1: Successful draft generation
def test_generate_draft_success(client, monkeypatch):

    monkeypatch.setattr(
        main,
        "generate_reply",
        lambda text: "Thank you for contacting us. We can help you exchange your dress."
    )

    response = client.post(
        "/draft",
        json={"ticket_id": 1}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["ticket_id"] == 1
    assert data["subject"] == "Size Exchange"
    assert "exchange your dress" in data["draft"]


# Test 2: Ticket does not exist
def test_ticket_not_found(client):

    response = client.post(
        "/draft",
        json={"ticket_id": 999}
    )

    assert response.status_code == 404


# Test 3: Unsafe reply gets replaced
def test_unsafe_draft_replaced(client, monkeypatch):

    monkeypatch.setattr(
        main,
        "generate_reply",
        lambda text: "You are an idiot."
    )

    response = client.post(
        "/draft",
        json={"ticket_id": 1}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["draft"] == main.SAFE_FALLBACK


# Test 4: Ollama connection failure
def test_ai_connection_failure(client, monkeypatch):

    def mock_generate_reply(text):
        raise RequestException("Ollama connection failed")

    monkeypatch.setattr(
        main,
        "generate_reply",
        mock_generate_reply
    )

    response = client.post(
        "/draft",
        json={"ticket_id": 1}
    )

    assert response.status_code == 503


# Test 5: Invalid AI output
def test_invalid_ai_output(client, monkeypatch):

    def mock_generate_reply(text):
        raise ValueError("Generated reply failed validation.")

    monkeypatch.setattr(
        main,
        "generate_reply",
        mock_generate_reply
    )

    response = client.post(
        "/draft",
        json={"ticket_id": 1}
    )

    assert response.status_code == 422