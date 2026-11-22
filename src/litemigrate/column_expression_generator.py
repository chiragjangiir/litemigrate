class ColumnExpressionGenerator:
    @staticmethod
    def generate_generated_column_ddl(col_name: str, col_type: str, expr: str, stored: bool = False) -> str:
        mode = "STORED" if stored else "VIRTUAL"
        return f'"{col_name}" {col_type} GENERATED ALWAYS AS ({expr}) {mode}'
