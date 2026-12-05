from litemigrate.database_page_usage_estimator import DatabasePageUsageEstimator


def test_page_estimator():
    pages = DatabasePageUsageEstimator.estimate_pages_needed(1000, 100, 4096)
    assert pages > 0
    assert pages <= 100
