import sqlite3
from pathlib import Path

MIGRATIONS_DIR = Path(__file__).resolve().parent / "migrations"


def apply_migrations(db_path: str | Path) -> int:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(path)
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS schema_migrations (
                name TEXT PRIMARY KEY,
                applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()
        applied = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM schema_migrations"
            ).fetchall()
        }

        migration_files = sorted(MIGRATIONS_DIR.glob("*.sql"))
        newly_applied = 0
        for migration_file in migration_files:
            name = migration_file.name
            if name in applied:
                continue

            sql = migration_file.read_text(encoding="utf-8")
            escaped_name = name.replace("'", "''")
            connection.executescript(
                "BEGIN IMMEDIATE;\n"
                + sql
                + "\nINSERT INTO schema_migrations (name) "
                + f"VALUES ('{escaped_name}');\n"
                + "COMMIT;"
            )
            newly_applied += 1

        return newly_applied
    finally:
        connection.close()
