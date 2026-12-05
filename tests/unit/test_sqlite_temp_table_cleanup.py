import sqlite3

from litemigrate.sqlite_temp_table_cleanup import SqliteTempTableCleanup


def test_temp_cleanup():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TEMP TABLE tmp_mig_1 (id INT);")
    conn.execute("CREATE TEMP TABLE keep_tbl (id INT);")
    dropped = SqliteTempTableCleanup.cleanup_temp_tables(conn, "tmp_")
    assert "tmp_mig_1" in dropped
    conn.close()
