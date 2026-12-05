import sqlite3
from typing import Tuple


class WalCheckpointPassiveRunner:
    @staticmethod
    def run_passive(conn: sqlite3.Connection) -> Tuple[int, int, int]:
        cur = conn.cursor()
        res = cur.execute("PRAGMA wal_checkpoint(PASSIVE)").fetchone()
        return res[0], res[1], res[2]
