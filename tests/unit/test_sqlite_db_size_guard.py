import sqlite3

from litemigrate.sqlite_db_size_guard import SqliteDbSizeGuard


def test_db_size_guard():
    conn = sqlite3.connect(":memory:")
    size = SqliteDbSizeGuard.get_estimated_bytes(conn)
    assert size >= 0
    conn.close()
