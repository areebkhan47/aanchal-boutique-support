import sqlite3
import pytest

from fastapi.testclient import TestClient

import main


@pytest.fixture
def client(tmp_path, monkeypatch):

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
        VALUES (1, 'Ali', 'ali@example.com',
                'Size Exchange',
                'I want to exchange my dress.',
                '2026-12-20')
    """)

    connection.commit()
    connection.close()

    monkeypatch.setattr(main, "DATABASE_PATH", database_path)

    # Create the replies table in the temporary test database.
    main.create_replies_table()

    return TestClient(main.app)


def test_save_reply_success(client):

    response = client.post(
        "/save-reply",
        json={
            "ticket_id": 1,
            "reply_text": "Thank you for contacting us. We will help you with your exchange."
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Reply saved successfully."
    assert response.json()["ticket_id"] == 1


def test_save_reply_ticket_not_found(client):

    response = client.post(
        "/save-reply",
        json={
            "ticket_id": 999,
            "reply_text": "Thank you for contacting us."
        }
    )

    assert response.status_code == 404


def test_save_reply_empty_text(client):

    response = client.post(
        "/save-reply",
        json={
            "ticket_id": 1,
            "reply_text": "   "
        }
    )

    assert response.status_code == 400


def test_saved_reply_exists_in_database(client):

    client.post(
        "/save-reply",
        json={
            "ticket_id": 1,
            "reply_text": "This is my edited reply."
        }
    )

    connection = sqlite3.connect(main.DATABASE_PATH)

    saved_reply = connection.execute(
        "SELECT ticket_id, reply_text FROM replies"
    ).fetchone()

    connection.close()

    assert saved_reply == (1, "This is my edited reply.")