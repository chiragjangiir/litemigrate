import sqlite3


def get_page_size(conn: sqlite3.Connection) -> int:
    cursor = conn.execute("PRAGMA page_size;")
    row = cursor.fetchone()
    return int(row[0]) if row else 4096
