import sqlite3

from litemigrate.sqlite_recursive_trigger_guard import SqliteRecursiveTriggerGuard


def test_recursive_triggers():
    conn = sqlite3.connect(":memory:")
    assert SqliteRecursiveTriggerGuard.enable_recursive_triggers(conn, True) is True
    assert SqliteRecursiveTriggerGuard.enable_recursive_triggers(conn, False) is False
    conn.close()
