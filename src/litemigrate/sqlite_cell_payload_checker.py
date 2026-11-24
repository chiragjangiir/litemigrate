class SqliteCellPayloadChecker:
    @staticmethod
    def will_overflow_page(payload_bytes: int, page_size: int = 4096) -> bool:
        max_local = (page_size - 12) * 64 // 255 - 23
        return payload_bytes > max_local
