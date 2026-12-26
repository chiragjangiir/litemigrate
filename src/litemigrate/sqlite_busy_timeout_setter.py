import sqlite3


class SqliteBusyTimeoutSetter:
    @staticmethod
    def set_timeout_ms(conn: sqlite3.Connection, timeout_ms: int = 5000) -> int:
        if timeout_ms < 0:
            timeout_ms = 0
        conn.execute(f"PRAGMA busy_timeout = {timeout_ms};")
        cur = conn.execute("PRAGMA busy_timeout;")
        row = cur.fetchone()
        return row[0] if row else timeout_ms
