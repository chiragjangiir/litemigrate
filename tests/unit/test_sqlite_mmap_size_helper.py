import sqlite3

from litemigrate.sqlite_mmap_size_helper import SqliteMmapSizeHelper


def test_mmap_size():
    conn = sqlite3.connect(":memory:")
    size = SqliteMmapSizeHelper.set_mmap_size(conn, 1024 * 1024 * 16)
    assert size >= 0
    conn.close()
