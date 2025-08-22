"""
Test configuration and fixtures for FreightPilot IQ
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.database import Base, get_db
from app.core.config import settings
from main import app

# Test database URL (in-memory SQLite for testing)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_freightpilot.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="session")
def db_engine():
    """Create test database engine"""
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session(db_engine):
    """Create test database session"""
    connection = db_engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    
    yield session
    
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def client(db_session):
    """Create test client with database session override"""
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()


@pytest.fixture
def sample_user_data():
    """Sample user data for testing"""
    return {
        "name": "Test User",
        "email": "test@freightpilot.com",
        "password": "testpassword123"
    }


@pytest.fixture
def sample_shipment_data():
    """Sample shipment data for testing"""
    return {
        "origin_id": "facility-1",
        "destination_id": "facility-2",
        "service_level": "standard",
        "weight_kg": 150.5,
        "volume_cbm": 2.3,
        "hazmat_flag": False,
        "temperature_controlled": False,
        "fragile": True,
        "promised_at": "2024-12-31T10:00:00Z",
        "notes": "Test shipment for unit testing"
    }


@pytest.fixture
def auth_headers(client, sample_user_data):
    """Get authentication headers for testing"""
    # This would normally create a user and get auth token
    # For now, return mock headers
    return {"Authorization": "Bearer test-token"}
