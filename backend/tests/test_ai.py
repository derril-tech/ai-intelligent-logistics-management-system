"""
Tests for AI/ML functionality
"""

import pytest
from unittest.mock import Mock, patch, MagicMock


class TestAIRouteOptimizer:
    """Test AI route optimization functionality"""

    @patch('app.ai.route_optimizer.openai.OpenAI')
    def test_ai_route_optimizer_initialization(self, mock_openai):
        """Test AI route optimizer initialization"""
        from app.ai.route_optimizer import AIRouteOptimizer
        
        with patch('app.ai.route_optimizer.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            
            optimizer = AIRouteOptimizer()
            assert optimizer is not None

    def test_ai_route_optimizer_no_api_key(self):
        """Test AI route optimizer fails without API key"""
        from app.ai.route_optimizer import AIRouteOptimizer
        from app.core.exceptions import AIProcessingError
        
        with patch('app.ai.route_optimizer.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = None
            
            with pytest.raises(AIProcessingError):
                AIRouteOptimizer()

    @patch('app.ai.route_optimizer.openai.OpenAI')
    def test_fallback_optimization(self, mock_openai):
        """Test fallback optimization when AI fails"""
        from app.ai.route_optimizer import AIRouteOptimizer
        
        with patch('app.ai.route_optimizer.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            
            optimizer = AIRouteOptimizer()
            
            shipments = [
                {
                    "id": "1",
                    "origin": {"latitude": 34.0522, "longitude": -118.2437},
                    "destination": {"latitude": 40.7128, "longitude": -74.0060}
                }
            ]
            
            result = optimizer._fallback_optimization(shipments)
            
            assert "optimized_sequence" in result
            assert "total_distance_km" in result
            assert "total_time_hours" in result
            assert "optimization_score" in result
            assert result["optimization_score"] == 60.0

    def test_prepare_route_data(self):
        """Test route data preparation for AI"""
        from app.ai.route_optimizer import AIRouteOptimizer
        
        with patch('app.ai.route_optimizer.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            
            with patch('app.ai.route_optimizer.openai.OpenAI'):
                optimizer = AIRouteOptimizer()
                
                shipments = [
                    {
                        "id": "1",
                        "origin": {
                            "latitude": 34.0522,
                            "longitude": -118.2437,
                            "address": "Los Angeles, CA"
                        },
                        "destination": {
                            "latitude": 40.7128,
                            "longitude": -74.0060,
                            "address": "New York, NY"
                        },
                        "weight_kg": 150.0,
                        "service_level": "express",
                        "hazmat_flag": False,
                        "temperature_controlled": True,
                        "fragile": False
                    }
                ]
                
                constraints = {
                    "max_distance_km": 1000,
                    "avoid_tolls": True
                }
                
                route_data = optimizer._prepare_route_data(shipments, constraints)
                
                assert "locations" in route_data
                assert "constraints" in route_data
                assert "optimization_goals" in route_data
                assert len(route_data["locations"]) == 2  # pickup + delivery
                assert route_data["constraints"]["max_distance_km"] == 1000

    def test_fallback_eta_calculation(self):
        """Test fallback ETA calculation"""
        from app.ai.route_optimizer import AIRouteOptimizer
        
        with patch('app.ai.route_optimizer.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            
            with patch('app.ai.route_optimizer.openai.OpenAI'):
                optimizer = AIRouteOptimizer()
                
                origin = {"latitude": 34.0522, "longitude": -118.2437}
                destination = {"latitude": 40.7128, "longitude": -74.0060}
                
                result = optimizer._fallback_eta_calculation(origin, destination)
                
                assert "estimated_hours" in result
                assert "confidence_level" in result
                assert "factors_considered" in result
                assert "alternative_scenarios" in result
                assert result["confidence_level"] == 70
                assert result["estimated_hours"] > 0


class TestAIIntegration:
    """Test AI integration with other services"""

    @patch('app.ai.route_optimizer.AIRouteOptimizer')
    def test_route_service_ai_integration(self, mock_ai_optimizer):
        """Test route service integration with AI"""
        from app.services.route import RouteOptimizationService
        
        # This would test the integration between route service and AI
        # For now, we just test that the service can be instantiated
        service = RouteOptimizationService(Mock())
        assert service is not None

    def test_ai_response_parsing(self):
        """Test AI response parsing"""
        from app.ai.route_optimizer import AIRouteOptimizer
        
        with patch('app.ai.route_optimizer.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            
            with patch('app.ai.route_optimizer.openai.OpenAI'):
                optimizer = AIRouteOptimizer()
                
                # Valid JSON response
                valid_response = '''
                {
                    "optimized_sequence": ["pickup_1", "delivery_1"],
                    "total_distance_km": 100.5,
                    "total_time_hours": 2.5,
                    "optimization_score": 85.0,
                    "cost_savings": 15.0,
                    "recommendations": ["Use highway route"],
                    "risk_factors": ["Weather conditions"]
                }
                '''
                
                result = optimizer._parse_ai_response(valid_response)
                assert result["optimization_score"] == 85.0
                assert len(result["optimized_sequence"]) == 2
                
                # Invalid JSON response should raise exception
                invalid_response = "This is not JSON"
                
                with pytest.raises(Exception):  # AIProcessingError
                    optimizer._parse_ai_response(invalid_response)
