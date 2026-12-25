"""Unit tests for human-readable TableSnapshot schema diff rendering."""

from __future__ import annotations

import unittest

from litemigrate.models import TableSnapshot
from litemigrate.schema_diff import format_schema_diff


def _snap(name: str, cols: tuple[str, ...], rows: int = 0) -> TableSnapshot:
    return TableSnapshot(name=name, row_count=rows, column_names=cols, content_sha256="0" * 64)


class TestSchemaDiff(unittest.TestCase):
    def test_no_structural_changes(self) -> None:
        before = {"users": _snap("users", ("id", "email"), rows=10)}
        after = {"users": _snap("users", ("id", "email"), rows=12)}
        self.assertEqual(format_schema_diff(before, after), "No structural table or column changes.")

    def test_added_dropped_and_modified_tables(self) -> None:
        before = {
            "legacy": _snap("legacy", ("id",), rows=3),
            "users": _snap("users", ("id", "name"), rows=5),
        }
        after = {
            "orders": _snap("orders", ("id", "user_id"), rows=0),
            "users": _snap("users", ("id", "name", "role"), rows=5),
        }
        rendered = format_schema_diff(before, after)
        self.assertIn("- table legacy (id) [rows: 3]", rendered)
        self.assertIn("+ table orders (id, user_id) [rows: 0]", rendered)
        self.assertIn("--- a/users", rendered)
        self.assertIn("+++ b/users", rendered)
        self.assertIn("+role", rendered)


if __name__ == "__main__":
    unittest.main()
