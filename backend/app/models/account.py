"""
Account model for FreightPilot IQ
"""

from sqlalchemy import Column, String, Boolean, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Account(Base):
    """
    Account model for multi-tenant support
    """
    __tablename__ = "accounts"

    id = Column(String(36), primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    domain = Column(String(255), unique=True, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    settings = Column(Text, nullable=True)  # JSON settings
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    users = relationship("User", back_populates="account")
    shipments = relationship("Shipment", back_populates="account")

    def __repr__(self):
        return f"<Account(id={self.id}, name={self.name})>"
