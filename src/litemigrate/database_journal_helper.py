import sqlite3


def get_journal_mode(conn: sqlite3.Connection) -> str:
    cursor = conn.execute("PRAGMA journal_mode;")
    row = cursor.fetchone()
    return str(row[0]).upper() if row else "DELETE"
