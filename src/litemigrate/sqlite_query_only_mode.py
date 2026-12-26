import sqlite3


class SqliteQueryOnlyMode:
    @staticmethod
    def set_query_only(conn: sqlite3.Connection, enabled: bool = True) -> bool:
        mode = "ON" if enabled else "OFF"
        conn.execute(f"PRAGMA query_only = {mode};")
        cur = conn.execute("PRAGMA query_only;")
        row = cur.fetchone()
        return bool(row[0]) if row else enabled
