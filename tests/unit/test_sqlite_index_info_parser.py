import sqlite3

from litemigrate.sqlite_index_info_parser import SqliteIndexInfoParser


def test_index_info_parser():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE orders (id INT, tenant_id INT, created_at TEXT);")
    conn.execute("CREATE INDEX idx_orders_tenant_date ON orders(tenant_id, created_at);")
    cols = SqliteIndexInfoParser.get_indexed_columns(conn, "idx_orders_tenant_date")
    assert cols == ["tenant_id", "created_at"]
    conn.close()
