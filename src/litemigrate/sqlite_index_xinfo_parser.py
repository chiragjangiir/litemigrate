import sqlite3
from typing import Dict, List


class SqliteIndexXinfoParser:
    @staticmethod
    def get_index_details(conn: sqlite3.Connection, index_name: str) -> List[Dict[str, object]]:
        cur = conn.execute(f'PRAGMA index_xinfo("{index_name}");')
        details = []
        for row in cur.fetchall():
            details.append({
                "seqno": row[0],
                "cid": row[1],
                "name": row[2],
                "desc": bool(row[3]),
                "coll": row[4],
                "key": bool(row[5])
            })
        return details
