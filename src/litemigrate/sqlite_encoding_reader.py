import sqlite3


class SqliteEncodingReader:
    @staticmethod
    def get_encoding(conn: sqlite3.Connection) -> str:
        return str(conn.execute("PRAGMA encoding").fetchone()[0])
