import re


def count_query_placeholders(sql: str) -> int:
    clean = re.sub(r"'[^']*'", "", sql)
    return clean.count("?")
