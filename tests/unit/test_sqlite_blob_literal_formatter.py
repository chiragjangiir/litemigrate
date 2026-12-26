from litemigrate.sqlite_blob_literal_formatter import SqliteBlobLiteralFormatter


def test_blob_formatter():
    assert SqliteBlobLiteralFormatter.to_hex_literal(b'') == "X''"
    assert SqliteBlobLiteralFormatter.to_hex_literal(b'abc') == "X'616263'"
