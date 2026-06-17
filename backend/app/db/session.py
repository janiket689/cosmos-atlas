from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings

_engine: Engine | None = None


def get_engine() -> Engine:
    global _engine

    if _engine is None:
        if not settings.database_url:
            raise RuntimeError("DATABASE_URL is not configured")

        engine_options: dict[str, object] = {"pool_pre_ping": True}

        if not settings.database_url.startswith("sqlite"):
            engine_options.update({"pool_size": 5, "max_overflow": 10})

        _engine = create_engine(settings.database_url, **engine_options)

    return _engine


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal(bind=get_engine())
    try:
        yield db
    finally:
        db.close()
