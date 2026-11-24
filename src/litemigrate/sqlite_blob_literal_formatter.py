class SqliteBlobLiteralFormatter:
    @staticmethod
    def to_hex_literal(data: bytes) -> str:
        if not data:
            return "X''"
        return f"X'{data.hex().upper()}'"
