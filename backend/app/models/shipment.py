"""
Shipment model for FreightPilot IQ
"""

from sqlalchemy import Column, String, Float, Boolean, DateTime, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
import enum

from app.core.database import Base


class ShipmentStatus(str, enum.Enum):
    """Shipment status enumeration"""
    PLANNED = "planned"
    ACTIVE = "active"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
    EXCEPTION = "exception"


class ServiceLevel(str, enum.Enum):
    """Service level enumeration"""
    EXPRESS = "express"
    STANDARD = "standard"
    ECONOMY = "economy"
    SAME_DAY = "same_day"
    NEXT_DAY = "next_day"


class Shipment(Base):
    """
    Shipment model for logistics data
    """
    __tablename__ = "shipments"

    id = Column(String(36), primary_key=True, index=True)
    account_id = Column(String(36), ForeignKey("accounts.id"), nullable=False)
    origin_id = Column(String(36), ForeignKey("facilities.id"), nullable=False)
    destination_id = Column(String(36), ForeignKey("facilities.id"), nullable=False)
    created_by = Column(String(36), ForeignKey("users.id"), nullable=False)
    
    # Shipment details
    service_level = Column(Enum(ServiceLevel), default=ServiceLevel.STANDARD, nullable=False)
    weight_kg = Column(Float, nullable=False)
    volume_cbm = Column(Float, nullable=False)
    hazmat_flag = Column(Boolean, default=False, nullable=False)
    temperature_controlled = Column(Boolean, default=False, nullable=False)
    fragile = Column(Boolean, default=False, nullable=False)
    
    # Timing
    promised_at = Column(DateTime, nullable=False)
    actual_delivery_at = Column(DateTime, nullable=True)
    
    # Status and tracking
    status = Column(Enum(ShipmentStatus), default=ShipmentStatus.PLANNED, nullable=False)
    current_location_lat = Column(Float, nullable=True)
    current_location_lon = Column(Float, nullable=True)
    current_location_updated_at = Column(DateTime, nullable=True)
    
    # Route information
    route_id = Column(String(36), ForeignKey("routes.id"), nullable=True)
    vehicle_id = Column(String(36), ForeignKey("vehicles.id"), nullable=True)
    driver_id = Column(String(36), ForeignKey("drivers.id"), nullable=True)
    
    # Metadata
    tracking_number = Column(String(255), unique=True, index=True, nullable=True)
    reference_number = Column(String(255), nullable=True)
    notes = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    account = relationship("Account", back_populates="shipments")
    origin = relationship("Facility", foreign_keys=[origin_id], back_populates="outgoing_shipments")
    destination = relationship("Facility", foreign_keys=[destination_id], back_populates="incoming_shipments")
    created_by_user = relationship("User", back_populates="shipments")
    route = relationship("Route", back_populates="shipments")
    vehicle = relationship("Vehicle", back_populates="shipments")
    driver = relationship("Driver", back_populates="shipments")
    stops = relationship("Stop", back_populates="shipment")
    events = relationship("Event", back_populates="shipment")

    def __repr__(self):
        return f"<Shipment(id={self.id}, status={self.status}, tracking={self.tracking_number})>"

    @property
    def is_active(self):
        """Check if shipment is active"""
        return self.status in [ShipmentStatus.ACTIVE, ShipmentStatus.IN_TRANSIT]

    @property
    def is_delivered(self):
        """Check if shipment is delivered"""
        return self.status == ShipmentStatus.DELIVERED

    @property
    def is_delayed(self):
        """Check if shipment is delayed"""
        if self.actual_delivery_at and self.promised_at:
            return self.actual_delivery_at > self.promised_at
        return False

    def to_dict(self):
        """Convert shipment to dictionary"""
        return {
            "id": self.id,
            "account_id": self.account_id,
            "origin_id": self.origin_id,
            "destination_id": self.destination_id,
            "created_by": self.created_by,
            "service_level": self.service_level.value,
            "weight_kg": self.weight_kg,
            "volume_cbm": self.volume_cbm,
            "hazmat_flag": self.hazmat_flag,
            "temperature_controlled": self.temperature_controlled,
            "fragile": self.fragile,
            "promised_at": self.promised_at.isoformat() if self.promised_at else None,
            "actual_delivery_at": self.actual_delivery_at.isoformat() if self.actual_delivery_at else None,
            "status": self.status.value,
            "current_location_lat": self.current_location_lat,
            "current_location_lon": self.current_location_lon,
            "current_location_updated_at": self.current_location_updated_at.isoformat() if self.current_location_updated_at else None,
            "route_id": self.route_id,
            "vehicle_id": self.vehicle_id,
            "driver_id": self.driver_id,
            "tracking_number": self.tracking_number,
            "reference_number": self.reference_number,
            "notes": self.notes,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
