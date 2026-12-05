import sqlite3
from typing import List


class SqliteTransactionSavepointStack:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn
        self.stack: List[str] = []

    def push(self, name: str) -> None:
        self.conn.execute(f"SAVEPOINT {name}")
        self.stack.append(name)

    def pop_commit(self) -> None:
        if not self.stack:
            return
        name = self.stack.pop()
        self.conn.execute(f"RELEASE SAVEPOINT {name}")

    def pop_rollback(self) -> None:
        if not self.stack:
            return
        name = self.stack.pop()
        self.conn.execute(f"ROLLBACK TO SAVEPOINT {name}")
        self.conn.execute(f"RELEASE SAVEPOINT {name}")
