import sqlite3

from litemigrate.sqlite_encoding_reader import SqliteEncodingReader


def test_encoding_reader():
    conn = sqlite3.connect(":memory:")
    enc = SqliteEncodingReader.get_encoding(conn)
    assert enc.upper().startswith("UTF-")
