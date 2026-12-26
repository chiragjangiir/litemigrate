import sqlite3


def get_user_version(conn: sqlite3.Connection) -> int:
    cursor = conn.execute("PRAGMA user_version;")
    row = cursor.fetchone()
    return int(row[0]) if row else 0


def set_user_version(conn: sqlite3.Connection, version: int) -> None:
    v = max(0, int(version))
    conn.execute(f"PRAGMA user_version = {v};")
