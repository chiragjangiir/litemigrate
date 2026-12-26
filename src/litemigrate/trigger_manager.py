import sqlite3
from typing import Dict, List


def list_triggers(conn: sqlite3.Connection) -> List[Dict[str, str]]:
    cursor = conn.execute("SELECT name, tbl_name, sql FROM sqlite_master WHERE type='trigger' ORDER BY name;")
    return [{"name": row[0], "table": row[1], "sql": row[2]} for row in cursor.fetchall()]
