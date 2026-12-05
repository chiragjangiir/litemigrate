import sqlite3

from litemigrate.sqlite_collation_needed_handler import SqliteCollationNeededHandler


def test_collation_needed():
    conn = sqlite3.connect(":memory:")
    SqliteCollationNeededHandler.register_case_insensitive_collation(conn, "CUSTOM_NOCASE")
    conn.execute("CREATE TABLE t (val TEXT COLLATE CUSTOM_NOCASE);")
    conn.execute("INSERT INTO t VALUES ('Hello');")
    cur = conn.execute("SELECT * FROM t WHERE val = 'hello';")
    assert cur.fetchone() is not None
    conn.close()
