import sqlite3
import tempfile
import unittest
from pathlib import Path

from litemigrate.cli import main


class TestCliSummary(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test.db"
        self.sql_path = Path(self.temp_dir.name) / "001.sql"

        conn = sqlite3.connect(str(self.db_path))
        conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT);")
        conn.execute("INSERT INTO users VALUES (1, 'Alice');")
        conn.commit()
        conn.close()

        self.sql_path.write_text("CREATE TABLE orders (id INTEGER PRIMARY KEY);")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_validate_with_summary_flag(self):
        import io
        from contextlib import redirect_stdout

        buf = io.StringIO()
        with redirect_stdout(buf):
            exit_code = main(["validate", "--db", str(self.db_path), "--migration", str(self.sql_path), "--summary"])
        self.assertEqual(exit_code, 0)
        output = buf.getvalue()
        self.assertIn("LiteMigrate Execution Summary", output)
        self.assertIn("Verdict:       passed", output)

    def test_validate_with_markdown_and_report_remediation(self):
        import io
        from contextlib import redirect_stdout

        buf = io.StringIO()
        with redirect_stdout(buf):
            exit_code = main(["validate", "--db", str(self.db_path), "--migration", str(self.sql_path), "--markdown"])
        self.assertEqual(exit_code, 0)
        md_out = buf.getvalue()
        self.assertIn("LiteMigrate Shadow Validation Summary", md_out)
        self.assertIn("+ table orders (id)", md_out)

        drop_sql = Path(self.temp_dir.name) / "drop.sql"
        drop_sql.write_text("DROP TABLE users;")
        blocked_buf = io.StringIO()
        with redirect_stdout(blocked_buf):
            blocked_code = main(["validate", "--db", str(self.db_path), "--migration", str(drop_sql)])
        self.assertEqual(blocked_code, 1)
        human_out = blocked_buf.getvalue()
        self.assertIn("Impact Summary:", human_out)
        self.assertIn("Remediation Guidance:", human_out)


if __name__ == "__main__":
    unittest.main()
