import sqlite3

class PragmaCaseSensitiveLike:
    @staticmethod
    def set_status(conn: sqlite3.Connection, enabled: bool):
        val = 1 if enabled else 0
        conn.execute(f"PRAGMA case_sensitive_like = {val}")
