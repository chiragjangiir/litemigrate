class SqliteMigrationRollbackGenerator:
    @staticmethod
    def invert_create_table(table_name: str) -> str:
        return f'DROP TABLE IF EXISTS "{table_name}";'

    @staticmethod
    def invert_create_index(index_name: str) -> str:
        return f'DROP INDEX IF EXISTS "{index_name}";'

    @staticmethod
    def invert_create_view(view_name: str) -> str:
        return f'DROP VIEW IF EXISTS "{view_name}";'
