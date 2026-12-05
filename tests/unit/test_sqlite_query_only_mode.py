import sqlite3

from litemigrate.sqlite_query_only_mode import SqliteQueryOnlyMode


def test_query_only_mode():
    conn = sqlite3.connect(":memory:")
    assert SqliteQueryOnlyMode.set_query_only(conn, True) is True
    assert SqliteQueryOnlyMode.set_query_only(conn, False) is False
    conn.close()
