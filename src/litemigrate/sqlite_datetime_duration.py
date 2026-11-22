class SqliteDatetimeDuration:
    @staticmethod
    def format_duration(seconds: float) -> str:
        if seconds < 0:
            return "0s"
        if seconds < 1.0:
            return f"{seconds * 1000:.0f}ms"
        if seconds < 60.0:
            return f"{seconds:.2f}s"
        mins = int(seconds // 60)
        rem = seconds % 60
        return f"{mins}m {rem:.1f}s"
