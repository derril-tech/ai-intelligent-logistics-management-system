"""
Pydantic schemas for shipment data validation
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class ShipmentStatus(str, Enum):
    """Shipment status enumeration"""
    PLANNED = "planned"
    ACTIVE = "active"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
    EXCEPTION = "exception"


class ServiceLevel(str, Enum):
    """Service level enumeration"""
    EXPRESS = "express"
    STANDARD = "standard"
    ECONOMY = "economy"
    SAME_DAY = "same_day"
    NEXT_DAY = "next_day"


class StopBase(BaseModel):
    """Base stop schema"""
    facility_id: str
    window_start: datetime
    window_end: datetime
    sequence: int


class StopCreate(StopBase):
    """Schema for creating a stop"""
    pass


class StopResponse(StopBase):
    """Schema for stop response"""
    id: str
    shipment_id: str
    eta: Optional[datetime] = None
    etd: Optional[datetime] = None
    actual_arrival: Optional[datetime] = None
    actual_departure: Optional[datetime] = None

    class Config:
        from_attributes = True


class ShipmentBase(BaseModel):
    """Base shipment schema"""
    origin_id: str
    destination_id: str
    service_level: ServiceLevel = ServiceLevel.STANDARD
    weight_kg: float = Field(..., gt=0)
    volume_cbm: float = Field(..., gt=0)
    hazmat_flag: bool = False
    temperature_controlled: bool = False
    fragile: bool = False
    promised_at: datetime
    notes: Optional[str] = None


class ShipmentCreate(ShipmentBase):
    """Schema for creating a shipment"""
    stops: Optional[List[StopCreate]] = None


class ShipmentUpdate(BaseModel):
    """Schema for updating a shipment"""
    origin_id: Optional[str] = None
    destination_id: Optional[str] = None
    service_level: Optional[ServiceLevel] = None
    weight_kg: Optional[float] = Field(None, gt=0)
    volume_cbm: Optional[float] = Field(None, gt=0)
    hazmat_flag: Optional[bool] = None
    temperature_controlled: Optional[bool] = None
    fragile: Optional[bool] = None
    promised_at: Optional[datetime] = None
    notes: Optional[str] = None


class ShipmentResponse(ShipmentBase):
    """Schema for shipment response"""
    id: str
    account_id: str
    created_by: str
    status: ShipmentStatus
    current_location_lat: Optional[float] = None
    current_location_lon: Optional[float] = None
    current_location_updated_at: Optional[datetime] = None
    route_id: Optional[str] = None
    vehicle_id: Optional[str] = None
    driver_id: Optional[str] = None
    tracking_number: Optional[str] = None
    reference_number: Optional[str] = None
    actual_delivery_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    stops: List[StopResponse] = []

    class Config:
        from_attributes = True


class ShipmentListResponse(BaseModel):
    """Schema for shipment list response with pagination"""
    items: List[ShipmentResponse]
    total: int
    page: int
    limit: int
    pages: int


class ShipmentStatusUpdate(BaseModel):
    """Schema for updating shipment status"""
    status: ShipmentStatus
    notes: Optional[str] = None


class ShipmentLocationUpdate(BaseModel):
    """Schema for updating shipment location"""
    latitude: float
    longitude: float
    timestamp: datetime
