class SqliteErrorClassifier:
    @staticmethod
    def classify(error_msg: str) -> str:
        if not error_msg:
            return "UNKNOWN"
        msg = error_msg.lower()
        if "locked" in msg:
            return "DATABASE_LOCKED"
        if "busy" in msg:
            return "DATABASE_BUSY"
        if "corrupt" in msg:
            return "DATABASE_CORRUPT"
        if "constraint" in msg:
            return "CONSTRAINT_VIOLATION"
        if "no such table" in msg or "no such column" in msg:
            return "SCHEMA_ERROR"
        return "GENERIC_ERROR"
