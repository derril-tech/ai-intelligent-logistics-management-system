"""
Embedding model for FreightPilot IQ
"""

from sqlalchemy import Column, String, DateTime, Text, Float
from sqlalchemy.dialects.postgresql import VECTOR
from sqlalchemy.sql import func

from app.core.database import Base


class Embedding(Base):
    """
    Embedding model for vector storage
    """
    __tablename__ = "embeddings"

    id = Column(String(36), primary_key=True, index=True)
    entity_type = Column(String(50), nullable=False)  # shipment, route, tender, etc.
    entity_id = Column(String(36), nullable=False)
    embedding_type = Column(String(50), nullable=False)  # description, location, etc.
    vector = Column(VECTOR(1536), nullable=False)  # OpenAI embedding dimension
    metadata = Column(Text, nullable=True)  # JSON metadata
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)

    def __repr__(self):
        return f"<Embedding(id={self.id}, entity_type={self.entity_type})>"
