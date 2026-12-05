import sqlite3


def init_history_table(conn: sqlite3.Connection) -> bool:
    conn.execute("""
    CREATE TABLE IF NOT EXISTS _litemigrate_history (
        version TEXT PRIMARY KEY,
        applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        checksum TEXT NOT NULL
    );
    """)
    return True


def record_migration(conn: sqlite3.Connection, version: str, checksum: str) -> None:
    conn.execute(
        "INSERT OR REPLACE INTO _litemigrate_history (version, checksum) VALUES (?, ?);",
        (version, checksum),
    )
