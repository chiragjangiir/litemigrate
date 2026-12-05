import sqlite3

from litemigrate.index_uniqueness_checker import IndexUniquenessChecker


def test_index_uniqueness():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE t (id INT, email TEXT UNIQUE)")
    indices = IndexUniquenessChecker.get_indices(conn, "t")
    assert len(indices) == 1
    assert list(indices.values())[0] is True
