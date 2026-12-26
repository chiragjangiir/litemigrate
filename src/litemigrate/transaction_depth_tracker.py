class TransactionTracker:
    def __init__(self) -> None:
        self.depth = 0

    def begin(self) -> str:
        self.depth += 1
        return f"sp_{self.depth}"

    def commit(self) -> None:
        if self.depth > 0:
            self.depth -= 1

    def rollback(self) -> None:
        if self.depth > 0:
            self.depth -= 1
