import logging
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path("urls.db")


logger = logging.getLogger(__name__)


@contextmanager
def connect():
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.row_factory = sqlite3.Row
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db() -> None:
    with connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS links (
                code TEXT PRIMARY KEY,
                url TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                clicks INTEGER NOT NULL DEFAULT 0
            )
            """
        )


def insert_link(*, code: str, url: str) -> None:
    logger.info("Insert link: code=%s", code)
    with connect() as conn:
        conn.execute("INSERT INTO links (code, url) VALUES (?, ?)",
                     (code, url))


def get_url_by_code(code: str) -> str | None:
    with connect() as conn:
        row = conn.execute(
            "SELECT url FROM links WHERE code = ?", (code,)
            ).fetchone()
        return row["url"] if row else None


def code_exists(code: str) -> bool:
    with connect() as conn:
        row = conn.execute(
            "SELECT 1 FROM links WHERE code = ?", (code,)
            ).fetchone()
        return row is not None


def inc_clicks(code: str) -> None:
    with connect() as conn:
        conn.execute("UPDATE links SET clicks = clicks + 1 WHERE code = ?",
                     (code,))
