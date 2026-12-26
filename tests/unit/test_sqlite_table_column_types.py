import sqlite3

from litemigrate.sqlite_table_column_types import SqliteTableColumnTypes


def test_table_column_types():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT, active BOOLEAN);")
    types = SqliteTableColumnTypes.get_column_types(conn, "users")
    assert types["id"] == "INTEGER"
    assert types["email"] == "TEXT"
    assert types["active"] == "BOOLEAN"
    conn.close()
