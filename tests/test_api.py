from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import db.db as db_module
from main import create_app


@pytest.fixture()
def client(tmp_path: Path):
    db_module.DB_PATH = tmp_path / "test.db"
    app = create_app()
    return TestClient(app)


def test_shorten_and_redirect(client: TestClient):
    r = client.post("/shorten", json={"url": "https://example.com"})
    assert r.status_code == 201
    code = r.json()["code"]

    r2 = client.get(f"/{code}", follow_redirects=False)
    assert r2.status_code in (307, 302)
    assert r2.headers["location"] == "https://example.com"


def test_404(client: TestClient):
    r = client.get("/nope", follow_redirects=False)
    assert r.status_code == 404


def test_invalid_url(client: TestClient):
    r = client.post("/shorten", json={"url": "ftp://example.com"})
    assert r.status_code == 422


def test_custom_code_conflict(client: TestClient):
    r1 = client.post("/shorten", json={"url": "https://a.com",
                                       "custom_code": "abc123"})
    assert r1.status_code == 201

    r2 = client.post("/shorten", json={"url": "https://b.com",
                                       "custom_code": "abc123"})
    assert r2.status_code == 409
