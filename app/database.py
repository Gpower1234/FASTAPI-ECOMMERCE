from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Update with your database URL if using PostgreSQL or SQLite
#SQLALCHEMY_DATABASE_URL = "postgresql://postgres:postgres@localhost:5433/fastapi_db"
#SQLALCHEMY_DATABASE_URL="postgresql://postgres:mysecretpassword@localhost:5433/fastapi_db"
#SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://postgres:postgres@localhost:5432/fastapi_db"

# Dynamically read from the environment variable injected by Docker Compose
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql+psycopg2://postgres:postgrespassword@localhost:5432/ecommerce"
)

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
