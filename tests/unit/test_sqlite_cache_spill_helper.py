import sqlite3

from litemigrate.sqlite_cache_spill_helper import SqliteCacheSpillHelper


def test_cache_spill():
    conn = sqlite3.connect(":memory:")
    val = SqliteCacheSpillHelper.set_cache_spill(conn, 500)
    assert val == 500
    conn.close()
