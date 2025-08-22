# API Specification - FreightPilot IQ

This document provides comprehensive API specifications for the FreightPilot IQ logistics management system.

## Base URL

- **Development**: `http://localhost:8000`
- **Staging**: `https://api-staging.freightpilot.ai`
- **Production**: `https://api.freightpilot.ai`

## Authentication

All API endpoints require authentication using JWT tokens, except for public endpoints.

### Authentication Flow

1. **Login**: `POST /api/v1/auth/login`
2. **Refresh Token**: `POST /api/v1/auth/refresh`
3. **Logout**: `POST /api/v1/auth/logout`

### Headers

```
Authorization: Bearer <access_token>
Content-Type: application/json
```

## API Endpoints

### Authentication Endpoints

#### POST /api/v1/auth/login
Authenticate user and return access/refresh tokens.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 900,
  "user": {
    "id": "user_123",
    "email": "user@example.com",
    "name": "John Doe",
    "role": "planner",
    "account_id": "account_456"
  }
}
```

#### POST /api/v1/auth/refresh
Refresh access token using refresh token.

**Request Body:**
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

#### POST /api/v1/auth/logout
Logout user and invalidate tokens.

### Shipment Endpoints

#### GET /api/v1/shipments
Get list of shipments with filtering and pagination.

**Query Parameters:**
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)
- `status`: Filter by status (planned, active, completed, delayed, exception)
- `account_id`: Filter by account
- `date_from`: Filter by date range start
- `date_to`: Filter by date range end
- `origin`: Filter by origin facility
- `destination`: Filter by destination facility

**Response:**
```json
{
  "items": [
    {
      "id": "shipment_123",
      "account_id": "account_456",
      "origin_id": "facility_789",
      "destination_id": "facility_101",
      "service_level": "express",
      "weight_kg": 500.0,
      "volume_cbm": 2.5,
      "hazmat_flag": false,
      "promised_at": "2024-01-15T14:00:00Z",
      "status": "active",
      "created_at": "2024-01-10T10:00:00Z",
      "updated_at": "2024-01-10T10:00:00Z"
    }
  ],
  "total": 150,
  "page": 1,
  "limit": 20,
  "pages": 8
}
```

#### POST /api/v1/shipments
Create a new shipment.

**Request Body:**
```json
{
  "origin_id": "facility_789",
  "destination_id": "facility_101",
  "service_level": "express",
  "weight_kg": 500.0,
  "volume_cbm": 2.5,
  "hazmat_flag": false,
  "promised_at": "2024-01-15T14:00:00Z",
  "stops": [
    {
      "facility_id": "facility_789",
      "window_start": "2024-01-15T08:00:00Z",
      "window_end": "2024-01-15T10:00:00Z",
      "sequence": 1
    },
    {
      "facility_id": "facility_101",
      "window_start": "2024-01-15T14:00:00Z",
      "window_end": "2024-01-15T16:00:00Z",
      "sequence": 2
    }
  ]
}
```

#### GET /api/v1/shipments/{shipment_id}
Get shipment details by ID.

#### PATCH /api/v1/shipments/{shipment_id}
Update shipment details.

#### DELETE /api/v1/shipments/{shipment_id}
Delete shipment (soft delete).

### Route Optimization Endpoints

#### POST /api/v1/routes/optimize
Optimize routes for given shipments.

**Request Body:**
```json
{
  "shipment_ids": ["shipment_123", "shipment_124"],
  "constraints": {
    "time_windows": true,
    "driver_hos": true,
    "vehicle_capacity": true,
    "weather_conditions": true,
    "traffic_conditions": true
  },
  "optimization_type": "multi_stop",
  "preferences": {
    "cost_weight": 0.4,
    "time_weight": 0.3,
    "distance_weight": 0.3
  }
}
```

**Response:**
```json
{
  "route_id": "route_456",
  "vehicle_id": "vehicle_789",
  "driver_id": "driver_101",
  "stops": [
    {
      "facility_id": "facility_789",
      "eta": "2024-01-15T08:30:00Z",
      "etd": "2024-01-15T09:00:00Z",
      "sequence": 1
    }
  ],
  "total_distance_km": 150.5,
  "total_cost": 250.0,
  "estimated_duration_hours": 3.5,
  "optimization_score": 0.85
}
```

#### GET /api/v1/routes/{route_id}
Get route details and current status.

#### PATCH /api/v1/routes/{route_id}/reoptimize
Re-optimize existing route with new constraints.

### ETA Prediction Endpoints

#### GET /api/v1/eta/{entity_type}/{entity_id}
Get ETA prediction for shipment, route, or vehicle.

**Path Parameters:**
- `entity_type`: shipment, route, or vehicle
- `entity_id`: ID of the entity

**Response:**
```json
{
  "entity_id": "shipment_123",
  "entity_type": "shipment",
  "predicted_eta": "2024-01-15T14:30:00Z",
  "confidence_score": 0.85,
  "risk_level": "low",
  "risk_factors": [
    {
      "factor": "weather",
      "impact": "minor",
      "description": "Light rain expected"
    }
  ],
  "historical_accuracy": 0.92,
  "updated_at": "2024-01-10T10:00:00Z"
}
```

#### POST /api/v1/eta/batch
Get ETA predictions for multiple entities.

### Tendering Endpoints

#### POST /api/v1/tenders/create
Create tender for shipment.

**Request Body:**
```json
{
  "shipment_id": "shipment_123",
  "carriers": ["carrier_456", "carrier_789"],
  "expires_at": "2024-01-11T10:00:00Z",
  "requirements": {
    "equipment_type": "dry_van",
    "temperature_controlled": false,
    "hazmat_certified": false
  }
}
```

#### GET /api/v1/tenders/{tender_id}
Get tender details and responses.

#### POST /api/v1/tenders/{tender_id}/respond
Submit tender response (for carriers).

**Request Body:**
```json
{
  "carrier_id": "carrier_456",
  "price": 250.0,
  "eta": "2024-01-15T14:00:00Z",
  "vehicle_id": "vehicle_789",
  "driver_id": "driver_101"
}
```

### Analytics Endpoints

#### GET /api/v1/analytics/kpis
Get key performance indicators.

**Query Parameters:**
- `date_from`: Start date for analytics
- `date_to`: End date for analytics
- `account_id`: Account ID for filtering

**Response:**
```json
{
  "on_time_performance": 0.92,
  "cost_per_km": 1.65,
  "average_dwell_time_hours": 2.3,
  "exception_rate": 0.08,
  "tender_acceptance_rate": 0.85,
  "eta_accuracy": 0.89,
  "total_shipments": 1250,
  "total_distance_km": 45000,
  "total_cost": 74250.0
}
```

#### GET /api/v1/analytics/trends
Get trend analysis data.

#### GET /api/v1/analytics/facilities/{facility_id}/dwell-profile
Get facility dwell time profile.

### Exception Handling Endpoints

#### GET /api/v1/exceptions
Get list of exceptions with filtering.

**Query Parameters:**
- `severity`: low, medium, high, critical
- `status`: open, in_progress, resolved
- `date_from`: Filter by date range
- `date_to`: Filter by date range

#### POST /api/v1/exceptions/{exception_id}/resolve
Resolve exception with action taken.

**Request Body:**
```json
{
  "action_taken": "rerouted_shipment",
  "notes": "Shipment rerouted due to weather conditions",
  "resolution_time_minutes": 45
}
```

### WebSocket Endpoints

#### WebSocket Connection
Connect to real-time updates: `ws://localhost:8000/api/v1/ws`

