import sqlite3
from contextlib import contextmanager

class PragmaDeferForeignKeys:
    @staticmethod
    @contextmanager
    def deferred(conn: sqlite3.Connection):
        conn.execute("PRAGMA defer_foreign_keys = ON")
        try:
            yield
        finally:
            conn.execute("PRAGMA defer_foreign_keys = OFF")
