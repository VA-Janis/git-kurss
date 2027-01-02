import sqlite3
import tempfile
import unittest
from pathlib import Path

from migrations import apply_migrations


class MigrationTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_directory.name) / "calculator.sqlite"

        connection = sqlite3.connect(self.db_path)
        try:
            connection.execute(
                """
                CREATE TABLE calculation_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    result INTEGER NOT NULL
                )
                """
            )
            connection.execute(
                "INSERT INTO calculation_results (result) VALUES (?)",
                (5,),
            )
            connection.commit()
        finally:
            connection.close()

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_migration_adds_details_and_preserves_old_row(self):
        apply_migrations(self.db_path)

        connection = sqlite3.connect(self.db_path)
        try:
            columns = [
                row[1]
                for row in connection.execute(
                    "PRAGMA table_info(calculation_results)"
                ).fetchall()
            ]
            row = connection.execute(
                "SELECT id, Number1, Action, Number2, result "
                "FROM calculation_results"
            ).fetchone()
        finally:
            connection.close()

        self.assertEqual(
            columns,
            ["id", "timestamp", "Number1", "Action", "Number2", "result"],
        )
        self.assertEqual(row, (1, None, None, None, 5))

    def test_migration_is_safe_to_apply_again(self):
        apply_migrations(self.db_path)
        count = apply_migrations(self.db_path)

        self.assertEqual(count, 0)
