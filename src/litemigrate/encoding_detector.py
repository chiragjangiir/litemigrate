import sqlite3


def get_database_encoding(conn: sqlite3.Connection) -> str:
    cursor = conn.execute("PRAGMA encoding;")
    row = cursor.fetchone()
    return str(row[0]) if row else "UTF-8"
