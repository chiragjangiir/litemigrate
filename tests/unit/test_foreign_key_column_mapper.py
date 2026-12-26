import sqlite3

from litemigrate.foreign_key_column_mapper import ForeignKeyColumnMapper


def test_foreign_key_column_mapper():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE parent (id INT PRIMARY KEY)")
    conn.execute("CREATE TABLE child (id INT, p_id INT REFERENCES parent(id) ON DELETE CASCADE)")
    fks = ForeignKeyColumnMapper.get_foreign_keys(conn, "child")
    assert len(fks) == 1
    assert fks[0]["table"] == "parent"
    assert fks[0]["on_delete"] == "CASCADE"
