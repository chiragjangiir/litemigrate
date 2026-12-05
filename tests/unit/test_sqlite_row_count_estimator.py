import sqlite3

from litemigrate.sqlite_row_count_estimator import SqliteRowCountEstimator


def test_row_count_estimator():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE items (id INT);")
    conn.execute("INSERT INTO items VALUES (1), (2), (3);")
    assert SqliteRowCountEstimator.fast_count_estimate(conn, "items") == 3
    conn.close()
