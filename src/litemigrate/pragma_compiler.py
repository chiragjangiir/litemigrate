from typing import List


def get_recommended_pragmas() -> List[str]:
    return [
        "PRAGMA journal_mode = WAL;",
        "PRAGMA synchronous = NORMAL;",
        "PRAGMA foreign_keys = ON;",
        "PRAGMA temp_store = MEMORY;",
        "PRAGMA busy_timeout = 5000;",
    ]
