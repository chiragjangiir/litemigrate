import sqlite3
from typing import Iterator


def read_blob_chunked(
    conn: sqlite3.Connection,
    table_name: str,
    column_name: str,
    rowid: int,
    chunk_size: int = 4096,
) -> Iterator[bytes]:
    cursor = conn.execute(f"SELECT {column_name} FROM {table_name} WHERE rowid = ?;", (rowid,))
    row = cursor.fetchone()
    if not row or not row[0]:
        return
    data: bytes = row[0]
    for i in range(0, len(data), chunk_size):
        yield data[i:i + chunk_size]
