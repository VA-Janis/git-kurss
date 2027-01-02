import tempfile
import unittest
from pathlib import Path

from database import save_result
from history import format_history, get_history


class HistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_directory.name) / "calculator.sqlite"

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_get_history_returns_saved_results_in_id_order(self):
        save_result(5, self.db_path, number1=2, action="1", number2=3)
        save_result(10, self.db_path, number1=2, action="2", number2=5)

        history = get_history(self.db_path)

        self.assertEqual([row[0] for row in history], [1, 2])
        self.assertEqual([row[5] for row in history], [5, 10])
        self.assertEqual([row[2] for row in history], [2, 2])
        self.assertEqual([row[3] for row in history], ["1", "2"])
        self.assertEqual([row[4] for row in history], [3, 5])

    def test_get_history_returns_empty_list_for_empty_database(self):
        self.assertEqual(get_history(self.db_path), [])

    def test_format_history_creates_readable_table(self):
        table = format_history(
            [(1, "2027-01-01 20:00:00", 2, "1", 3, 5)]
        )

        self.assertIn("ID | Timestamp", table)
        self.assertIn("1  | 2027-01-01 20:00:00 | 2", table)
        self.assertIn("5", table)

    def test_format_history_shows_action_as_symbol(self):
        table = format_history(
            [
                (1, "2027-01-01 20:00:00", 2, "1", 3, 5),
                (2, "2027-01-01 20:01:00", 2, "2", 5, 10),
            ]
        )

        lines = table.splitlines()
        self.assertEqual(lines[2].split(" | ")[3], "  +   ")
        self.assertEqual(lines[3].split(" | ")[3], "  ×   ")

    def test_format_history_handles_empty_history(self):
        table = format_history([])

        self.assertIn("ID | Timestamp | Number1 | Action | Number2 | Result", table)

    def test_format_history_shows_placeholders_for_missing_details(self):
        table = format_history([(1, "2027-01-01 20:00:00", None, None, None, 5)])

        self.assertIn("---", table)
        self.assertIn(
            "1  | 2027-01-01 20:00:00 | ---     |        | ---     | 5",
            table,
        )


if __name__ == "__main__":
    unittest.main()
