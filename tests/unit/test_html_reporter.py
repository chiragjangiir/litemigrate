"""Unit tests for standalone HTML audit report export and CLI --html flag."""

from __future__ import annotations

import io
import sqlite3
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from litemigrate.cli import main
from litemigrate.models import AuditReport, TableSnapshot, ValidationVerdict
from litemigrate.reporters import render_audit_html


class TestHtmlReporter(unittest.TestCase):
    def test_render_audit_html_escapes_untrusted_text_and_includes_guidance(self) -> None:
        report = AuditReport(
            verdict=ValidationVerdict.BLOCKED_UNEXPECTED_TABLE_DROP,
            original_db_path="/tmp/<script>alert(1)</script>.db",
            promoted_to_source=False,
            original_db_untouched=True,
            details=["Dropped <bad> table"],
            original_db_sha256_before="a",
            original_db_sha256_after="a",
            backup_path=None,
            clone_result=None,
            tables_before={"users<x>": TableSnapshot("users<x>", 5, ("id",), ())},
            tables_after={},
            dropped_tables=["users<x>"],
            mutated_tables=[],
            row_loss_tables=[],
            dropped_schema_objects=[],
            foreign_key_violations=[],
            integrity_check_passed=True,
            integrity_errors=[],
            migration_duration_ms=1.2,
            audit_duration_ms=0.8,
            total_elapsed_ms=2.5,
        )
        html = render_audit_html(report)
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("BLOCKED_UNEXPECTED_TABLE_DROP", html)
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;.db", html)
        self.assertIn("Remediation Guidance", html)
        self.assertIn("Schema Diff", html)

    def test_cli_validate_and_report_html_flag(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            db_path = root / "app.db"
            sql_path = root / "001.sql"
            report_json = root / "audit.json"

            conn = sqlite3.connect(str(db_path))
            conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY);")
            conn.commit()
            conn.close()
            sql_path.write_text("CREATE TABLE notes (id INTEGER PRIMARY KEY);", encoding="utf-8")

            val_buf = io.StringIO()
            with redirect_stdout(val_buf):
                code = main([
                    "validate",
                    "--db",
                    str(db_path),
                    "--migration",
                    str(sql_path),
                    "--output",
                    str(report_json),
                    "--html",
                ])
            self.assertEqual(code, 0)
            self.assertIn("<!DOCTYPE html>", val_buf.getvalue())
            self.assertIn("PASSED", val_buf.getvalue())

            rep_buf = io.StringIO()
            with redirect_stdout(rep_buf):
                rep_code = main(["report", "--input", str(report_json), "--html"])
            self.assertEqual(rep_code, 0)
            self.assertIn("LiteMigrate Shadow Validation Audit Report", rep_buf.getvalue())
            self.assertIn("+ table notes", rep_buf.getvalue())


if __name__ == "__main__":
    unittest.main()
