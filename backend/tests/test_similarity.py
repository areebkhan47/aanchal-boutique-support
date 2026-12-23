import sqlite3
import numpy as np
import pytest

from fastapi.testclient import TestClient

import main


class FakeEmbeddingModel:

    def encode(self, texts, **kwargs):
        return np.array([[0.1, 0.2, 0.3]], dtype=np.float32)


class FakeFaissIndex:

    ntotal = 3

    def search(self, query_embedding, number_of_results):
        scores = np.array([[0.95, 0.85, 0.75]], dtype=np.float32)
        positions = np.array([[1, 0, 2]], dtype=np.int64)

        return scores[:, :number_of_results], positions[:, :number_of_results]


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

    connection.executemany("""
        INSERT INTO tickets
        VALUES (?, ?, ?, ?, ?, ?)
    """, [
        (1, "Ali", "ali@example.com", "Size Exchange",
         "I want to exchange my dress.", "2026-12-20"),

        (2, "Sara", "sara@example.com", "Refund Request",
         "I want a refund for my order.", "2026-12-21"),

        (3, "Ahmed", "ahmed@example.com", "Damaged Dress",
         "My dress arrived damaged.", "2026-12-22"),
    ])

    connection.commit()
    connection.close()

    # Replace the actual database and AI resources.
    monkeypatch.setattr(main, "DATABASE_PATH", database_path)

    monkeypatch.setattr(
        main,
        "embedding_model",
        FakeEmbeddingModel()
    )

    monkeypatch.setattr(
        main,
        "faiss_index",
        FakeFaissIndex()
    )

    monkeypatch.setattr(
        main,
        "ticket_ids",
        np.array([1, 2, 3])
    )

    return TestClient(main.app)


def test_similar_tickets_success(client):

    response = client.get(
        "/similar",
        params={"text": "I want to exchange my dress"}
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data["results"]) == 3

    # FAISS ranking should be preserved.
    assert data["results"][0]["id"] == 2
    assert data["results"][1]["id"] == 1
    assert data["results"][2]["id"] == 3

    assert data["results"][0]["similarity_score"] == 0.95


def test_similarity_search_unavailable(client, monkeypatch):

    monkeypatch.setattr(main, "embedding_model", None)

    response = client.get(
        "/similar",
        params={"text": "dress exchange"}
    )

    assert response.status_code == 503


def test_empty_search_text(client):

    response = client.get(
        "/similar",
        params={"text": "   "}
    )

    assert response.status_code == 422


def test_search_text_too_long(client):

    response = client.get(
        "/similar",
        params={"text": "a" * 1001}
    )

    assert response.status_code == 422