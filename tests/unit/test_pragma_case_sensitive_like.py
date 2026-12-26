import sqlite3

from litemigrate.pragma_case_sensitive_like import PragmaCaseSensitiveLike


def test_case_sensitive_like():
    conn = sqlite3.connect(":memory:")
    PragmaCaseSensitiveLike.set_status(conn, True)
    assert conn.execute("SELECT 'a' LIKE 'A'").fetchone()[0] == 0
    PragmaCaseSensitiveLike.set_status(conn, False)
    assert conn.execute("SELECT 'a' LIKE 'A'").fetchone()[0] == 1
