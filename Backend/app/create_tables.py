"""
One-off script to create all database tables from ORM models.
Run with: python -m app.create_tables
"""

from app.database import engine
from app.models import Base

# Create tables defined on the Base metadata.
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")
