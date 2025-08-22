"""
Facility model for FreightPilot IQ
"""

from sqlalchemy import Column, String, Float, Boolean, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Facility(Base):
    """
    Facility model for warehouses and distribution centers
    """
    __tablename__ = "facilities"

    id = Column(String(36), primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    address = Column(Text, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    facility_type = Column(String(50), nullable=False)  # warehouse, distribution_center, etc.
    is_active = Column(Boolean, default=True, nullable=False)
    operating_hours = Column(Text, nullable=True)  # JSON operating hours
    capacity = Column(Float, nullable=True)  # Storage capacity
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    outgoing_shipments = relationship("Shipment", foreign_keys="Shipment.origin_id", back_populates="origin")
    incoming_shipments = relationship("Shipment", foreign_keys="Shipment.destination_id", back_populates="destination")

    def __repr__(self):
        return f"<Facility(id={self.id}, name={self.name})>"
