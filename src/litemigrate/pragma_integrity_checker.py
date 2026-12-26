import sqlite3


def check_database_integrity_fast(conn: sqlite3.Connection) -> bool:
    cursor = conn.execute("PRAGMA quick_check;")
    row = cursor.fetchone()
    return bool(row and row[0] == "ok")
