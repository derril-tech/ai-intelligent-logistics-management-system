"""
Shipment API endpoints for FreightPilot IQ
"""

from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.auth import AuthService
from app.services.shipment import ShipmentService
from app.schemas.shipment import (
    ShipmentCreate,
    ShipmentUpdate,
    ShipmentResponse,
    ShipmentListResponse,
    ShipmentStatusUpdate,
    ShipmentLocationUpdate,
    ShipmentStatus,
    ServiceLevel
)
from app.core.exceptions import handle_freightpilot_exception, FreightPilotException

router = APIRouter()

@router.get("/", response_model=ShipmentListResponse)
async def list_shipments(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    status: Optional[List[ShipmentStatus]] = Query(None),
    service_level: Optional[List[ServiceLevel]] = Query(None),
    origin_id: Optional[str] = Query(None),
    destination_id: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    sort_by: str = Query("created_at"),
    sort_order: str = Query("desc"),
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """List shipments with pagination and filters"""
    try:
        service = ShipmentService(db)
        shipments, total = service.get_shipments(
            user_id=current_user.id,
            skip=skip,
            limit=limit,
            status=status,
            service_level=service_level,
            origin_id=origin_id,
            destination_id=destination_id,
            search=search,
            sort_by=sort_by,
            sort_order=sort_order
        )
        
        pages = (total + limit - 1) // limit
        
        return ShipmentListResponse(
            shipments=[ShipmentResponse.from_orm(s) for s in shipments],
            total=total,
            page=(skip // limit) + 1,
            size=limit,
            pages=pages
        )
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/", response_model=ShipmentResponse)
async def create_shipment(
    shipment_data: ShipmentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Create a new shipment"""
    try:
        service = ShipmentService(db)
        shipment = service.create_shipment(shipment_data, current_user.id)
        return ShipmentResponse.from_orm(shipment)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/{shipment_id}", response_model=ShipmentResponse)
async def get_shipment(
    shipment_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Get shipment by ID"""
    try:
        service = ShipmentService(db)
        shipment = service.get_shipment(shipment_id, current_user.id)
        return ShipmentResponse.from_orm(shipment)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.patch("/{shipment_id}", response_model=ShipmentResponse)
async def update_shipment(
    shipment_id: str,
    shipment_data: ShipmentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Update shipment"""
    try:
        service = ShipmentService(db)
        shipment = service.update_shipment(shipment_id, shipment_data, current_user.id)
        return ShipmentResponse.from_orm(shipment)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.delete("/{shipment_id}")
async def delete_shipment(
    shipment_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Soft delete shipment"""
    try:
        service = ShipmentService(db)
        success = service.delete_shipment(shipment_id, current_user.id)
        return {"message": "Shipment deleted successfully"}
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.patch("/{shipment_id}/status", response_model=ShipmentResponse)
async def update_shipment_status(
    shipment_id: str,
    status_data: ShipmentStatusUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Update shipment status and location"""
    try:
        service = ShipmentService(db)
        shipment = service.update_shipment_status(shipment_id, status_data, current_user.id)
        return ShipmentResponse.from_orm(shipment)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.patch("/{shipment_id}/location", response_model=ShipmentResponse)
async def update_shipment_location(
    shipment_id: str,
    location_data: ShipmentLocationUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Update shipment location"""
    try:
        service = ShipmentService(db)
        shipment = service.update_shipment_location(shipment_id, location_data, current_user.id)
        return ShipmentResponse.from_orm(shipment)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/tracking/{tracking_number}", response_model=ShipmentResponse)
async def track_shipment(
    tracking_number: str,
    db: Session = Depends(get_db)
):
    """Public endpoint to track shipment by tracking number"""
    try:
        service = ShipmentService(db)
        shipment = service.get_shipment_by_tracking(tracking_number)
        
        if not shipment:
            raise HTTPException(status_code=404, detail="Shipment not found")
            
        return ShipmentResponse.from_orm(shipment)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")