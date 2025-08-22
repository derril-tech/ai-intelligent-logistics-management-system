"""
Route optimization API endpoints for FreightPilot IQ
"""

from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.auth import AuthService
from app.services.route import RouteOptimizationService
from app.schemas.route import (
    RouteOptimizationRequest,
    RouteResponse,
    RouteListResponse,
    RouteOptimizationResponse,
    RouteStatusUpdate,
    RouteStatus
)
from app.core.exceptions import handle_freightpilot_exception, FreightPilotException

router = APIRouter()

@router.post("/optimize", response_model=RouteOptimizationResponse)
async def optimize_route(
    optimization_data: RouteOptimizationRequest,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Optimize route for given shipments"""
    try:
        service = RouteOptimizationService(db)
        route = service.optimize_route(optimization_data, current_user.id)
        
        return RouteOptimizationResponse(
            route=RouteResponse.from_orm(route),
            optimization_details={
                "total_distance_km": route.total_distance_km,
                "total_cost": route.total_cost,
                "estimated_duration_hours": route.estimated_duration_hours,
                "optimization_score": route.optimization_score,
                "shipment_count": len(optimization_data.shipments)
            },
            message=f"Route optimized successfully for {len(optimization_data.shipments)} shipments"
        )
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/", response_model=RouteListResponse)
async def list_routes(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    status: Optional[List[RouteStatus]] = Query(None),
    vehicle_id: Optional[str] = Query(None),
    driver_id: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """List routes with pagination and filters"""
    try:
        service = RouteOptimizationService(db)
        routes, total = service.get_routes(
            user_id=current_user.id,
            skip=skip,
            limit=limit,
            status=status,
            vehicle_id=vehicle_id,
            driver_id=driver_id
        )
        
        pages = (total + limit - 1) // limit
        
        return RouteListResponse(
            routes=[RouteResponse.from_orm(r) for r in routes],
            total=total,
            page=(skip // limit) + 1,
            size=limit,
            pages=pages
        )
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/{route_id}", response_model=RouteResponse)
async def get_route(
    route_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Get route details by ID"""
    try:
        service = RouteOptimizationService(db)
        route = service.get_route(route_id, current_user.id)
        return RouteResponse.from_orm(route)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.patch("/{route_id}/reoptimize", response_model=RouteResponse)
async def reoptimize_route(
    route_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Re-optimize existing route"""
    try:
        service = RouteOptimizationService(db)
        route = service.reoptimize_route(route_id, current_user.id)
        return RouteResponse.from_orm(route)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.patch("/{route_id}/start", response_model=RouteResponse)
async def start_route(
    route_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Start route execution"""
    try:
        service = RouteOptimizationService(db)
        route = service.start_route(route_id, current_user.id)
        return RouteResponse.from_orm(route)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.patch("/{route_id}/complete", response_model=RouteResponse)
async def complete_route(
    route_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Complete route execution"""
    try:
        service = RouteOptimizationService(db)
        route = service.complete_route(route_id, current_user.id)
        return RouteResponse.from_orm(route)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")

@router.patch("/{route_id}/status", response_model=RouteResponse)
async def update_route_status(
    route_id: str,
    status_data: RouteStatusUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(AuthService.get_current_user)
):
    """Update route status"""
    try:
        service = RouteOptimizationService(db)
        route = service.get_route(route_id, current_user.id)
        
        # Update status
        route.status = status_data.status
        if status_data.notes:
            route.notes = status_data.notes
        
        db.commit()
        db.refresh(route)
        
        return RouteResponse.from_orm(route)
        
    except FreightPilotException as e:
        raise handle_freightpilot_exception(e)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")