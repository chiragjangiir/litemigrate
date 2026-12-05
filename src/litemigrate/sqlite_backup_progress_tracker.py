class SqliteBackupProgressTracker:
    def __init__(self) -> None:
        self.remaining_pages = -1
        self.total_pages = -1

    def progress_callback(self, status: int, remaining: int, total: int) -> None:
        self.remaining_pages = remaining
        self.total_pages = total

    @property
    def percentage(self) -> float:
        if self.total_pages <= 0:
            return 0.0
        completed = self.total_pages - self.remaining_pages
        return (completed / self.total_pages) * 100.0
