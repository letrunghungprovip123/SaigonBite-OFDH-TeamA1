"""
SQLite Database Connection & Atomic Transaction Manager for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Supports:
- Foreign key enforcement (PRAGMA foreign_keys = ON) on every connection.
- Atomic BEGIN IMMEDIATE / COMMIT / ROLLBACK context manager (NFR-03).
- Reproducible bootstrap & 1-click Demo Reset from sql/02_create_tables.sql & sql/03_sample_data.sql.
"""

from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SQL_DIR = PROJECT_ROOT / "sql"
DATA_DIR = PROJECT_ROOT / "data"
DEFAULT_DB_PATH = DATA_DIR / "saigonbite_ofdh.db"


class DatabaseManager:
    """Centralized SQLite connection & transaction coordinator."""

    def __init__(self, db_path: Optional[Path | str] = None) -> None:
        env_path = os.environ.get("SAIGONBITE_DB_PATH")
        if db_path is not None:
            self.db_path = Path(db_path)
        elif env_path:
            self.db_path = Path(env_path)
        else:
            self.db_path = DEFAULT_DB_PATH
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

    def get_connection(self) -> sqlite3.Connection:
        """Open a SQLite connection with foreign keys ON and Row dict-like access."""
        conn = sqlite3.connect(str(self.db_path), timeout=15.0, isolation_level=None)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("PRAGMA journal_mode = WAL;")
        return conn

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        """
        Execute multiple DAO operations in one strict atomic transaction (NFR-03).
        If ANY exception occurs inside the block, all changes roll back cleanly.
        """
        conn = self.get_connection()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            yield conn
            conn.execute("COMMIT;")
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def init_schema(self) -> None:
        """Execute sql/02_create_tables.sql to create all 11 tables and indexes."""
        ddl_sql = (SQL_DIR / "02_create_tables.sql").read_text(encoding="utf-8")
        conn = self.get_connection()
        try:
            conn.executescript(ddl_sql)
        finally:
            conn.close()

    def seed_sample_data(self) -> None:
        """Execute sql/03_sample_data.sql on an empty schema."""
        seed_sql = (SQL_DIR / "03_sample_data.sql").read_text(encoding="utf-8")
        conn = self.get_connection()
        try:
            conn.executescript(seed_sql)
        finally:
            conn.close()

    def ensure_initialized(self) -> None:
        """Create schema and seed data if database does not yet contain hubs."""
        self.init_schema()
        conn = self.get_connection()
        try:
            row = conn.execute("SELECT COUNT(*) AS cnt FROM hubs;").fetchone()
            if row["cnt"] == 0:
                self.seed_sample_data()
        finally:
            conn.close()

    def reset_demo_db(self) -> None:
        """Wipe and rebuild database cleanly from SQL DDL + seed scripts (1-click Live Demo reset)."""
        for suffix in ("", "-wal", "-shm", "-journal"):
            candidate = Path(f"{self.db_path}{suffix}")
            if candidate.exists():
                candidate.unlink()
        self.init_schema()
        self.seed_sample_data()


default_db = DatabaseManager()
