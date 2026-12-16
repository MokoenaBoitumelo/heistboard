import psycopg
import pytest

from app import create_app
from app.data import db


@pytest.fixture
def client():
    return create_app({"TESTING": True}).test_client()


def test_health_ok_when_database_answers(client, monkeypatch):
    monkeypatch.setattr(db, "ping", lambda: None)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_health_hides_details_when_database_is_down(client, monkeypatch):
    def fail():
        raise psycopg.OperationalError("connection to db-internal:5432 failed")

    monkeypatch.setattr(db, "ping", fail)

    response = client.get("/health")

    assert response.status_code == 503
    assert response.get_json() == {"status": "unavailable"}
