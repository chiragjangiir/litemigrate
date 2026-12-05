import sqlite3


class SqliteRecursiveTriggerGuard:
    @staticmethod
    def enable_recursive_triggers(conn: sqlite3.Connection, enable: bool = True) -> bool:
        mode = "ON" if enable else "OFF"
        conn.execute(f"PRAGMA recursive_triggers = {mode};")
        cur = conn.execute("PRAGMA recursive_triggers;")
        row = cur.fetchone()
        return bool(row[0]) if row else enable
