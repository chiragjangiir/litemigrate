import sqlite3

from litemigrate.in_memory_clone_verifier import InMemoryCloneVerifier


def test_clone_verifier():
    c1 = sqlite3.connect(":memory:")
    c2 = sqlite3.connect(":memory:")
    c1.execute("CREATE TABLE t (x INT)")
    c2.execute("CREATE TABLE t (x INT)")
    c1.execute("INSERT INTO t VALUES (1), (2)")
    c2.execute("INSERT INTO t VALUES (1), (2)")
    assert InMemoryCloneVerifier.verify_tables_match(c1, c2, ["t"]) is True
