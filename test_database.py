import sqlite3
import tempfile
import unittest
from pathlib import Path

from database import initialize_database, save_result


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_directory.name) / "calculator.sqlite"

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_initialize_database_creates_expected_columns(self):
        initialize_database(self.db_path)

        connection = sqlite3.connect(self.db_path)
        try:
            columns = connection.execute(
                "PRAGMA table_info(calculation_results)"
            ).fetchall()
        finally:
            connection.close()

        self.assertEqual(
            [column[1] for column in columns],
            ["id", "timestamp", "Number1", "Action", "Number2", "result"],
        )

    def test_initialize_database_is_safe_to_repeat(self):
        initialize_database(self.db_path)
        initialize_database(self.db_path)

        connection = sqlite3.connect(self.db_path)
        try:
            table_count = connection.execute(
                """
                SELECT COUNT(*)
                FROM sqlite_master
                WHERE type = 'table' AND name = 'calculation_results'
                """
            ).fetchone()[0]
        finally:
            connection.close()

        self.assertEqual(table_count, 1)

    def test_save_result_inserts_result_and_timestamp(self):
        save_result(5, self.db_path)

        connection = sqlite3.connect(self.db_path)
        try:
            row = connection.execute(
                "SELECT timestamp, Number1, Action, Number2, result "
                "FROM calculation_results"
            ).fetchone()
        finally:
            connection.close()

        self.assertIsInstance(row[0], str)
        self.assertIsNone(row[1])
        self.assertIsNone(row[2])
        self.assertIsNone(row[3])
        self.assertEqual(row[4], 5)

    def test_save_result_auto_increments_id(self):
        first_id = save_result(5, self.db_path)
        second_id = save_result(10, self.db_path)

        self.assertEqual(first_id, 1)
        self.assertEqual(second_id, 2)

    def test_save_result_inserts_calculation_details(self):
        save_result(
            5,
            self.db_path,
            number1=2,
            action="1",
            number2=3,
        )

        connection = sqlite3.connect(self.db_path)
        try:
            row = connection.execute(
                "SELECT Number1, Action, Number2, result "
                "FROM calculation_results"
            ).fetchone()
        finally:
            connection.close()

        self.assertEqual(row, (2, "1", 3, 5))


if __name__ == "__main__":
    unittest.main()
