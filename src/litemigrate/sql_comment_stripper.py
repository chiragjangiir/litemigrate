import re


def strip_sql_comments(sql: str) -> str:
    clean = re.sub(r"--[^\n]*", "", sql)
    clean = re.sub(r"/\*.*?\*/", "", clean, flags=re.DOTALL)
    return clean.strip()
