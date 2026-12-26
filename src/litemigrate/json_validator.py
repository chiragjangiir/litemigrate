import sqlite3


def is_json_valid_supported(conn: sqlite3.Connection) -> bool:
    try:
        cursor = conn.execute("SELECT json_valid('{}');")
        row = cursor.fetchone()
        return bool(row and row[0] == 1)
    except Exception:
        return False
