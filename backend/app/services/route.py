"""
Route optimization service for FreightPilot IQ
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import and_
from datetime import datetime
import uuid
import math

from app.models.route import Route, RouteStatus
from app.models.shipment import Shipment, ShipmentStatus
from app.models.vehicle import Vehicle
from app.models.driver import Driver
from app.models.facility import Facility
from app.schemas.route import RouteOptimizationRequest, RouteResponse
from app.core.exceptions import NotFoundError, ValidationError
from app.core.logging import get_logger

logger = get_logger(__name__)


class RouteOptimizationService:
    """Service for route optimization"""

    def __init__(self, db: Session):
        self.db = db

    def optimize_route(
        self, 
        optimization_data: RouteOptimizationRequest, 
        user_id: str
    ) -> Route:
        """Optimize route for given shipments"""
        try:
            # Validate shipments exist and are available for routing
            shipments = self._validate_shipments(optimization_data.shipments, user_id)
            
            # Get vehicle and driver if specified
            vehicle = None
            driver = None
            
            if optimization_data.vehicle_id:
                vehicle = self._get_vehicle(optimization_data.vehicle_id, user_id)
                
            if optimization_data.driver_id:
                driver = self._get_driver(optimization_data.driver_id, user_id)
            
            # Perform route optimization
            optimized_route = self._calculate_optimal_route(
                shipments, 
                vehicle, 
                driver,
                optimization_data.constraints or {}
            )
            
            # Create route record
            route = Route(
                id=str(uuid.uuid4()),
                vehicle_id=optimization_data.vehicle_id,
                driver_id=optimization_data.driver_id,
                assigned_user=user_id,
                status=RouteStatus.PLANNED,
                total_distance_km=optimized_route["total_distance"],
                total_cost=optimized_route["total_cost"],
                estimated_duration_hours=optimized_route["estimated_duration"],
                optimization_score=optimized_route["optimization_score"],
                notes=f"Optimized route for {len(shipments)} shipments"
            )
            
            self.db.add(route)
            self.db.flush()  # Get route ID
            
            # Update shipments with route assignment
            for shipment in shipments:
                shipment.route_id = route.id
                shipment.vehicle_id = optimization_data.vehicle_id
                shipment.driver_id = optimization_data.driver_id
                shipment.status = ShipmentStatus.CONFIRMED
                shipment.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(route)
            
            logger.info(
                "Route optimized",
                route_id=route.id,
                shipment_count=len(shipments),
                total_distance=route.total_distance_km,
                user_id=user_id
            )
            
            return route
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to optimize route", error=str(e), user_id=user_id)
            raise ValidationError("Failed to optimize route") from e

    def get_route(self, route_id: str, user_id: str) -> Route:
        """Get route by ID"""
        route = (
            self.db.query(Route)
            .options(
                selectinload(Route.vehicle),
                selectinload(Route.driver),
                selectinload(Route.shipments).selectinload(Shipment.origin),
                selectinload(Route.shipments).selectinload(Shipment.destination)
            )
            .filter(Route.id == route_id)
            .first()
        )
        
        if not route:
            raise NotFoundError("Route")
            
        return route

    def get_routes(
        self, 
        user_id: str,
        skip: int = 0,
        limit: int = 100,
        status: Optional[List[RouteStatus]] = None,
        vehicle_id: Optional[str] = None,
        driver_id: Optional[str] = None
    ) -> tuple[List[Route], int]:
        """Get paginated list of routes with filters"""
        
        # Base query
        query = (
            self.db.query(Route)
            .options(
                selectinload(Route.vehicle),
                selectinload(Route.driver)
            )
        )
        
        # Apply filters
        if status:
            query = query.filter(Route.status.in_(status))
            
        if vehicle_id:
            query = query.filter(Route.vehicle_id == vehicle_id)
            
        if driver_id:
            query = query.filter(Route.driver_id == driver_id)
        
        # Get total count
        total = query.count()
        
        # Apply pagination
        routes = query.offset(skip).limit(limit).all()
        
        return routes, total

    def reoptimize_route(self, route_id: str, user_id: str) -> Route:
        """Re-optimize existing route"""
        route = self.get_route(route_id, user_id)
        
        if route.status != RouteStatus.PLANNED:
            raise ValidationError("Can only re-optimize planned routes")
        
        try:
            # Get current shipments
            shipments = route.shipments
            
            # Re-run optimization
            optimized_route = self._calculate_optimal_route(
                shipments,
                route.vehicle,
                route.driver,
                {}  # Use default constraints
            )
            
            # Update route
            route.total_distance_km = optimized_route["total_distance"]
            route.total_cost = optimized_route["total_cost"]
            route.estimated_duration_hours = optimized_route["estimated_duration"]
            route.optimization_score = optimized_route["optimization_score"]
            route.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(route)
            
            logger.info(
                "Route re-optimized",
                route_id=route_id,
                new_distance=route.total_distance_km,
                user_id=user_id
            )
            
            return route
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to re-optimize route", error=str(e), route_id=route_id)
            raise ValidationError("Failed to re-optimize route") from e

    def start_route(self, route_id: str, user_id: str) -> Route:
        """Start route execution"""
        route = self.get_route(route_id, user_id)
        
        if route.status != RouteStatus.PLANNED:
            raise ValidationError("Can only start planned routes")
        
        try:
            route.status = RouteStatus.IN_PROGRESS
            route.updated_at = datetime.utcnow()
            
            # Update shipments to in_transit
            for shipment in route.shipments:
                if shipment.status == ShipmentStatus.CONFIRMED:
                    shipment.status = ShipmentStatus.IN_TRANSIT
                    shipment.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(route)
            
            logger.info(
                "Route started",
                route_id=route_id,
                user_id=user_id
            )
            
            return route
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to start route", error=str(e), route_id=route_id)
            raise ValidationError("Failed to start route") from e

    def complete_route(self, route_id: str, user_id: str) -> Route:
        """Complete route execution"""
        route = self.get_route(route_id, user_id)
        
        if route.status != RouteStatus.IN_PROGRESS:
            raise ValidationError("Can only complete in-progress routes")
        
        try:
            route.status = RouteStatus.COMPLETED
            route.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(route)
            
            logger.info(
                "Route completed",
                route_id=route_id,
                user_id=user_id
            )
            
            return route
            
        except Exception as e:
            self.db.rollback()
            logger.error("Failed to complete route", error=str(e), route_id=route_id)
            raise ValidationError("Failed to complete route") from e

    def _validate_shipments(self, shipment_ids: List[str], user_id: str) -> List[Shipment]:
        """Validate shipments exist and are available for routing"""
        shipments = (
            self.db.query(Shipment)
            .options(
                selectinload(Shipment.origin),
                selectinload(Shipment.destination)
            )
            .filter(
                and_(
                    Shipment.id.in_(shipment_ids),
                    Shipment.status.in_([ShipmentStatus.PENDING, ShipmentStatus.CONFIRMED])
                )
            )
            .all()
        )
        
        if len(shipments) != len(shipment_ids):
            raise ValidationError("Some shipments are not available for routing")
        
        return shipments

    def _get_vehicle(self, vehicle_id: str, user_id: str) -> Vehicle:
        """Get vehicle by ID"""
        vehicle = (
            self.db.query(Vehicle)
            .filter(
                and_(
                    Vehicle.id == vehicle_id,
                    Vehicle.is_active == True
                )
            )
            .first()
        )
        
        if not vehicle:
            raise NotFoundError("Vehicle")
        
        return vehicle

    def _get_driver(self, driver_id: str, user_id: str) -> Driver:
        """Get driver by ID"""
        driver = (
            self.db.query(Driver)
            .filter(
                and_(
                    Driver.id == driver_id,
                    Driver.is_active == True
                )
            )
            .first()
        )
        
        if not driver:
            raise NotFoundError("Driver")
        
        return driver

    def _calculate_optimal_route(
        self, 
        shipments: List[Shipment], 
        vehicle: Optional[Vehicle],
        driver: Optional[Driver],
        constraints: Dict[str, Any]
    ) -> Dict[str, float]:
        """
        Calculate optimal route using basic algorithms
        In a real implementation, this would use advanced optimization algorithms
        or external services like Google OR-Tools, Mapbox Optimization API, etc.
        """
        
        # Basic route optimization logic
        total_distance = 0.0
        total_cost = 0.0
        
        # Calculate distances between all points
        locations = []
        for shipment in shipments:
            # Add origin
            if shipment.origin:
                locations.append({
                    "lat": shipment.origin.latitude,
                    "lon": shipment.origin.longitude,
                    "type": "pickup",
                    "shipment_id": shipment.id
                })
            
            # Add destination
            if shipment.destination:
                locations.append({
                    "lat": shipment.destination.latitude,
                    "lon": shipment.destination.longitude,
                    "type": "delivery",
                    "shipment_id": shipment.id
                })
        
        # Simple nearest neighbor algorithm for demonstration
        if locations:
            # Start from first location
            current_location = locations[0]
            visited = {0}
            route_distance = 0.0
            
            for i in range(1, len(locations)):
                # Find nearest unvisited location
                min_distance = float('inf')
                nearest_idx = -1
                
                for j, location in enumerate(locations):
                    if j not in visited:
                        distance = self._calculate_distance(
                            current_location["lat"], current_location["lon"],
                            location["lat"], location["lon"]
                        )
                        if distance < min_distance:
                            min_distance = distance
                            nearest_idx = j
                
                if nearest_idx != -1:
                    route_distance += min_distance
                    current_location = locations[nearest_idx]
                    visited.add(nearest_idx)
            
            total_distance = route_distance
        
        # Calculate cost based on distance and vehicle
        base_cost_per_km = 2.5  # Base cost per km
        if vehicle:
            # Adjust cost based on vehicle type and fuel efficiency
            if vehicle.fuel_type == "diesel":
                base_cost_per_km *= 0.9
            elif vehicle.fuel_type == "electric":
                base_cost_per_km *= 0.6
        
        total_cost = total_distance * base_cost_per_km
        
        # Estimate duration (assuming average speed of 50 km/h)
        estimated_duration = total_distance / 50.0
        
        # Add time for stops (15 minutes per shipment)
        estimated_duration += len(shipments) * 0.25
        
        # Calculate optimization score (higher is better)
        # Based on distance efficiency and constraint compliance
        optimization_score = max(0, 100 - (total_distance / len(shipments) if shipments else 1))
        
        return {
            "total_distance": round(total_distance, 2),
            "total_cost": round(total_cost, 2),
            "estimated_duration": round(estimated_duration, 2),
            "optimization_score": round(optimization_score, 2)
        }

    def _calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Calculate distance between two points using Haversine formula"""
        R = 6371  # Earth's radius in kilometers
        
        lat1_rad = math.radians(lat1)
        lon1_rad = math.radians(lon1)
        lat2_rad = math.radians(lat2)
        lon2_rad = math.radians(lon2)
        
        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad
        
        a = (math.sin(dlat/2)**2 + 
             math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon/2)**2)
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c
