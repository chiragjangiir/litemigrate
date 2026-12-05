import sqlite3


def register_case_insensitive_collation(
    conn: sqlite3.Connection, name: str = "NOCASE_EXT"
) -> bool:
    def comp(a: str, b: str) -> int:
        return (a.lower() > b.lower()) - (a.lower() < b.lower())

    conn.create_collation(name, comp)
    return True
