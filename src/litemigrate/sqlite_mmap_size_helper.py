import sqlite3


class SqliteMmapSizeHelper:
    @staticmethod
    def set_mmap_size(conn: sqlite3.Connection, size_bytes: int) -> int:
        safe_size = max(0, size_bytes)
        conn.execute(f"PRAGMA mmap_size = {safe_size};")
        cur = conn.execute("PRAGMA mmap_size;")
        row = cur.fetchone()
        return row[0] if row else safe_size
