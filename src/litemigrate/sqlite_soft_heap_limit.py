import sqlite3


class SqliteSoftHeapLimit:
    @staticmethod
    def set_limit_bytes(conn: sqlite3.Connection, limit_bytes: int) -> int:
        safe_limit = max(0, limit_bytes)
        conn.execute(f"PRAGMA soft_heap_limit = {safe_limit};")
        cur = conn.execute("PRAGMA soft_heap_limit;")
        row = cur.fetchone()
        return row[0] if row else safe_limit
