import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = os.environ.get("DB_PATH", "data/yaziou.sqlite3")
MIGRATIONS = Path(__file__).parent / "migrations"


def connect():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@contextmanager
def session():
    conn = connect()
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def migrate():
    """Applique dans l'ordre les fichiers NNN_*.sql non encore appliqués, un par transaction."""
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    conn = connect()
    try:
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("CREATE TABLE IF NOT EXISTS schema_migrations (version INTEGER PRIMARY KEY)")
        done = {row[0] for row in conn.execute("SELECT version FROM schema_migrations")}
        for path in sorted(MIGRATIONS.glob("*.sql")):
            version = int(path.name.split("_")[0])
            if version in done:
                continue
            conn.executescript(
                f"BEGIN;\n{path.read_text(encoding='utf-8')}\n"
                f"INSERT INTO schema_migrations VALUES ({version});\nCOMMIT;"
            )
    finally:
        conn.close()
