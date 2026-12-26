from litemigrate.migration_filename_sanitizer import MigrationFilenameSanitizer


def test_migration_name_formatter():
    name = MigrationFilenameSanitizer.format_migration_name(1, "Create Users Table!")
    assert name == "V0001__create_users_table.sql"
