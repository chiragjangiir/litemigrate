import sqlite3
from typing import Dict, List


class ForeignKeyColumnMapper:
    @staticmethod
    def get_foreign_keys(conn: sqlite3.Connection, table_name: str) -> List[Dict[str, str]]:
        cur = conn.cursor()
        rows = cur.execute(f'PRAGMA foreign_key_list("{table_name}")').fetchall()
        result = []
        for r in rows:
            result.append({
                "id": r[0],
                "table": r[2],
                "from": r[3],
                "to": r[4],
                "on_update": r[5],
                "on_delete": r[6]
            })
        return result
