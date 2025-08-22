"""
AI-powered route optimization using OpenAI
"""

import openai
from typing import List, Dict, Any, Optional
import json
from datetime import datetime

from app.core.config import settings
from app.core.logging import get_logger
from app.core.exceptions import AIProcessingError

logger = get_logger(__name__)


class AIRouteOptimizer:
    """AI-powered route optimization service"""
    
    def __init__(self):
        if not settings.OPENAI_API_KEY:
            raise AIProcessingError("OpenAI API key not configured")
        
        openai.api_key = settings.OPENAI_API_KEY
        self.client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)

    def optimize_route_with_ai(
        self, 
        shipments: List[Dict[str, Any]], 
        constraints: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """
        Use AI to optimize route considering multiple factors
        """
        try:
            # Prepare data for AI analysis
            route_data = self._prepare_route_data(shipments, constraints)
            
            # Generate AI-powered optimization
            optimization_result = self._call_openai_optimization(route_data)
            
            # Parse and validate AI response
            parsed_result = self._parse_ai_response(optimization_result)
            
            logger.info(
                "AI route optimization completed",
                shipment_count=len(shipments),
                optimization_score=parsed_result.get("optimization_score", 0)
            )
            
            return parsed_result
            
        except Exception as e:
            logger.error("AI route optimization failed", error=str(e))
            # Fallback to basic optimization
            return self._fallback_optimization(shipments)

    def predict_eta(
        self, 
        origin: Dict[str, float], 
        destination: Dict[str, float],
        traffic_conditions: Optional[str] = None,
        weather_conditions: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Predict ETA using AI considering multiple factors
        """
        try:
            eta_data = {
                "origin": origin,
                "destination": destination,
                "traffic_conditions": traffic_conditions or "normal",
                "weather_conditions": weather_conditions or "clear",
                "timestamp": datetime.utcnow().isoformat()
            }
            
            eta_result = self._call_openai_eta_prediction(eta_data)
            parsed_eta = self._parse_eta_response(eta_result)
            
            logger.info(
                "AI ETA prediction completed",
                predicted_hours=parsed_eta.get("estimated_hours", 0)
            )
            
            return parsed_eta
            
        except Exception as e:
            logger.error("AI ETA prediction failed", error=str(e))
            # Fallback to basic calculation
            return self._fallback_eta_calculation(origin, destination)

    def analyze_shipment_patterns(self, shipments: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyze shipment patterns to identify optimization opportunities
        """
        try:
            pattern_data = self._prepare_pattern_data(shipments)
            analysis_result = self._call_openai_pattern_analysis(pattern_data)
            
            return self._parse_pattern_response(analysis_result)
            
        except Exception as e:
            logger.error("Pattern analysis failed", error=str(e))
            return {"insights": [], "recommendations": []}

    def _prepare_route_data(
        self, 
        shipments: List[Dict[str, Any]], 
        constraints: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Prepare shipment data for AI analysis"""
        
        locations = []
        for shipment in shipments:
            # Add pickup location
            if shipment.get("origin"):
                locations.append({
                    "id": f"pickup_{shipment['id']}",
                    "type": "pickup",
                    "shipment_id": shipment["id"],
                    "latitude": shipment["origin"]["latitude"],
                    "longitude": shipment["origin"]["longitude"],
                    "address": shipment["origin"].get("address", ""),
                    "weight_kg": shipment.get("weight_kg", 0),
                    "volume_cbm": shipment.get("volume_cbm", 0),
                    "service_level": shipment.get("service_level", "standard"),
                    "time_window": shipment.get("pickup_time_window"),
                    "special_requirements": {
                        "hazmat": shipment.get("hazmat_flag", False),
                        "temperature_controlled": shipment.get("temperature_controlled", False),
                        "fragile": shipment.get("fragile", False)
                    }
                })
            
            # Add delivery location
            if shipment.get("destination"):
                locations.append({
                    "id": f"delivery_{shipment['id']}",
                    "type": "delivery",
                    "shipment_id": shipment["id"],
                    "latitude": shipment["destination"]["latitude"],
                    "longitude": shipment["destination"]["longitude"],
                    "address": shipment["destination"].get("address", ""),
                    "promised_at": shipment.get("promised_at"),
                    "service_level": shipment.get("service_level", "standard")
                })
        
        return {
            "locations": locations,
            "constraints": constraints or {},
            "optimization_goals": [
                "minimize_distance",
                "minimize_time",
                "respect_time_windows",
                "group_similar_shipments"
            ]
        }

    def _call_openai_optimization(self, route_data: Dict[str, Any]) -> str:
        """Call OpenAI API for route optimization"""
        
        prompt = f"""
        You are an expert logistics route optimizer. Analyze the following shipment data and provide an optimized route plan.

        Shipment Data:
        {json.dumps(route_data, indent=2)}

        Please provide a JSON response with the following structure:
        {{
            "optimized_sequence": [list of location IDs in optimal order],
            "total_distance_km": estimated total distance,
            "total_time_hours": estimated total time,
            "optimization_score": score from 0-100 (higher is better),
            "cost_savings": estimated cost savings percentage,
            "recommendations": [list of optimization recommendations],
            "risk_factors": [list of potential risks or challenges]
        }}

        Consider factors like:
        - Distance minimization
        - Time window constraints
        - Special handling requirements (hazmat, temperature, fragile)
        - Service level priorities
        - Traffic patterns
        - Fuel efficiency

        Provide only the JSON response, no additional text.
        """

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert logistics route optimizer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=2000
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error("OpenAI API call failed", error=str(e))
            raise AIProcessingError("Failed to get AI optimization") from e

    def _call_openai_eta_prediction(self, eta_data: Dict[str, Any]) -> str:
        """Call OpenAI API for ETA prediction"""
        
        prompt = f"""
        You are an expert logistics analyst. Predict the estimated time of arrival (ETA) based on the following data:

        Route Data:
        {json.dumps(eta_data, indent=2)}

        Please provide a JSON response with:
        {{
            "estimated_hours": number of hours for delivery,
            "confidence_level": confidence percentage (0-100),
            "factors_considered": [list of factors that influenced the prediction],
            "alternative_scenarios": {{
                "best_case_hours": best case scenario,
                "worst_case_hours": worst case scenario
            }},
            "recommendations": [suggestions for improving delivery time]
        }}

        Consider factors like:
        - Distance and route complexity
        - Traffic conditions
        - Weather conditions  
        - Time of day/week
        - Historical delivery patterns
        - Loading/unloading time

        Provide only the JSON response, no additional text.
        """

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert logistics analyst."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1000
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error("OpenAI ETA prediction failed", error=str(e))
            raise AIProcessingError("Failed to get AI ETA prediction") from e

    def _call_openai_pattern_analysis(self, pattern_data: Dict[str, Any]) -> str:
        """Call OpenAI API for pattern analysis"""
        
        prompt = f"""
        Analyze the following shipment patterns and identify optimization opportunities:

        Pattern Data:
        {json.dumps(pattern_data, indent=2)}

        Provide insights and recommendations in JSON format:
        {{
            "insights": [
                {{
                    "type": "insight_type",
                    "description": "insight description",
                    "impact": "high|medium|low"
                }}
            ],
            "recommendations": [
                {{
                    "action": "recommended action",
                    "expected_benefit": "expected benefit description",
                    "implementation_difficulty": "easy|medium|hard"
                }}
            ],
            "trends": [
                {{
                    "trend": "identified trend",
                    "direction": "increasing|decreasing|stable"
                }}
            ]
        }}
        """

        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a logistics data analyst."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1500
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error("OpenAI pattern analysis failed", error=str(e))
            raise AIProcessingError("Failed to get AI pattern analysis") from e

    def _parse_ai_response(self, response: str) -> Dict[str, Any]:
        """Parse and validate AI optimization response"""
        try:
            result = json.loads(response)
            
            # Validate required fields
            required_fields = ["optimized_sequence", "total_distance_km", "total_time_hours", "optimization_score"]
            for field in required_fields:
                if field not in result:
                    logger.warning(f"Missing field in AI response: {field}")
            
            return result
            
        except json.JSONDecodeError as e:
            logger.error("Failed to parse AI response", error=str(e), response=response)
            raise AIProcessingError("Invalid AI response format") from e

    def _parse_eta_response(self, response: str) -> Dict[str, Any]:
        """Parse ETA prediction response"""
        try:
            result = json.loads(response)
            return result
        except json.JSONDecodeError as e:
            logger.error("Failed to parse ETA response", error=str(e))
            raise AIProcessingError("Invalid ETA response format") from e

    def _parse_pattern_response(self, response: str) -> Dict[str, Any]:
        """Parse pattern analysis response"""
        try:
            result = json.loads(response)
            return result
        except json.JSONDecodeError as e:
            logger.error("Failed to parse pattern response", error=str(e))
            return {"insights": [], "recommendations": [], "trends": []}

    def _prepare_pattern_data(self, shipments: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Prepare data for pattern analysis"""
        return {
            "shipment_count": len(shipments),
            "shipments": shipments[-100:],  # Analyze last 100 shipments
            "analysis_date": datetime.utcnow().isoformat()
        }

    def _fallback_optimization(self, shipments: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Fallback optimization when AI fails"""
        return {
            "optimized_sequence": [f"pickup_{s['id']}" for s in shipments] + [f"delivery_{s['id']}" for s in shipments],
            "total_distance_km": len(shipments) * 25.0,  # Rough estimate
            "total_time_hours": len(shipments) * 1.5,
            "optimization_score": 60.0,  # Basic score
            "cost_savings": 0.0,
            "recommendations": ["Use AI optimization when available"],
            "risk_factors": ["Basic optimization used - may not be optimal"]
        }

    def _fallback_eta_calculation(
        self, 
        origin: Dict[str, float], 
        destination: Dict[str, float]
    ) -> Dict[str, Any]:
        """Basic ETA calculation fallback"""
        # Simple distance calculation and time estimation
        import math
        
        lat1, lon1 = origin["latitude"], origin["longitude"]
        lat2, lon2 = destination["latitude"], destination["longitude"]
        
        # Haversine formula for distance
        R = 6371  # Earth's radius in km
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = (math.sin(dlat/2)**2 + 
             math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2)
        c = 2 * math.asin(math.sqrt(a))
        distance = R * c
        
        # Estimate time (assuming 50 km/h average speed)
        estimated_hours = distance / 50.0
        
        return {
            "estimated_hours": round(estimated_hours, 2),
            "confidence_level": 70,
            "factors_considered": ["distance", "average_speed"],
            "alternative_scenarios": {
                "best_case_hours": round(estimated_hours * 0.8, 2),
                "worst_case_hours": round(estimated_hours * 1.5, 2)
            },
            "recommendations": ["Enable AI prediction for more accurate ETAs"]
        }
