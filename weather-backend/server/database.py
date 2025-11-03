import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# MySQL connection string
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:12345@localhost/wheather"
)

# Engine
engine = create_engine(
    DATABASE_URL,
    echo=True,           
    pool_pre_ping=True  
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base ORM
Base = declarative_base()

# Dependency για FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
