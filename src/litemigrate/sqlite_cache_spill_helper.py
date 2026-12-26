import sqlite3


class SqliteCacheSpillHelper:
    @staticmethod
    def set_cache_spill(conn: sqlite3.Connection, pages: int) -> int:
        conn.execute(f"PRAGMA cache_spill = {pages};")
        cur = conn.execute("PRAGMA cache_spill;")
        row = cur.fetchone()
        return row[0] if row else pages
