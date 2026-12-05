import sqlite3

from litemigrate.sqlite_primary_key_order import SqlitePrimaryKeyOrder


def test_pk_order():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE composite (a INT, b TEXT, c REAL, PRIMARY KEY (b, a));")
    pks = SqlitePrimaryKeyOrder.get_pk_columns(conn, "composite")
    assert pks == ["b", "a"]
    conn.close()
