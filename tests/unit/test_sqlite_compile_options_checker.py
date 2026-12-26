import sqlite3

from litemigrate.sqlite_compile_options_checker import SqliteCompileOptionsChecker


def test_compile_options():
    conn = sqlite3.connect(":memory:")
    opts = SqliteCompileOptionsChecker.get_compile_options(conn)
    assert isinstance(opts, set)
    assert isinstance(SqliteCompileOptionsChecker.has_option(conn, "ENABLE_FTS5"), bool)
    conn.close()
