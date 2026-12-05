import sqlite3


class SqliteCollationNeededHandler:
    @staticmethod
    def register_case_insensitive_collation(conn: sqlite3.Connection, collation_name: str = "NOCASE_EXT") -> None:
        def nocase_cmp(a: str, b: str) -> int:
            sa = (a or "").lower()
            sb = (b or "").lower()
            if sa < sb:
                return -1
            if sa > sb:
                return 1
            return 0
        conn.create_collation(collation_name, nocase_cmp)
