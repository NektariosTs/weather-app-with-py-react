import os
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE URL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://nekt:12345@db:5432/weather"
)

# Async Engine
engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    future=True
)

# Async Session factory
AsyncSessionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession
)

# Base class για ORM
Base = declarative_base()

# Dependency για FastAPI
async def get_async_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session

# import os
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base

# # MySQL connection string
# DATABASE_URL = os.getenv(
#     "DATABASE_URL",
#     "mysql+pymysql://root:12345@localhost/wheather"
# )

# # Engine
# engine = create_engine(
#     DATABASE_URL,
#     echo=True,           
#     pool_pre_ping=True  
# )

# # Session factory
# SessionLocal = sessionmaker(#async sessions change
#     autocommit=False,
#     autoflush=False,
#     bind=engine
# )

# # Base ORM
# Base = declarative_base()

# # Dependency για FastAPI
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
