import sqlite3


def configure_temp_store_memory(conn: sqlite3.Connection) -> int:
    conn.execute("PRAGMA temp_store = MEMORY;")
    cursor = conn.execute("PRAGMA temp_store;")
    row = cursor.fetchone()
    return int(row[0]) if row else 2
