"""
Main API router for FreightPilot IQ v1
"""

from fastapi import APIRouter

from .auth import router as auth_router
from .shipments import router as shipments_router
from .routes import router as routes_router
from .tenders import router as tenders_router
from .analytics import router as analytics_router
from .websocket import router as websocket_router

# Create main API router
api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"]
)

api_router.include_router(
    shipments_router,
    prefix="/shipments",
    tags=["Shipments"]
)

api_router.include_router(
    routes_router,
    prefix="/routes",
    tags=["Route Optimization"]
)

api_router.include_router(
    tenders_router,
    prefix="/tenders",
    tags=["Tendering"]
)

api_router.include_router(
    analytics_router,
    prefix="/analytics",
    tags=["Analytics"]
)

api_router.include_router(
    websocket_router,
    prefix="/ws",
    tags=["WebSocket"]
)
