class DatabasePageUsageEstimator:
    @staticmethod
    def estimate_pages_needed(row_count: int, avg_row_bytes: int, page_size: int = 4096) -> int:
        if row_count <= 0 or avg_row_bytes <= 0 or page_size <= 0:
            return 0
        usable_bytes = page_size - 64
        rows_per_page = max(1, usable_bytes // avg_row_bytes)
        return (row_count + rows_per_page - 1) // rows_per_page
