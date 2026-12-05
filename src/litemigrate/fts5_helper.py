from typing import Sequence


def generate_fts5_ddl(table_name: str, columns: Sequence[str]) -> str:
    cols = ", ".join(columns)
    return f"CREATE VIRTUAL TABLE {table_name} USING fts5({cols});"
