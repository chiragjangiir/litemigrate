from typing import Sequence


def build_partial_index_sql(
    index_name: str, table_name: str, columns: Sequence[str], where_clause: str
) -> str:
    cols = ", ".join(columns)
    return f"CREATE INDEX {index_name} ON {table_name} ({cols}) WHERE {where_clause};"
