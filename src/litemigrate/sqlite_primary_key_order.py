import sqlite3
from typing import List


class SqlitePrimaryKeyOrder:
    @staticmethod
    def get_pk_columns(conn: sqlite3.Connection, table_name: str) -> List[str]:
        cur = conn.execute(f'PRAGMA table_info("{table_name}");')
        pks = [(row[1], row[5]) for row in cur.fetchall() if row[5] > 0]
        pks.sort(key=lambda x: x[1])
        return [col[0] for col in pks]
