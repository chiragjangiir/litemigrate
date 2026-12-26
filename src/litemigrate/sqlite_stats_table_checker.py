import sqlite3
from typing import List


class SqliteStatsTableChecker:
    @staticmethod
    def available_stat_tables(conn: sqlite3.Connection) -> List[str]:
        cur = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'sqlite_stat%';")
        return sorted([row[0] for row in cur.fetchall()])
