from pathlib import Path
import unittest

from litemigrate.models import AuditReport, TableSnapshot, ValidationVerdict
from litemigrate.reporters import render_audit_markdown, render_markdown_summary


def _snap(name: str, cols: tuple[str, ...], rows: int) -> TableSnapshot:
    return TableSnapshot(name=name, row_count=rows, column_names=cols, content_sha256="a" * 64)


class TestReporters(unittest.TestCase):
    def test_render_passed_summary(self) -> None:
        md = render_markdown_summary("passed", 12.34, 0, True, 5)
        self.assertIn("✅ LiteMigrate Shadow Validation Summary", md)
        self.assertIn("| **Verdict** | `PASSED` |", md)
        self.assertIn("| **Foreign Key Violations** | 0 |", md)
        self.assertIn("| **Database Integrity** | `PASSED` |", md)

    def test_render_failed_summary(self) -> None:
        md = render_markdown_summary("failed", 45.67, 3, False, 2)
        self.assertIn("❌ LiteMigrate Shadow Validation Summary", md)
        self.assertIn("| **Foreign Key Violations** | 3 |", md)
        self.assertIn("| **Database Integrity** | `FAILED` |", md)

    def test_render_audit_markdown_includes_impact_diff_and_guidance(self) -> None:
        report = AuditReport(
            verdict=ValidationVerdict.BLOCKED_UNEXPECTED_TABLE_DROP,
            details=("Table 'old_logs' dropped",),
            original_db_path=Path("app.db"),
            original_db_sha256_before="0" * 64,
            original_db_sha256_after="0" * 64,
            original_db_untouched=True,
            promoted_to_source=False,
            backup_path=None,
            clone_result=None,
            tables_before={"old_logs": _snap("old_logs", ("id",), 4)},
            tables_after={"events": _snap("events", ("id", "kind"), 0)},
            dropped_tables=("old_logs",),
            mutated_tables=(),
            row_loss_tables=(),
            dropped_schema_objects=(),
            foreign_key_violations=(),
            integrity_check_passed=True,
            integrity_errors=(),
            migration_duration_ms=1.0,
            audit_duration_ms=2.0,
            total_elapsed_ms=3.0,
        )
        md = render_audit_markdown(report)
        self.assertIn("#### Impact Breakdown", md)
        self.assertIn("#### Schema Diff", md)
        self.assertIn("- table old_logs (id) [rows: 4]", md)
        self.assertIn("+ table events (id, kind) [rows: 0]", md)
        self.assertIn("#### Remediation Guidance", md)
        self.assertIn("allowed_dropped_tables", md)


if __name__ == "__main__":
    unittest.main()
