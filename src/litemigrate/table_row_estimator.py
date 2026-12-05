import sqlite3


def estimate_table_rows(conn: sqlite3.Connection, table_name: str) -> int:
    try:
        cursor = conn.execute(f"SELECT max(_rowid_) FROM {table_name};")
        row = cursor.fetchone()
        return int(row[0]) if row and row[0] is not None else 0
    except Exception:
        cursor = conn.execute(f"SELECT count(*) FROM {table_name};")
        return int(cursor.fetchone()[0])
