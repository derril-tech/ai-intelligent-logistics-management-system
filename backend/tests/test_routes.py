"""
Tests for route optimization endpoints and services
"""

import pytest
from unittest.mock import Mock, patch


class TestRouteOptimization:
    """Test route optimization functionality"""

    def test_distance_calculation(self):
        """Test distance calculation between coordinates"""
        from app.services.route import RouteOptimizationService
        
        # Mock database session
        service = RouteOptimizationService(Mock())
        
        # Test distance between Los Angeles and New York (approximately 3944 km)
        distance = service._calculate_distance(34.0522, -118.2437, 40.7128, -74.0060)
        
        # Allow for some variance in the calculation
        assert 3900 <= distance <= 4000

    def test_basic_route_optimization(self):
        """Test basic route optimization logic"""
        from app.services.route import RouteOptimizationService
        
        service = RouteOptimizationService(Mock())
        
        # Mock shipment data
        shipments = [
            {
                "id": "1",
                "origin": {"latitude": 34.0522, "longitude": -118.2437},
                "destination": {"latitude": 40.7128, "longitude": -74.0060}
            },
            {
                "id": "2", 
                "origin": {"latitude": 41.8781, "longitude": -87.6298},
                "destination": {"latitude": 25.7617, "longitude": -80.1918}
            }
        ]
        
        result = service._calculate_optimal_route(shipments, None, None, {})
        
        assert "total_distance" in result
        assert "total_cost" in result
        assert "estimated_duration" in result
        assert "optimization_score" in result
        assert result["optimization_score"] >= 0
        assert result["optimization_score"] <= 100


class TestRouteEndpoints:
    """Test route API endpoints"""

    def test_route_optimization_unauthorized(self, client):
        """Test route optimization without authentication"""
        optimization_data = {
            "shipments": ["shipment-1", "shipment-2"],
            "vehicle_id": "vehicle-1",
            "constraints": {
                "max_distance_km": 1000,
                "avoid_tolls": False
            }
        }
        
        response = client.post("/api/v1/routes/optimize", json=optimization_data)
        assert response.status_code == 401

    def test_list_routes_unauthorized(self, client):
        """Test listing routes without authentication"""
        response = client.get("/api/v1/routes/")
        assert response.status_code == 401


class TestRouteValidation:
    """Test route data validation"""

    def test_valid_optimization_request(self):
        """Test valid route optimization request"""
        from app.schemas.route import RouteOptimizationRequest, RouteConstraints
        
        request_data = {
            "shipments": ["shipment-1", "shipment-2", "shipment-3"],
            "vehicle_id": "vehicle-1",
            "driver_id": "driver-1",
            "constraints": {
                "max_distance_km": 500.0,
                "max_duration_hours": 8.0,
                "avoid_tolls": True,
                "avoid_highways": False
            }
        }
        
        request = RouteOptimizationRequest(**request_data)
        assert len(request.shipments) == 3
        assert request.vehicle_id == "vehicle-1"
        assert request.constraints.max_distance_km == 500.0
        assert request.constraints.avoid_tolls is True

    def test_empty_shipments_list(self):
        """Test validation fails with empty shipments list"""
        from app.schemas.route import RouteOptimizationRequest
        from pydantic import ValidationError
        
        request_data = {
            "shipments": [],  # Empty list should fail validation
            "vehicle_id": "vehicle-1"
        }
        
        with pytest.raises(ValidationError):
            RouteOptimizationRequest(**request_data)

    def test_invalid_constraints(self):
        """Test validation fails with invalid constraints"""
        from app.schemas.route import RouteConstraints
        from pydantic import ValidationError
        
        constraint_data = {
            "max_distance_km": -100,  # Negative distance should fail
            "max_duration_hours": -5   # Negative duration should fail
        }
        
        with pytest.raises(ValidationError):
            RouteConstraints(**constraint_data)
