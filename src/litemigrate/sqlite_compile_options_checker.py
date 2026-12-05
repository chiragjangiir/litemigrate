import sqlite3
from typing import Set


class SqliteCompileOptionsChecker:
    @staticmethod
    def get_compile_options(conn: sqlite3.Connection) -> Set[str]:
        cur = conn.execute("PRAGMA compile_options;")
        return {row[0].upper() for row in cur.fetchall()}

    @staticmethod
    def has_option(conn: sqlite3.Connection, option_name: str) -> bool:
        opts = SqliteCompileOptionsChecker.get_compile_options(conn)
        return option_name.upper() in opts
