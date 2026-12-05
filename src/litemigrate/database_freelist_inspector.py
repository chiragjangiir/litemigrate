import sqlite3


def get_freelist_count(conn: sqlite3.Connection) -> int:
    cursor = conn.execute("PRAGMA freelist_count;")
    row = cursor.fetchone()
    return int(row[0]) if row else 0
