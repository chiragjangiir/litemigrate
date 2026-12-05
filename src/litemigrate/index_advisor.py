from typing import Sequence


def suggest_index_name(table_name: str, columns: Sequence[str]) -> str:
    col_part = "_".join(columns)
    return f"idx_{table_name}_{col_part}"
