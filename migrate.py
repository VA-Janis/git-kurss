import argparse

from database import DEFAULT_DB_PATH, initialize_database
from migrations import apply_migrations


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply SQLite migrations.")
    parser.add_argument(
        "database",
        nargs="?",
        default=str(DEFAULT_DB_PATH),
        help="SQLite database path",
    )
    args = parser.parse_args()

    initialize_database(args.database, run_migrations=False)
    count = apply_migrations(args.database)
    print(f"Applied {count} migration(s).")


if __name__ == "__main__":
    main()
