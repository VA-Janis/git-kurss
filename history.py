import sqlite3
from pathlib import Path

from database import DEFAULT_DB_PATH, initialize_database


def get_history(
    db_path: str | Path = DEFAULT_DB_PATH,
) -> list[tuple[int, str, int | None, str | None, int | None, int]]:
    initialize_database(db_path)
    path = Path(db_path)

    connection = sqlite3.connect(path)
    try:
        rows = connection.execute(
            """
            SELECT id, timestamp, Number1, Action, Number2, result
            FROM calculation_results
            ORDER BY id
            """
        ).fetchall()
        return [
            (
                int(row[0]),
                str(row[1]),
                None if row[2] is None else int(row[2]),
                None if row[3] is None else str(row[3]),
                None if row[4] is None else int(row[4]),
                int(row[5]),
            )
            for row in rows
        ]
    finally:
        connection.close()


def format_history(
    rows: list[tuple[int, str, int | None, str | None, int | None, int]],
) -> str:
    headers = ("ID", "Timestamp", "Number1", "Action", "Number2", "Result")
    action_symbols = {"1": "+", "2": "×"}

    def format_action(action: str | None) -> str:
        if action is None:
            return ""
        return action_symbols.get(action, action)

    data = [
        (
            str(row[0]),
            row[1],
            "---" if row[2] is None else str(row[2]),
            format_action(row[3]),
            "---" if row[4] is None else str(row[4]),
            str(row[5]),
        )
        for row in rows
    ]
    widths = [
        max([len(headers[index]), *(len(row[index]) for row in data)])
        for index in range(6)
    ]

    def format_row(
        row: tuple[str, str, str, str, str, str],
        centered_indices: set[int] | None = None,
    ) -> str:
        centered_indices = centered_indices or set()
        return " | ".join(
            value.center(widths[index])
            if index in centered_indices
            else value.ljust(widths[index])
            for index, value in enumerate(row)
        )

    separator = "-+-".join("-" * width for width in widths)
    lines = [format_row(headers), separator]
    lines.extend(format_row(row, {3}) for row in data)
    return "\n".join(lines)


def main() -> None:
    print(format_history(get_history()))


if __name__ == "__main__":
    main()
