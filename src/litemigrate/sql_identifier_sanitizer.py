def quote_identifier(identifier: str) -> str:
    if not identifier:
        raise ValueError("Identifier cannot be empty")
    escaped = identifier.replace('"', '""')
    return f'"{escaped}"'
