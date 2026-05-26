import os
import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import main


def pytest_ignore_collect(collection_path, config):
    path = Path(str(collection_path))
    needs_live_server = path.suffix in {".yaml", ".yml"} or "test_e2e" in path.name
    if needs_live_server and os.getenv("LIVE_SERVER") != "1":
        return True
    return False


@pytest.fixture
def db_path(tmp_path, monkeypatch):
    path = tmp_path / "test.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{path}")

    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE produtos (nome TEXT PRIMARY KEY, preco REAL, estoque INTEGER)"
    )
    conn.executemany(
        "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
        [
            ("teclado", 200.0, 10),
            ("mouse", 100.0, 5),
            ("monitor", 900.0, 0),
        ],
    )
    conn.commit()
    conn.close()

    yield path

    if path.exists():
        path.unlink()


@pytest.fixture
def db_connection(db_path):
    conn = main.get_db_connection()
    yield conn
    conn.close()


@pytest.fixture
def client(db_path):
    with TestClient(main.app) as test_client:
        yield test_client
    main.app.dependency_overrides.clear()
