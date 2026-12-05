import sqlite3
from typing import Dict


class IndexUniquenessChecker:
    @staticmethod
    def get_indices(conn: sqlite3.Connection, table_name: str) -> Dict[str, bool]:
        cur = conn.cursor()
        rows = cur.execute(f'PRAGMA index_list("{table_name}")').fetchall()
        result = {}
        for r in rows:
            name = r[1]
            unique = bool(r[2])
            result[name] = unique
        return result
