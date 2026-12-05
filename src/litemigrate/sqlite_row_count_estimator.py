import sqlite3


class SqliteRowCountEstimator:
    @staticmethod
    def fast_count_estimate(conn: sqlite3.Connection, table_name: str) -> int:
        cur = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='sqlite_stat1';")
        if cur.fetchone():
            stat_cur = conn.execute(f"SELECT stat FROM sqlite_stat1 WHERE tbl='{table_name}' AND idx IS NULL;")
            stat_row = stat_cur.fetchone()
            if stat_row:
                parts = stat_row[0].split()
                if parts and parts[0].isdigit():
                    return int(parts[0])
        cnt_cur = conn.execute(f'SELECT count(*) FROM "{table_name}";')
        return int(cnt_cur.fetchone()[0])
