import sqlite3

from litemigrate.pragma_defer_foreign_keys import PragmaDeferForeignKeys


def test_defer_foreign_keys():
    conn = sqlite3.connect(":memory:")
    with PragmaDeferForeignKeys.deferred(conn):
        assert conn.execute("PRAGMA defer_foreign_keys").fetchone()[0] == 1
    assert conn.execute("PRAGMA defer_foreign_keys").fetchone()[0] == 0
