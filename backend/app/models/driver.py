"""
Driver model for FreightPilot IQ
"""

from sqlalchemy import Column, String, Boolean, DateTime, Text, Date
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Driver(Base):
    """
    Driver model for vehicle operators
    """
    __tablename__ = "drivers"

    id = Column(String(36), primary_key=True, index=True)
    driver_number = Column(String(50), unique=True, nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    license_number = Column(String(50), nullable=True)
    license_expiry = Column(Date, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    current_location_lat = Column(String(50), nullable=True)
    current_location_lon = Column(String(50), nullable=True)
    last_location_update = Column(DateTime, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    routes = relationship("Route", back_populates="driver")
    shipments = relationship("Shipment", back_populates="driver")

    def __repr__(self):
        return f"<Driver(id={self.id}, driver_number={self.driver_number})>"
