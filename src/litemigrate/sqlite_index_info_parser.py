import sqlite3
from typing import List


class SqliteIndexInfoParser:
    @staticmethod
    def get_indexed_columns(conn: sqlite3.Connection, index_name: str) -> List[str]:
        cur = conn.execute(f'PRAGMA index_info("{index_name}");')
        rows = sorted(cur.fetchall(), key=lambda r: r[0])
        return [r[2] for r in rows]
