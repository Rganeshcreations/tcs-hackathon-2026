"""Create the MySQL database and missing tables without deleting existing data."""

from backend.database import Base, create_database_if_missing, engine
import backend.models  # noqa: F401


def initialize() -> list[str]:
    create_database_if_missing()
    Base.metadata.create_all(engine)
    from sqlalchemy import text

    with engine.connect() as connection:
        return sorted(
            row[0]
            for row in connection.execute(text("SHOW TABLES")).fetchall()
        )


if __name__ == "__main__":
    print("Initialized tables: " + ", ".join(initialize()))
