"""SQLite connection and schema helpers."""
import os
import sqlite3
from pathlib import Path
from typing import Iterator

DB_PATH = Path(os.getenv("DATABASE_PATH", Path(__file__).with_name("items.db")))


def init_db() -> None:
    """Create the items table when the app starts."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                quantity INTEGER NOT NULL CHECK (quantity >= 0),
                price REAL NOT NULL CHECK (price >= 0)
            )"""
        )
        connection.commit()


def get_db() -> Iterator[sqlite3.Connection]:
    """Yield one SQLite connection per API request and then close it."""
    connection = sqlite3.connect(DB_PATH, timeout=5)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
    finally:
        connection.close()
