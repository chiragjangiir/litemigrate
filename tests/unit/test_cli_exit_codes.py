"""CLI failures must use the documented exit codes (README, "Exit Codes")."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stderr
from unittest import mock

from litemigrate import cli
from litemigrate.exceptions import ConcurrencyConflictError, LockTimeoutError, SecurityError


class TestCliEngineErrorCodes(unittest.TestCase):
    def _validate_with(self, exc: Exception) -> tuple[int, str]:
        argv = ["validate", "--db", "app.db", "--migration", "m.sql"]
        stderr = io.StringIO()
        with mock.patch.object(cli.LiteMigrateEngine, "execute_and_validate", side_effect=exc):
            with redirect_stderr(stderr):
                code = cli.main(argv)
        return code, stderr.getvalue()

    def test_security_error_exits_3(self) -> None:
        code, err = self._validate_with(SecurityError("refusing symlinked database"))
        self.assertEqual(code, 3)
        self.assertIn("Security Error: refusing symlinked database", err)

    def test_lock_timeout_exits_2(self) -> None:
        code, err = self._validate_with(LockTimeoutError("lock not acquired"))
        self.assertEqual(code, 2)
        self.assertIn("Concurrency Error: lock not acquired", err)

    def test_concurrency_conflict_exits_2(self) -> None:
        code, err = self._validate_with(ConcurrencyConflictError("source changed"))
        self.assertEqual(code, 2)
        self.assertIn("Concurrency Error: source changed", err)

    def test_execution_failure_still_exits_5(self) -> None:
        code, err = self._validate_with(RuntimeError("disk full"))
        self.assertEqual(code, 5)
        self.assertIn("Unexpected error: disk full", err)


if __name__ == "__main__":
    unittest.main()


class TestCliInspectErrorCodes(unittest.TestCase):
    def test_inspect_security_error_exits_3(self) -> None:
        stderr = io.StringIO()
        with mock.patch.object(cli.LiteMigrateEngine, "inspect", side_effect=SecurityError("symlink")):
            with redirect_stderr(stderr):
                code = cli.main(["inspect", "--db", "app.db"])
        self.assertEqual(code, 3)
        self.assertIn("Security Error: symlink", stderr.getvalue())


class TestCliPolicyAndOutputErrors(unittest.TestCase):
    def test_missing_policy_file_exits_5_without_traceback(self) -> None:
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            code = cli.main(["validate", "--db", "app.db", "--migration", "m.sql", "--policy", "does-not-exist-policy.json"])
        self.assertEqual(code, 5)
        self.assertIn("Error:", stderr.getvalue())

    def test_unwritable_output_path_exits_5(self) -> None:
        from litemigrate.models import AuditReport

        report = mock.MagicMock(spec=AuditReport)
        report.to_json.return_value = "{}"
        stderr = io.StringIO()
        with mock.patch.object(cli.LiteMigrateEngine, "execute_and_validate", return_value=report):
            with mock.patch("builtins.open", side_effect=OSError("read-only filesystem")):
                with redirect_stderr(stderr):
                    code = cli.main([
                        "validate",
                        "--db",
                        "app.db",
                        "--migration",
                        "m.sql",
                        "--output",
                        "/nonexistent/report.json",
                    ])
        self.assertEqual(code, 5)
        self.assertIn("Error writing audit report:", stderr.getvalue())
