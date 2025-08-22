"""
Route schemas for FreightPilot IQ
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class RouteStatus(str, Enum):
    """Route status enumeration"""
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class RouteConstraints(BaseModel):
    """Route optimization constraints"""
    max_distance_km: Optional[float] = Field(None, gt=0, description="Maximum total distance")
    max_duration_hours: Optional[float] = Field(None, gt=0, description="Maximum total duration")
    avoid_tolls: bool = Field(False, description="Avoid toll roads")
    avoid_highways: bool = Field(False, description="Avoid highways")
    max_stops: Optional[int] = Field(None, gt=0, description="Maximum number of stops")


class RouteOptimizationRequest(BaseModel):
    """Route optimization request"""
    shipments: List[str] = Field(..., min_items=1, description="List of shipment IDs")
    vehicle_id: Optional[str] = Field(None, description="Vehicle ID")
    driver_id: Optional[str] = Field(None, description="Driver ID")
    constraints: Optional[RouteConstraints] = Field(None, description="Optimization constraints")


class RouteBase(BaseModel):
    """Base route schema"""
    vehicle_id: Optional[str] = None
    driver_id: Optional[str] = None
    assigned_user: Optional[str] = None
    status: RouteStatus
    total_distance_km: float = Field(..., ge=0)
    total_cost: float = Field(..., ge=0)
    estimated_duration_hours: float = Field(..., ge=0)
    optimization_score: float = Field(..., ge=0, le=100)
    notes: Optional[str] = None


class RouteCreate(RouteBase):
    """Route creation schema"""
    pass


class RouteUpdate(BaseModel):
    """Route update schema"""
    vehicle_id: Optional[str] = None
    driver_id: Optional[str] = None
    assigned_user: Optional[str] = None
    status: Optional[RouteStatus] = None
    notes: Optional[str] = None


class RouteResponse(RouteBase):
    """Route response schema"""
    id: str
    created_at: datetime
    updated_at: datetime
    
    # Related data
    vehicle: Optional[Dict[str, Any]] = None
    driver: Optional[Dict[str, Any]] = None
    shipments: Optional[List[Dict[str, Any]]] = None

    class Config:
        from_attributes = True


class RouteListResponse(BaseModel):
    """Route list response schema"""
    routes: List[RouteResponse]
    total: int
    page: int
    size: int
    pages: int


class RouteOptimizationResponse(BaseModel):
    """Route optimization response"""
    route: RouteResponse
    optimization_details: Dict[str, Any]
    message: str


class RouteStatusUpdate(BaseModel):
    """Route status update schema"""
    status: RouteStatus
    notes: Optional[str] = None


class RouteMetrics(BaseModel):
    """Route performance metrics"""
    actual_distance_km: Optional[float] = None
    actual_duration_hours: Optional[float] = None
    actual_cost: Optional[float] = None
    fuel_consumption: Optional[float] = None
    on_time_deliveries: Optional[int] = None
    total_deliveries: Optional[int] = None
    efficiency_score: Optional[float] = None
