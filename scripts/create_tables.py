"""Create the PlainTender tables. Run once, as the database owner."""

from pathlib import Path

import psycopg

from plaintender.config.settings import settings

SCHEMA = Path(__file__).parents[1] / "db" / "schema.sql"
LIST_TABLES = "select tablename from pg_tables where schemaname = 'public' order by tablename"


def main() -> None:
    """Run schema.sql, then print the tables that now exist.

    Raises:
        SystemExit: If DATABASE_URL_OWNER is missing from .env.
    """
    address = settings.database_url_owner.get_secret_value()
    if not address:
        raise SystemExit("DATABASE_URL_OWNER is empty. Add it to .env first.")

    with psycopg.connect(address) as conn:
        conn.execute(SCHEMA.read_text(encoding="utf-8"))
        tables = conn.execute(LIST_TABLES).fetchall()

    print(f"{len(tables)} tables: {', '.join(name for (name,) in tables)}")


if __name__ == "__main__":
    main()
