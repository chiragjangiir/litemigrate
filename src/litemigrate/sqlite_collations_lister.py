import sqlite3
from typing import List


def get_available_collations(conn: sqlite3.Connection) -> List[str]:
    cursor = conn.execute("PRAGMA collation_list;")
    return [str(row[1]) for row in cursor.fetchall()]