**Topics:**
- `shipments` - Shipment status updates
- `routes` - Route optimization updates
- `positions` - Vehicle position updates
- `exceptions` - Exception alerts
- `tenders` - Tender updates

**Message Format:**
```json
{
  "topic": "shipments",
  "event": "status_changed",
  "data": {
    "shipment_id": "shipment_123",
    "status": "delayed",
    "reason": "weather_conditions"
  },
  "timestamp": "2024-01-10T10:00:00Z"
}
```

## Error Responses

All error responses follow a consistent format:

```json
{
  "error": {
    "code": 400,
    "message": "Validation error",
    "type": "validation_error",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      }
    ]
  }
}
```

### Common HTTP Status Codes

- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `422` - Validation Error
- `429` - Rate Limited
- `500` - Internal Server Error

## Rate Limiting

- **Standard endpoints**: 100 requests per minute
- **Optimization endpoints**: 10 requests per minute
- **Analytics endpoints**: 50 requests per minute

Rate limit headers:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1642345678
```

## Pagination

All list endpoints support pagination with the following parameters:

- `page`: Page number (1-based)
- `limit`: Items per page (1-100)

Response includes pagination metadata:
```json
{
  "items": [...],
  "total": 150,
  "page": 1,
  "limit": 20,
  "pages": 8
}
```

## Filtering and Sorting

Most endpoints support filtering and sorting:

**Filtering:**
- Use query parameters for simple filters
- Use `filter` parameter for complex filters (JSON format)

**Sorting:**
- Use `sort` parameter: `sort=created_at:desc`
- Multiple fields: `sort=status:asc,created_at:desc`

## Data Models

### Shipment Model
```json
{
  "id": "string",
  "account_id": "string",
  "origin_id": "string",
  "destination_id": "string",
  "service_level": "string",
  "weight_kg": "number",
  "volume_cbm": "number",
  "hazmat_flag": "boolean",
  "promised_at": "datetime",
  "status": "string",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### Route Model
```json
{
  "id": "string",
  "vehicle_id": "string",
  "driver_id": "string",
  "date": "date",
  "cost_estimate": "number",
  "distance_km": "number",
  "status": "string",
  "stops": "array",
  "created_at": "datetime"
}
```

### User Model
```json
{
  "id": "string",
  "account_id": "string",
  "email": "string",
  "name": "string",
  "role": "string",
  "permissions": "array",
  "created_at": "datetime"
}
```

## SDK and Client Libraries

Official client libraries are available for:
- JavaScript/TypeScript
- Python
- Java
- .NET

## Webhook Integration

Configure webhooks for real-time notifications:

**Webhook URL**: `POST /api/v1/webhooks/{webhook_id}`

**Events**: shipment_created, shipment_updated, route_optimized, exception_raised

**Signature Verification**: Use HMAC-SHA256 for webhook signature verification.

This API specification provides a comprehensive interface for integrating with the FreightPilot IQ logistics management system.
