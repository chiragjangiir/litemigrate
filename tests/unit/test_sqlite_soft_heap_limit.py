import sqlite3

from litemigrate.sqlite_soft_heap_limit import SqliteSoftHeapLimit


def test_soft_heap_limit():
    conn = sqlite3.connect(":memory:")
    val = SqliteSoftHeapLimit.set_limit_bytes(conn, 1024 * 1024 * 64)
    assert val >= 0
    conn.close()
