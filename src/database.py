from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Adjust username, password, host, port and db name if needed
DATABASE_URL = "postgresql+psycopg2://postgres:CHANGE_ME@localhost:5432/library_db"


# SQLAlchemy engine
engine = create_engine(DATABASE_URL, echo=False)

# Base class for ORM models
Base = declarative_base()

# Session factory
SessionLocal = sessionmaker(bind=engine)


def init_db() -> None:
    """Create all tables in the database based on ORM models."""
    # Import models so that they are registered on Base.metadata
    import models  # noqa: F401

    Base.metadata.create_all(bind=engine)
