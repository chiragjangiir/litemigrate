from litemigrate.sqlite_migration_rollback_generator import SqliteMigrationRollbackGenerator


def test_rollback_generator():
    assert SqliteMigrationRollbackGenerator.invert_create_table("users") == 'DROP TABLE IF EXISTS "users";'
    assert SqliteMigrationRollbackGenerator.invert_create_index("idx_email") == 'DROP INDEX IF EXISTS "idx_email";'
    assert SqliteMigrationRollbackGenerator.invert_create_view("v_summary") == 'DROP VIEW IF EXISTS "v_summary";'
