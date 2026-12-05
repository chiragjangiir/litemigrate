import sqlite3
from typing import Dict, List


class SqliteForeignKeyActionParser:
    @staticmethod
    def get_fk_actions(conn: sqlite3.Connection, table_name: str) -> List[Dict[str, str]]:
        cur = conn.execute(f'PRAGMA foreign_key_list("{table_name}");')
        actions = []
        for row in cur.fetchall():
            actions.append({
                "from": row[3],
                "to_table": row[2],
                "to_column": row[4],
                "on_update": row[5].upper(),
                "on_delete": row[6].upper()
            })
        return actions
