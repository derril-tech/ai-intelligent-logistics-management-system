"""
Tender model for FreightPilot IQ
"""

from sqlalchemy import Column, String, Float, Boolean, DateTime, Text, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum

from app.core.database import Base


class TenderStatus(enum.Enum):
    """Tender status enumeration"""
    DRAFT = "draft"
    PUBLISHED = "published"
    CLOSED = "closed"
    AWARDED = "awarded"
    CANCELLED = "cancelled"


class Tender(Base):
    """
    Tender model for carrier tendering
    """
    __tablename__ = "tenders"

    id = Column(String(36), primary_key=True, index=True)
    tender_number = Column(String(50), unique=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    origin_location = Column(String(255), nullable=False)
    destination_location = Column(String(255), nullable=False)
    weight_kg = Column(Float, nullable=True)
    volume_cbm = Column(Float, nullable=True)
    service_level = Column(String(50), nullable=False)
    budget_range_min = Column(Float, nullable=True)
    budget_range_max = Column(Float, nullable=True)
    pickup_date = Column(DateTime, nullable=False)
    delivery_date = Column(DateTime, nullable=False)
    status = Column(Enum(TenderStatus), default=TenderStatus.DRAFT, nullable=False)
    published_at = Column(DateTime, nullable=True)
    closed_at = Column(DateTime, nullable=True)
    awarded_to = Column(String(36), nullable=True)  # Carrier ID
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    responses = relationship("TenderResponse", back_populates="tender")

    def __repr__(self):
        return f"<Tender(id={self.id}, tender_number={self.tender_number})>"


class TenderResponse(Base):
    """
    Tender response model for carrier bids
    """
    __tablename__ = "tender_responses"

    id = Column(String(36), primary_key=True, index=True)
    tender_id = Column(String(36), nullable=False)
    carrier_id = Column(String(36), nullable=False)
    bid_amount = Column(Float, nullable=False)
    proposed_pickup_date = Column(DateTime, nullable=True)
    proposed_delivery_date = Column(DateTime, nullable=True)
    notes = Column(Text, nullable=True)
    is_selected = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    tender = relationship("Tender", back_populates="responses")

    def __repr__(self):
        return f"<TenderResponse(id={self.id}, tender_id={self.tender_id})>"
