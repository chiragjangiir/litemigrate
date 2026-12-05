import sqlite3


def get_max_page_count(conn: sqlite3.Connection) -> int:
    cursor = conn.execute("PRAGMA max_page_count;")
    row = cursor.fetchone()
    return int(row[0]) if row else 1073741823
