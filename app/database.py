
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.config import settings


# 1. Database engine
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
)


# 2. Database session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# 3. Base class for all database models
class Base(DeclarativeBase):
    pass


# 4. Database dependency for FastAPI
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
