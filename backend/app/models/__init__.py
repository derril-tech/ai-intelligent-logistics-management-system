"""
Models package for FreightPilot IQ
"""

# Import all models to ensure they are registered with SQLAlchemy
from .user import User
from .account import Account
from .shipment import Shipment, ShipmentStatus, ServiceLevel
from .route import Route, RouteStatus
from .facility import Facility
from .vehicle import Vehicle
from .driver import Driver
from .tender import Tender, TenderStatus, TenderResponse
from .event import Event, EventType
from .embedding import Embedding

__all__ = [
    "User",
    "Account", 
    "Shipment",
    "ShipmentStatus",
    "ServiceLevel",
    "Route",
    "RouteStatus",
    "Facility",
    "Vehicle",
    "Driver",
    "Tender",
    "TenderStatus",
    "TenderResponse",
    "Event",
    "EventType",
    "Embedding"
]
