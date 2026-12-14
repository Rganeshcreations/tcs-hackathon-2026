from collections.abc import Iterator
from urllib.parse import quote_plus

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from backend.config import get_settings


class Base(DeclarativeBase):
    pass


def create_database_if_missing() -> None:
    settings = get_settings()
    password = quote_plus(settings.mysql_password)
    server_url = (
        f"mysql+pymysql://{quote_plus(settings.mysql_user)}:{password}"
        f"@{settings.mysql_host}:{settings.mysql_port}/"
        "?charset=utf8mb4"
    )
    engine = create_engine(server_url, pool_pre_ping=True)
    with engine.begin() as connection:
        connection.execute(text(
            "CREATE DATABASE IF NOT EXISTS `customer_journey_db` "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
        ))
    engine.dispose()


def get_engine():
    settings = get_settings()
    password = quote_plus(settings.mysql_password)
    url = (
        f"mysql+pymysql://{quote_plus(settings.mysql_user)}:{password}"
        f"@{settings.mysql_host}:{settings.mysql_port}/{settings.mysql_database}"
        "?charset=utf8mb4"
    )
    return create_engine(url, pool_pre_ping=True)


engine = get_engine()
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db() -> Iterator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
