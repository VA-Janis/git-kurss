import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).resolve().parent / "storage" / "calculator.sqlite"


def initialize_database(db_path: str | Path = DEFAULT_DB_PATH) -> None:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(path)
    try:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS calculation_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    result INTEGER NOT NULL
                )
                """
            )
    finally:
        connection.close()


def save_result(result: int, db_path: str | Path = DEFAULT_DB_PATH) -> int:
    initialize_database(db_path)
    path = Path(db_path)

    connection = sqlite3.connect(path)
    try:
        with connection:
            cursor = connection.execute(
                "INSERT INTO calculation_results (result) VALUES (?)",
                (result,),
            )
            return int(cursor.lastrowid)
    finally:
        connection.close()
