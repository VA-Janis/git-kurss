import sqlite3
from pathlib import Path

from database import DEFAULT_DB_PATH, initialize_database


def get_history(db_path: str | Path = DEFAULT_DB_PATH) -> list[tuple[int, str, int]]:
    initialize_database(db_path)
    path = Path(db_path)

    connection = sqlite3.connect(path)
    try:
        rows = connection.execute(
            """
            SELECT id, timestamp, result
            FROM calculation_results
            ORDER BY id
            """
        ).fetchall()
        return [(int(row[0]), str(row[1]), int(row[2])) for row in rows]
    finally:
        connection.close()


def format_history(rows: list[tuple[int, str, int]]) -> str:
    headers = ("ID", "Timestamp", "Result")
    data = [(str(row[0]), row[1], str(row[2])) for row in rows]
    widths = [
        max([len(headers[index]), *(len(row[index]) for row in data)])
        for index in range(3)
    ]

    def format_row(row: tuple[str, str, str]) -> str:
        return " | ".join(
            value.ljust(widths[index]) for index, value in enumerate(row)
        )

    separator = "-+-".join("-" * width for width in widths)
    lines = [format_row(headers), separator]
    lines.extend(format_row(row) for row in data)
    return "\n".join(lines)


def main() -> None:
    print(format_history(get_history()))


if __name__ == "__main__":
    main()
