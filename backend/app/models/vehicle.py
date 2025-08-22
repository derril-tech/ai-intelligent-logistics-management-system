"""
Vehicle model for FreightPilot IQ
"""

from sqlalchemy import Column, String, Float, Boolean, DateTime, Text, Integer
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Vehicle(Base):
    """
    Vehicle model for trucks and other transport vehicles
    """
    __tablename__ = "vehicles"

    id = Column(String(36), primary_key=True, index=True)
    vehicle_number = Column(String(50), unique=True, nullable=False)
    vehicle_type = Column(String(50), nullable=False)  # truck, trailer, etc.
    make = Column(String(100), nullable=True)
    model = Column(String(100), nullable=True)
    year = Column(Integer, nullable=True)
    license_plate = Column(String(20), nullable=True)
    capacity_kg = Column(Float, nullable=True)
    capacity_cbm = Column(Float, nullable=True)
    fuel_type = Column(String(20), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    current_location_lat = Column(Float, nullable=True)
    current_location_lon = Column(Float, nullable=True)
    last_location_update = Column(DateTime, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    routes = relationship("Route", back_populates="vehicle")
    shipments = relationship("Shipment", back_populates="vehicle")

    def __repr__(self):
        return f"<Vehicle(id={self.id}, vehicle_number={self.vehicle_number})>"
