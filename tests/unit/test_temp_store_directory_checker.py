import sqlite3

from litemigrate.temp_store_directory_checker import TempStoreDirectoryChecker


def test_temp_directory_checker():
    conn = sqlite3.connect(":memory:")
    dir_path = TempStoreDirectoryChecker.get_temp_directory(conn)
    assert isinstance(dir_path, str)
