"""
Event model for FreightPilot IQ
"""

from sqlalchemy import Column, String, DateTime, Text, Enum, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum

from app.core.database import Base


class EventType(enum.Enum):
    """Event type enumeration"""
    SHIPMENT_CREATED = "shipment_created"
    SHIPMENT_PICKED_UP = "shipment_picked_up"
    SHIPMENT_IN_TRANSIT = "shipment_in_transit"
    SHIPMENT_DELIVERED = "shipment_delivered"
    SHIPMENT_DELAYED = "shipment_delayed"
    ROUTE_OPTIMIZED = "route_optimized"
    TENDER_PUBLISHED = "tender_published"
    TENDER_AWARDED = "tender_awarded"
    EXCEPTION_RAISED = "exception_raised"
    EXCEPTION_RESOLVED = "exception_resolved"


class Event(Base):
    """
    Event model for tracking system events
    """
    __tablename__ = "events"

    id = Column(String(36), primary_key=True, index=True)
    event_type = Column(Enum(EventType), nullable=False)
    entity_type = Column(String(50), nullable=False)  # shipment, route, tender, etc.
    entity_id = Column(String(36), nullable=False)
    user_id = Column(String(36), nullable=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    metadata = Column(JSON, nullable=True)  # Additional event data
    severity = Column(String(20), default="info", nullable=False)  # info, warning, error, critical
    is_resolved = Column(String(10), default=False, nullable=False)
    resolved_at = Column(DateTime, nullable=True)
    resolved_by = Column(String(36), nullable=True)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    shipment = relationship("Shipment", back_populates="events")

    def __repr__(self):
        return f"<Event(id={self.id}, event_type={self.event_type})>"
