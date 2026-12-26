import sqlite3
from typing import List


class InMemoryCloneVerifier:
    @staticmethod
    def verify_tables_match(conn_src: sqlite3.Connection, conn_dest: sqlite3.Connection, tables: List[str]) -> bool:
        for tbl in tables:
            c1 = conn_src.execute(f'SELECT COUNT(*) FROM "{tbl}"').fetchone()[0]
            c2 = conn_dest.execute(f'SELECT COUNT(*) FROM "{tbl}"').fetchone()[0]
            if c1 != c2:
                return False
        return True
