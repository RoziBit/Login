"""
Database configuration and session management.
Loads environment variables and exposes a SQLAlchemy session dependency.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Load .env values into the environment for local development.
load_dotenv()

# Read connection details from environment variables.
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Build a MySQL connection URL for SQLAlchemy.
DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

if not DATABASE_URL:
    raise ValueError("Database URL is not set")

# Create the SQLAlchemy engine and session factory.
engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    # Dependency that yields a DB session and ensures it is closed.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
