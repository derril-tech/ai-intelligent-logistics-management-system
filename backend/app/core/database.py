"""
Database connection and session management for FreightPilot IQ
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from typing import AsyncGenerator
import asyncio
from contextlib import asynccontextmanager

from .config import settings

# Create database engine
engine = create_engine(
    settings.DATABASE_URL,
    poolclass=StaticPool,
    pool_size=settings.DATABASE_POOL_SIZE,
    max_overflow=settings.DATABASE_MAX_OVERFLOW,
    pool_timeout=settings.DATABASE_POOL_TIMEOUT,
    echo=settings.DEBUG,
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class for models
Base = declarative_base()


def get_db():
    """
    Get database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def init_db():
    """
    Initialize database connection and create tables
    """
    try:
        # Import all models to ensure they are registered
        from app.models import user, account, shipment, route, facility, vehicle, driver, tender, event, embedding
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("Database tables created successfully")
    except Exception as e:
        print(f"Error initializing database: {e}")
        raise


async def get_async_db() -> AsyncGenerator:
    """
    Get async database session
    """
    # For now, we'll use the sync session in an async context
    # In production, you might want to use async SQLAlchemy
    loop = asyncio.get_event_loop()
    db = await loop.run_in_executor(None, SessionLocal)
    try:
        yield db
    finally:
        await loop.run_in_executor(None, db.close)


@asynccontextmanager
async def get_db_session():
    """
    Context manager for database sessions
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_db_connection():
    """
    Check if database connection is working
    """
    try:
        db = SessionLocal()
        db.execute("SELECT 1")
        db.close()
        return True
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False
