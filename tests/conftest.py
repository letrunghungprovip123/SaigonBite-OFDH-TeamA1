"""
Shared pytest fixtures for SaigonBite OFDH (Team A1) verification suite.
Author: Le Trung Hung (522H0032)

Provides an isolated SQLite DatabaseManager initialized with clean seed data
(`sql/02_create_tables.sql` + `sql/03_sample_data.sql`) and a FastAPI TestClient.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from src.dao.db import DatabaseManager
from src.main import create_app


@pytest.fixture
def db(tmp_path: Path) -> DatabaseManager:
    """Create an isolated temporary SQLite DB initialized via reset_demo_db()."""
    manager = DatabaseManager(tmp_path / "test_saigonbite.db")
    manager.reset_demo_db()
    return manager


@pytest.fixture
def client(db: DatabaseManager) -> Iterator[TestClient]:
    """Provide a FastAPI TestClient wired to the isolated temporary DatabaseManager."""
    app = create_app(db)
    with TestClient(app) as test_client:
        yield test_client
