"""
Route model for FreightPilot IQ
"""

from sqlalchemy import Column, String, Float, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum

from app.core.database import Base


class RouteStatus(str, enum.Enum):
    """Route status enumeration"""
    PLANNED = "planned"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Route(Base):
    """
    Route model for optimized routes
    """
    __tablename__ = "routes"

    id = Column(String(36), primary_key=True, index=True)
    vehicle_id = Column(String(36), ForeignKey("vehicles.id"), nullable=True)
    driver_id = Column(String(36), ForeignKey("drivers.id"), nullable=True)
    assigned_user = Column(String(36), ForeignKey("users.id"), nullable=True)
    
    # Route details
    status = Column(Enum(RouteStatus), default=RouteStatus.PLANNED, nullable=False)
    total_distance_km = Column(Float, nullable=True)
    total_cost = Column(Float, nullable=True)
    estimated_duration_hours = Column(Float, nullable=True)
    optimization_score = Column(Float, nullable=True)
    
    # Metadata
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    vehicle = relationship("Vehicle", back_populates="routes")
    driver = relationship("Driver", back_populates="routes")
    assigned_user_rel = relationship("User", back_populates="routes")
    shipments = relationship("Shipment", back_populates="route")

    def __repr__(self):
        return f"<Route(id={self.id}, status={self.status})>"
