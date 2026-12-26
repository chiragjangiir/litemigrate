import sqlite3

from litemigrate.sqlite_foreign_key_action_parser import SqliteForeignKeyActionParser


def test_fk_actions():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE parent (id INT PRIMARY KEY);")
    conn.execute("CREATE TABLE child (pid INT, FOREIGN KEY(pid) REFERENCES parent(id) ON DELETE CASCADE);")
    fks = SqliteForeignKeyActionParser.get_fk_actions(conn, "child")
    assert len(fks) == 1
    assert fks[0]["on_delete"] == "CASCADE"
    conn.close()
