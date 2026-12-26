"""Unit tests for Migration ImpactSummary aggregation."""

from __future__ import annotations

import unittest
from pathlib import Path

from litemigrate.impact_summary import ImpactSummary, summarize_impact
from litemigrate.models import AuditReport, TableSnapshot, ValidationVerdict


def _snap(name: str, cols: tuple[str, ...], rows: int, sha: str) -> TableSnapshot:
    return TableSnapshot(name=name, row_count=rows, column_names=cols, content_sha256=sha)


def _report(
    before: dict[str, TableSnapshot],
    after: dict[str, TableSnapshot],
    mutated: tuple[str, ...] = (),
) -> AuditReport:
    return AuditReport(
        verdict=ValidationVerdict.PASSED,
        details=(),
        original_db_path=Path("app.db"),
        original_db_sha256_before="a" * 64,
        original_db_sha256_after="a" * 64,
        original_db_untouched=True,
        promoted_to_source=False,
        backup_path=None,
        clone_result=None,
        tables_before=before,
        tables_after=after,
        dropped_tables=(),
        mutated_tables=mutated,
        row_loss_tables=(),
        dropped_schema_objects=(),
        foreign_key_violations=(),
        integrity_check_passed=True,
        integrity_errors=(),
        migration_duration_ms=1.5,
        audit_duration_ms=2.5,
        total_elapsed_ms=4.0,
    )


class TestImpactSummary(unittest.TestCase):
    def test_summarize_mixed_table_and_column_changes(self) -> None:
        report = _report(
            before={
                "users": _snap("users", ("id", "name"), 100, "1" * 64),
                "temp_old": _snap("temp_old", ("id",), 20, "2" * 64),
                "settings": _snap("settings", ("k", "v"), 5, "3" * 64),
            },
            after={
                "users": _snap("users", ("id", "name", "role"), 100, "4" * 64),
                "audit_log": _snap("audit_log", ("id", "msg"), 10, "5" * 64),
                "settings": _snap("settings", ("k", "v"), 5, "3" * 64),
            },
            mutated=("users",),
        )
        summary = summarize_impact(report)
        self.assertIsInstance(summary, ImpactSummary)
        self.assertEqual(summary.tables_scanned, 4)
        self.assertEqual(summary.tables_added, 1)
        self.assertEqual(summary.tables_dropped, 1)
        self.assertEqual(summary.tables_modified, 1)
        self.assertEqual(summary.columns_added, 1)
        self.assertEqual(summary.columns_removed, 0)
        self.assertEqual(summary.rows_before, 125)
        self.assertEqual(summary.rows_after, 115)
        self.assertEqual(summary.net_row_delta, -10)
        self.assertIn("4 tables scanned", summary.format_line())
        self.assertIn("-10", summary.format_line())


if __name__ == "__main__":
    unittest.main()
