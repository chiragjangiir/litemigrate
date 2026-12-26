import sqlite3
from typing import Dict


class SqliteTableColumnTypes:
    @staticmethod
    def get_column_types(conn: sqlite3.Connection, table_name: str) -> Dict[str, str]:
        cursor = conn.execute(f'PRAGMA table_info("{table_name}");')
        return {row[1]: (row[2] or "BLOB").upper() for row in cursor.fetchall()}
