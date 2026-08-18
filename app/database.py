from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# Connect to the database using the URL from the .env file
engine = create_engine(settings.DATABASE_URL)

# Create a configured "Session" class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Config Base class for SQLAlchemy models
Base = declarative_base()

# Dependency injection function to get a database session and open and close connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()