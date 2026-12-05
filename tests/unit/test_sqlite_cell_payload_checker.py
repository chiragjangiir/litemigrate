from litemigrate.sqlite_cell_payload_checker import SqliteCellPayloadChecker


def test_overflow_checker():
    assert SqliteCellPayloadChecker.will_overflow_page(100, 4096) is False
    assert SqliteCellPayloadChecker.will_overflow_page(5000, 4096) is True
