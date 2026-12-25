"""Tests for the home page and health endpoints."""

from fastapi.testclient import TestClient

from plaintender.api.app import app

client = TestClient(app)


def test_health_returns_ok() -> None:
    """/health returns 200 and the plain text 'ok'."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.text == "ok"


def test_home_shows_app_name() -> None:
    """/ returns 200 and includes the app name."""
    response = client.get("/")
    assert response.status_code == 200
    assert "PlainTender" in response.text


def test_home_shows_greeting() -> None:
    """/ says in one line what the site does."""
    response = client.get("/")
    assert "Ask about UK public contracts in plain English." in response.text
