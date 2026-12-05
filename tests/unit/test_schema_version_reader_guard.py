import sqlite3

from litemigrate.schema_version_reader_guard import SchemaVersionReaderGuard


def test_version_reader():
    conn = sqlite3.connect(":memory:")
    assert SchemaVersionReaderGuard.get_version(conn) == 0
    SchemaVersionReaderGuard.set_version(conn, 42)
    assert SchemaVersionReaderGuard.get_version(conn) == 42
