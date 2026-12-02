from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from src.config import get_settings

# pool_pre_ping=True tests a connection before using it, preventing stale-
# connection errors after PostgreSQL restarts.
engine = create_engine(get_settings().database_url, pool_pre_ping=True, pool_recycle=3600)

# Factory for database sessions. Autoflush is disabled so writes are explicitly
# controlled by the caller rather than occurring automatically during queries.
SessionLocal = sessionmaker(autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy ORM models in the application."""
    pass


def get_db() -> Generator[Session, None, None]:
    """FastAPI-style dependency that provides one session per request.

    The session is always closed after the request finishes.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()