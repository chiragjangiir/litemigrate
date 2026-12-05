from litemigrate.sqlite_datetime_duration import SqliteDatetimeDuration


def test_datetime_duration():
    assert SqliteDatetimeDuration.format_duration(0.05) == "50ms"
    assert SqliteDatetimeDuration.format_duration(12.5) == "12.50s"
    assert SqliteDatetimeDuration.format_duration(65.0) == "1m 5.0s"
