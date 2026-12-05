import sqlite3


class SqliteAutoVacuumMode:
    NONE = 0
    FULL = 1
    INCREMENTAL = 2

    @staticmethod
    def get_auto_vacuum(conn: sqlite3.Connection) -> int:
        cur = conn.execute("PRAGMA auto_vacuum;")
        row = cur.fetchone()
        return row[0] if row else 0
