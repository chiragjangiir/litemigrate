import sqlite3


class TempStoreDirectoryChecker:
    @staticmethod
    def get_temp_directory(conn: sqlite3.Connection) -> str:
        val = conn.execute("PRAGMA temp_store_directory").fetchone()
        return val[0] if val and val[0] else ""
