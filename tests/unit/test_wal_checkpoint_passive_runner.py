import sqlite3

from litemigrate.wal_checkpoint_passive_runner import WalCheckpointPassiveRunner


def test_passive_checkpoint():
    conn = sqlite3.connect(":memory:")
    res = WalCheckpointPassiveRunner.run_passive(conn)
    assert len(res) == 3
