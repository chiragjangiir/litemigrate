import sqlite3

from litemigrate.sqlite_secure_delete_helper import SqliteSecureDeleteHelper


def test_secure_delete():
    conn = sqlite3.connect(":memory:")
    assert SqliteSecureDeleteHelper.set_secure_delete(conn, True) is True
    assert SqliteSecureDeleteHelper.set_secure_delete(conn, False) is False
    conn.close()
