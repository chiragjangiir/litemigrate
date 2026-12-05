import sqlite3
from typing import Dict


def get_wal_checkpoint_status(conn: sqlite3.Connection) -> Dict[str, int]:
    try:
        cursor = conn.execute("PRAGMA wal_checkpoint(PASSIVE);")
        row = cursor.fetchone()
        return {"busy": int(row[0]), "log": int(row[1]), "checkpointed": int(row[2])}
    except Exception:
        return {"busy": 0, "log": 0, "checkpointed": 0}
