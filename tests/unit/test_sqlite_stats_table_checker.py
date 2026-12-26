import sqlite3

from litemigrate.sqlite_stats_table_checker import SqliteStatsTableChecker


def test_stats_checker():
    conn = sqlite3.connect(":memory:")
    conn.execute("ANALYZE;")
    tables = SqliteStatsTableChecker.available_stat_tables(conn)
    assert isinstance(tables, list)
    conn.close()
