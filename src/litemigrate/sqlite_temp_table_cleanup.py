import sqlite3
from typing import List


class SqliteTempTableCleanup:
    @staticmethod
    def cleanup_temp_tables(conn: sqlite3.Connection, prefix: str = "tmp_") -> List[str]:
        cur = conn.execute("SELECT name FROM sqlite_temp_master WHERE type='table';")
        dropped = []
        for row in cur.fetchall():
            name = row[0]
            if name.startswith(prefix):
                conn.execute(f'DROP TABLE temp."{name}";')
                dropped.append(name)
        return dropped
