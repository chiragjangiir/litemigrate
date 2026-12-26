import sqlite3

from litemigrate.sqlite_auto_vacuum_mode import SqliteAutoVacuumMode


def test_auto_vacuum():
    conn = sqlite3.connect(":memory:")
    mode = SqliteAutoVacuumMode.get_auto_vacuum(conn)
    assert mode in (0, 1, 2)
    conn.close()
