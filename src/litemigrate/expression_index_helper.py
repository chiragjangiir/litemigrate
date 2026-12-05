def build_expression_index_sql(index_name: str, table_name: str, expression: str) -> str:
    return f"CREATE INDEX {index_name} ON {table_name} ({expression});"
