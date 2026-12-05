import sqlite3


def configure_busy_timeout(conn: sqlite3.Connection, timeout_ms: int = 5000) -> int:
    timeout = max(0, int(timeout_ms))
    conn.execute(f"PRAGMA busy_timeout = {timeout};")
    cursor = conn.execute("PRAGMA busy_timeout;")
    row = cursor.fetchone()
    return int(row[0]) if row else timeout
