import sqlite3

from litemigrate.sqlite_busy_timeout_setter import SqliteBusyTimeoutSetter


def test_busy_timeout_setter():
    conn = sqlite3.connect(":memory:")
    val = SqliteBusyTimeoutSetter.set_timeout_ms(conn, 3500)
    assert val == 3500
    conn.close()
