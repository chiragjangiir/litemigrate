import sqlite3


def get_cache_size(conn: sqlite3.Connection) -> int:
    cursor = conn.execute("PRAGMA cache_size;")
    row = cursor.fetchone()
    return int(row[0]) if row else -2000
