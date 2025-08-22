"""
WebSocket endpoint for FreightPilot IQ
"""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from typing import List, Dict, Any
import json
import asyncio
from datetime import datetime

from app.core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)

# Store active connections with user context
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, List[WebSocket]] = {}
        self.user_connections: Dict[str, str] = {}  # websocket -> user_id mapping

    async def connect(self, websocket: WebSocket, user_id: str):
        """Accept WebSocket connection and associate with user"""
        await websocket.accept()
        
        if user_id not in self.active_connections:
            self.active_connections[user_id] = []
        
        self.active_connections[user_id].append(websocket)
        self.user_connections[id(websocket)] = user_id
        
        logger.info("WebSocket connected", user_id=user_id)

    def disconnect(self, websocket: WebSocket):
        """Remove WebSocket connection"""
        ws_id = id(websocket)
        if ws_id in self.user_connections:
            user_id = self.user_connections[ws_id]
            
            if user_id in self.active_connections:
                if websocket in self.active_connections[user_id]:
                    self.active_connections[user_id].remove(websocket)
                
                # Clean up empty user connection lists
                if not self.active_connections[user_id]:
                    del self.active_connections[user_id]
            
            del self.user_connections[ws_id]
            logger.info("WebSocket disconnected", user_id=user_id)

    async def send_personal_message(self, message: Dict[str, Any], user_id: str):
        """Send message to specific user"""
        if user_id in self.active_connections:
            message_str = json.dumps({
                **message,
                "timestamp": datetime.utcnow().isoformat(),
                "type": message.get("type", "notification")
            })
            
            # Send to all connections for this user
            broken_connections = []
            for connection in self.active_connections[user_id]:
                try:
                    await connection.send_text(message_str)
                except:
                    broken_connections.append(connection)
            
            # Remove broken connections
            for broken in broken_connections:
                self.disconnect(broken)

    async def broadcast_to_account(self, message: Dict[str, Any], account_id: str):
        """Broadcast message to all users in an account"""
        # In a real implementation, you'd query users by account_id
        # For now, broadcast to all connected users
        await self.broadcast_message(message)

    async def broadcast_message(self, message: Dict[str, Any]):
        """Broadcast message to all connected clients"""
        message_str = json.dumps({
            **message,
            "timestamp": datetime.utcnow().isoformat(),
            "type": message.get("type", "broadcast")
        })
        
        broken_connections = []
        for user_id, connections in self.active_connections.items():
            for connection in connections:
                try:
                    await connection.send_text(message_str)
                except:
                    broken_connections.append(connection)
        
        # Remove broken connections
        for broken in broken_connections:
            self.disconnect(broken)

    async def send_shipment_update(self, shipment_data: Dict[str, Any], user_id: str):
        """Send shipment status update"""
        message = {
            "type": "shipment_update",
            "data": shipment_data,
            "message": f"Shipment {shipment_data.get('tracking_number')} status updated"
        }
        await self.send_personal_message(message, user_id)

    async def send_route_update(self, route_data: Dict[str, Any], user_id: str):
        """Send route optimization update"""
        message = {
            "type": "route_update",
            "data": route_data,
            "message": f"Route {route_data.get('id')} has been updated"
        }
        await self.send_personal_message(message, user_id)

    async def send_alert(self, alert_data: Dict[str, Any], user_id: str):
        """Send alert/exception notification"""
        message = {
            "type": "alert",
            "severity": alert_data.get("severity", "info"),
            "data": alert_data,
            "message": alert_data.get("message", "New alert")
        }
        await self.send_personal_message(message, user_id)

# Global connection manager instance
manager = ConnectionManager()

@router.websocket("/")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time updates"""
    # TODO: Add proper authentication for WebSocket
    # For now, use a default user_id - in production, extract from token
    user_id = "default_user"  # This should come from JWT token validation
    
    await manager.connect(websocket, user_id)
    
    try:
        # Send welcome message
        await manager.send_personal_message({
            "type": "connection",
            "message": "Connected to FreightPilot IQ real-time updates",
            "user_id": user_id
        }, user_id)
        
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            
            try:
                message = json.loads(data)
                message_type = message.get("type", "unknown")
                
                # Handle different message types
                if message_type == "ping":
                    await manager.send_personal_message({
                        "type": "pong",
                        "message": "Connection alive"
                    }, user_id)
                
                elif message_type == "subscribe":
                    # Handle subscription to specific updates
                    subscription_type = message.get("subscription_type")
                    await manager.send_personal_message({
                        "type": "subscription_confirmed",
                        "subscription_type": subscription_type,
                        "message": f"Subscribed to {subscription_type} updates"
                    }, user_id)
                
                elif message_type == "location_update":
                    # Handle location updates from mobile clients
                    location_data = message.get("data", {})
                    # TODO: Process location update and broadcast to relevant users
                    logger.info("Location update received", user_id=user_id, data=location_data)
                
                else:
                    # Echo unknown messages
                    await manager.send_personal_message({
                        "type": "echo",
                        "original_message": message,
                        "message": "Message received"
                    }, user_id)
                    
            except json.JSONDecodeError:
                await manager.send_personal_message({
                    "type": "error",
                    "message": "Invalid JSON format"
                }, user_id)
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)

# Utility functions for other services to send WebSocket messages
async def notify_shipment_update(shipment_data: Dict[str, Any], user_id: str):
    """Notify about shipment updates"""
    await manager.send_shipment_update(shipment_data, user_id)

async def notify_route_update(route_data: Dict[str, Any], user_id: str):
    """Notify about route updates"""
    await manager.send_route_update(route_data, user_id)

async def notify_alert(alert_data: Dict[str, Any], user_id: str):
    """Send alert notification"""
    await manager.send_alert(alert_data, user_id)

async def broadcast_system_message(message: str, severity: str = "info"):
    """Broadcast system-wide message"""
    await manager.broadcast_message({
        "type": "system_message",
        "severity": severity,
        "message": message
    })