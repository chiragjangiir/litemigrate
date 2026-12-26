import re


class MigrationFilenameSanitizer:
    @staticmethod
    def format_migration_name(version: int, description: str) -> str:
        clean = re.sub(r"[^a-zA-Z0-9_]+", "_", description).strip("_").lower()
        return f"V{version:04d}__{clean}.sql"
