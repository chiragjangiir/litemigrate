import sqlite3


class SqliteSecureDeleteHelper:
    @staticmethod
    def set_secure_delete(conn: sqlite3.Connection, enabled: bool = True) -> bool:
        mode = "ON" if enabled else "OFF"
        conn.execute(f"PRAGMA secure_delete = {mode};")
        cur = conn.execute("PRAGMA secure_delete;")
        row = cur.fetchone()
        return bool(row[0]) if row else enabled
