"""
Shipment service for FreightPilot IQ
"""

from typing import List, Optional
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import and_, or_, desc, asc
from datetime import datetime
import uuid

from app.models.shipment import Shipment, ShipmentStatus, ServiceLevel
from app.models.user import User
from app.schemas.shipment import (
    ShipmentCreate, 
    ShipmentUpdate, 
    ShipmentStatusUpdate,
    ShipmentLocationUpdate
)
from app.core.exceptions import NotFoundError, ValidationError
from app.core.logging import get_logger

logger = get_logger(__name__)


class ShipmentService:
    """Service for managing shipments"""

    def __init__(self, db: Session):
        self.db = db

    def create_shipment(self, shipment_data: ShipmentCreate, user_id: str) -> Shipment:
        """Create a new shipment"""
        try:
            # Generate tracking number
            tracking_number = self._generate_tracking_number()
            
            # Create shipment
            shipment = Shipment(
                id=str(uuid.uuid4()),
                account_id=self._get_user_account_id(user_id),
                created_by=user_id,
                tracking_number=tracking_number,
                **shipment_data.dict()
            )
            
            self.db.add(shipment)
            self.db.commit()
            self.db.refresh(shipment)
            
            logger.info(
                "Shipment created",
                shipment_id=shipment.id,
                tracking_number=tracking_number,
                user_id=user_id
            )
            
            return shipment
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to create shipment", error=str(e), user_id=user_id)
            raise ValidationError("Failed to create shipment") from e

    def get_shipment(self, shipment_id: str, user_id: str) -> Shipment:
        """Get shipment by ID"""
        shipment = (
            self.db.query(Shipment)
            .options(
                selectinload(Shipment.origin),
                selectinload(Shipment.destination),
                selectinload(Shipment.route),
                selectinload(Shipment.vehicle),
                selectinload(Shipment.driver)
            )
            .filter(
                and_(
                    Shipment.id == shipment_id,
                    Shipment.account_id == self._get_user_account_id(user_id)
                )
            )
            .first()
        )
        
        if not shipment:
            raise NotFoundError("Shipment")
            
        return shipment

    def get_shipments(
        self, 
        user_id: str,
        skip: int = 0,
        limit: int = 100,
        status: Optional[List[ShipmentStatus]] = None,
        service_level: Optional[List[ServiceLevel]] = None,
        origin_id: Optional[str] = None,
        destination_id: Optional[str] = None,
        search: Optional[str] = None,
        sort_by: str = "created_at",
        sort_order: str = "desc"
    ) -> tuple[List[Shipment], int]:
        """Get paginated list of shipments with filters"""
        
        account_id = self._get_user_account_id(user_id)
        
        # Base query
        query = (
            self.db.query(Shipment)
            .options(
                selectinload(Shipment.origin),
                selectinload(Shipment.destination),
                selectinload(Shipment.vehicle),
                selectinload(Shipment.driver)
            )
            .filter(Shipment.account_id == account_id)
        )
        
        # Apply filters
        if status:
            query = query.filter(Shipment.status.in_(status))
            
        if service_level:
            query = query.filter(Shipment.service_level.in_(service_level))
            
        if origin_id:
            query = query.filter(Shipment.origin_id == origin_id)
            
        if destination_id:
            query = query.filter(Shipment.destination_id == destination_id)
            
        if search:
            search_filter = or_(
                Shipment.tracking_number.ilike(f"%{search}%"),
                Shipment.reference_number.ilike(f"%{search}%"),
                Shipment.notes.ilike(f"%{search}%")
            )
            query = query.filter(search_filter)
        
        # Get total count
        total = query.count()
        
        # Apply sorting
        if sort_order.lower() == "desc":
            query = query.order_by(desc(getattr(Shipment, sort_by, Shipment.created_at)))
        else:
            query = query.order_by(asc(getattr(Shipment, sort_by, Shipment.created_at)))
        
        # Apply pagination
        shipments = query.offset(skip).limit(limit).all()
        
        return shipments, total

    def update_shipment(
        self, 
        shipment_id: str, 
        shipment_data: ShipmentUpdate, 
        user_id: str
    ) -> Shipment:
        """Update shipment"""
        shipment = self.get_shipment(shipment_id, user_id)
        
        try:
            # Update fields
            for field, value in shipment_data.dict(exclude_unset=True).items():
                setattr(shipment, field, value)
            
            shipment.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(shipment)
            
            logger.info(
                "Shipment updated",
                shipment_id=shipment_id,
                user_id=user_id
            )
            
            return shipment
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to update shipment", error=str(e), shipment_id=shipment_id)
            raise ValidationError("Failed to update shipment") from e

    def update_shipment_status(
        self, 
        shipment_id: str, 
        status_data: ShipmentStatusUpdate, 
        user_id: str
    ) -> Shipment:
        """Update shipment status and location"""
        shipment = self.get_shipment(shipment_id, user_id)
        
        try:
            # Update status
            shipment.status = status_data.status
            
            # Update location if provided
            if status_data.location_lat and status_data.location_lon:
                shipment.current_location_lat = status_data.location_lat
                shipment.current_location_lon = status_data.location_lon
                shipment.current_location_updated_at = datetime.utcnow()
            
            # Update delivery time for delivered status
            if status_data.status == ShipmentStatus.DELIVERED:
                shipment.actual_delivery_at = datetime.utcnow()
            
            shipment.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(shipment)
            
            logger.info(
                "Shipment status updated",
                shipment_id=shipment_id,
                status=status_data.status,
                user_id=user_id
            )
            
            return shipment
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to update shipment status", error=str(e), shipment_id=shipment_id)
            raise ValidationError("Failed to update shipment status") from e

    def update_shipment_location(
        self, 
        shipment_id: str, 
        location_data: ShipmentLocationUpdate, 
        user_id: str
    ) -> Shipment:
        """Update shipment location"""
        shipment = self.get_shipment(shipment_id, user_id)
        
        try:
            shipment.current_location_lat = location_data.latitude
            shipment.current_location_lon = location_data.longitude
            shipment.current_location_updated_at = datetime.fromisoformat(location_data.timestamp.replace('Z', '+00:00'))
            shipment.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(shipment)
            
            logger.info(
                "Shipment location updated",
                shipment_id=shipment_id,
                latitude=location_data.latitude,
                longitude=location_data.longitude,
                user_id=user_id
            )
            
            return shipment
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to update shipment location", error=str(e), shipment_id=shipment_id)
            raise ValidationError("Failed to update shipment location") from e

    def delete_shipment(self, shipment_id: str, user_id: str) -> bool:
        """Soft delete shipment"""
        shipment = self.get_shipment(shipment_id, user_id)
        
        try:
            # Soft delete by setting status to cancelled
            shipment.status = ShipmentStatus.CANCELLED
            shipment.updated_at = datetime.utcnow()
            
            self.db.commit()
            
            logger.info(
                "Shipment deleted",
                shipment_id=shipment_id,
                user_id=user_id
            )
            
            return True
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to delete shipment", error=str(e), shipment_id=shipment_id)
            raise ValidationError("Failed to delete shipment") from e

    def get_shipment_by_tracking(self, tracking_number: str) -> Optional[Shipment]:
        """Get shipment by tracking number (public endpoint)"""
        return (
            self.db.query(Shipment)
            .options(
                selectinload(Shipment.origin),
                selectinload(Shipment.destination)
            )
            .filter(Shipment.tracking_number == tracking_number)
            .first()
        )

    def _generate_tracking_number(self) -> str:
        """Generate unique tracking number"""
        prefix = "FP"
        timestamp = datetime.utcnow().strftime("%Y%m%d")
        random_suffix = str(uuid.uuid4())[:8].upper()
        return f"{prefix}{timestamp}{random_suffix}"

    def _get_user_account_id(self, user_id: str) -> str:
        """Get user's account ID"""
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundError("User")
        return user.account_id
