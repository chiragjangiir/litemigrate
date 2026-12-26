import sqlite3


class SqliteDbSizeGuard:
    @staticmethod
    def get_estimated_bytes(conn: sqlite3.Connection) -> int:
        cur_pages = conn.execute("PRAGMA page_count;")
        page_count = int(cur_pages.fetchone()[0])
        cur_size = conn.execute("PRAGMA page_size;")
        page_size = int(cur_size.fetchone()[0])
        return page_count * page_size
