import sqlite3

from litemigrate.sqlite_index_xinfo_parser import SqliteIndexXinfoParser


def test_index_xinfo():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE audit (id INT, ts TEXT);")
    conn.execute("CREATE INDEX idx_audit_desc ON audit(ts DESC);")
    details = SqliteIndexXinfoParser.get_index_details(conn, "idx_audit_desc")
    assert len(details) > 0
    assert details[0]["desc"] is True
    conn.close()
