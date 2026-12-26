from litemigrate.sql_identifier_cleaner import SqlIdentifierCleaner


def test_cleaner():
    assert SqlIdentifierCleaner.clean('"users"') == "users"
    assert SqlIdentifierCleaner.clean('`table`') == "table"
    assert SqlIdentifierCleaner.clean('[col]') == "col"
    assert SqlIdentifierCleaner.clean('plain') == "plain"
