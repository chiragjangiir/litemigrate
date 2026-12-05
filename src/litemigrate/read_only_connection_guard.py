import sqlite3
from pathlib import Path
from typing import Union


def open_read_only_connection(db_path: Union[str, Path]) -> sqlite3.Connection:
    uri = f"file:{db_path}?mode=ro"
    return sqlite3.connect(uri, uri=True)
