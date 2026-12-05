from litemigrate.sqlite_error_classifier import SqliteErrorClassifier


def test_error_classifier():
    assert SqliteErrorClassifier.classify("database is locked") == "DATABASE_LOCKED"
    assert SqliteErrorClassifier.classify("UNIQUE constraint failed: t.id") == "CONSTRAINT_VIOLATION"
    assert SqliteErrorClassifier.classify("database disk image is malformed") == "GENERIC_ERROR"
