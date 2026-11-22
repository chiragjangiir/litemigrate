import sqlite3

class SchemaVersionReaderGuard:
    @staticmethod
    def get_version(conn: sqlite3.Connection) -> int:
        return conn.execute("PRAGMA user_version").fetchone()[0]

    @staticmethod
    def set_version(conn: sqlite3.Connection, version: int):
        conn.execute(f"PRAGMA user_version = {version}")
