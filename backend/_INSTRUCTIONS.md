# Backend Development Instructions - FreightPilot IQ

## 🎯 Overview
This directory contains the FastAPI backend application for FreightPilot IQ. The application uses Python 3.10+, SQLAlchemy 2.0, PostgreSQL with pgvector, and Redis for caching.

## 📁 Directory Structure

### Core Files (DO NOT MODIFY)
- `main.py` - FastAPI application entry point
- `requirements.txt` - Python dependencies
- `app/core/config.py` - Application configuration

### App Directory (`app/`)

#### Core Modules (`app/core/`)
```
app/core/
├── __init__.py
├── config.py                 # ✅ COMPLETED - Application settings
├── database.py               # TODO: Create database connection and session
├── redis.py                  # TODO: Create Redis connection
├── celery.py                 # TODO: Create Celery configuration
├── logging.py                # TODO: Create logging configuration
├── security.py               # TODO: Create security utilities
└── exceptions.py             # TODO: Create custom exceptions
```

#### API Routes (`app/api/`)
```
app/api/
├── __init__.py
├── deps.py                   # TODO: Create dependency injection
└── v1/                       # API version 1
    ├── __init__.py
    ├── api.py                # TODO: Create main API router
    ├── auth.py               # TODO: Create authentication endpoints
    ├── shipments.py          # TODO: Create shipment endpoints
    ├── routes.py             # TODO: Create route optimization endpoints
    ├── tenders.py            # TODO: Create tendering endpoints
    ├── analytics.py          # TODO: Create analytics endpoints
    └── websocket.py          # TODO: Create WebSocket endpoints
```

#### Database Models (`app/models/`)
```
app/models/
├── __init__.py
├── user.py                   # TODO: Create user model
├── account.py                # TODO: Create account model
├── shipment.py               # TODO: Create shipment model
├── route.py                  # TODO: Create route model
├── facility.py               # TODO: Create facility model
├── vehicle.py                # TODO: Create vehicle model
├── driver.py                 # TODO: Create driver model
├── tender.py                 # TODO: Create tender model
├── event.py                  # TODO: Create event model
└── embedding.py              # TODO: Create vector embeddings model
```

#### Pydantic Schemas (`app/schemas/`)
```
app/schemas/
├── __init__.py
├── user.py                   # TODO: Create user schemas
├── shipment.py               # TODO: Create shipment schemas
├── route.py                  # TODO: Create route schemas
├── tender.py                 # TODO: Create tender schemas
├── analytics.py              # TODO: Create analytics schemas
└── common.py                 # TODO: Create common schemas
```

#### Business Logic Services (`app/services/`)
```
app/services/
├── __init__.py
├── auth.py                   # TODO: Create authentication service
├── shipment.py               # TODO: Create shipment service
├── route_optimization.py     # TODO: Create route optimization service
├── eta_prediction.py         # TODO: Create ETA prediction service
├── tendering.py              # TODO: Create tendering service
├── tracking.py               # TODO: Create tracking service
├── playbooks.py              # TODO: Create autonomous playbooks service
├── analytics.py              # TODO: Create analytics service
└── notifications.py          # TODO: Create notification service
```

#### AI and ML Modules (`app/ai/`)
```
app/ai/
├── __init__.py
├── llm.py                    # TODO: Create LLM integration
├── embeddings.py             # TODO: Create vector embeddings
├── optimization.py           # TODO: Create route optimization algorithms
├── prediction.py             # TODO: Create ETA prediction models
└── playbooks.py              # TODO: Create AI playbook execution
```

#### External Integrations (`app/integrations/`)
```
app/integrations/
├── __init__.py
├── mapbox.py                 # TODO: Create Mapbox integration
├── telematics.py             # TODO: Create telematics providers
├── carriers.py               # TODO: Create carrier APIs
├── weather.py                # TODO: Create weather service
├── email.py                  # TODO: Create email service
└── sms.py                    # TODO: Create SMS service
```

#### Background Tasks (`app/tasks/`)
```
app/tasks/
├── __init__.py
├── optimization.py           # TODO: Create route optimization tasks
├── notifications.py          # TODO: Create notification tasks
├── analytics.py              # TODO: Create analytics processing tasks
└── maintenance.py            # TODO: Create maintenance tasks
```

#### Utility Functions (`app/utils/`)
```
app/utils/
├── __init__.py
├── geospatial.py             # TODO: Create geospatial utilities
├── datetime.py               # TODO: Create date/time utilities
├── validation.py             # TODO: Create validation utilities
└── formatting.py             # TODO: Create data formatting utilities
```

## 🗄️ Database Schema

### Core Tables
- `accounts` - Account information
- `users` - User accounts and authentication
- `facilities` - Warehouse and distribution centers
- `vehicles` - Fleet vehicles
- `drivers` - Driver information
- `shipments` - Shipment data
- `stops` - Route stops
- `routes` - Optimized routes
- `route_stops` - Route stop sequences
- `positions` - Vehicle GPS positions (partitioned)
- `events` - System events (partitioned)
- `tenders` - Carrier tendering
- `embeddings` - Vector embeddings for AI
- `alerts` - Exception alerts

### Vector Database
- Use pgvector for similarity search
- Embedding dimension: 768
- Index type: HNSW for fast approximate search

## 🔧 Development Guidelines

### Code Structure
1. Use type hints for all functions
2. Implement proper error handling
3. Use Pydantic for data validation
4. Follow FastAPI best practices
5. Implement proper logging

### Database Operations
1. Use SQLAlchemy 2.0 async session
2. Implement proper connection pooling
3. Use database transactions for data integrity
4. Implement soft deletes where appropriate
5. Use database indexes for performance

### API Design
1. Follow RESTful principles
2. Implement proper HTTP status codes
3. Use consistent error response format
4. Implement rate limiting
5. Add proper API documentation

### Security
1. Implement JWT authentication
2. Use password hashing (bcrypt)
3. Implement role-based access control
4. Validate all inputs
5. Use HTTPS in production

### Performance
1. Use Redis for caching
2. Implement database query optimization
3. Use background tasks for heavy operations
4. Implement connection pooling
5. Monitor API response times

## 🚀 Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   ```

3. Set up database:
   ```bash
   # Create database
   createdb freightpilot
   
   # Run migrations
   alembic upgrade head
   ```

4. Start development server:
   ```bash
   uvicorn main:app --reload
   ```

5. Run tests:
   ```bash
   pytest
   ```

## 📝 TODO Checklist

### High Priority
- [ ] Create database models and migrations
- [ ] Implement authentication system
- [ ] Create basic CRUD endpoints
- [ ] Set up Redis and Celery
- [ ] Implement WebSocket support
- [ ] Create basic AI integration

### Medium Priority
- [ ] Implement route optimization algorithms
- [ ] Create ETA prediction models
- [ ] Implement tendering system
- [ ] Create analytics endpoints
- [ ] Add external service integrations

### Low Priority
- [ ] Implement advanced AI features
- [ ] Add comprehensive testing
- [ ] Implement monitoring and logging
- [ ] Add performance optimizations
- [ ] Create deployment scripts

## 🔗 API Endpoints to Implement

### Authentication
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/refresh` - Refresh token
- `POST /api/v1/auth/logout` - User logout

### Shipments
- `GET /api/v1/shipments` - List shipments
- `POST /api/v1/shipments` - Create shipment
- `GET /api/v1/shipments/{id}` - Get shipment
- `PATCH /api/v1/shipments/{id}` - Update shipment
- `DELETE /api/v1/shipments/{id}` - Delete shipment

### Route Optimization
- `POST /api/v1/routes/optimize` - Optimize routes
- `GET /api/v1/routes/{id}` - Get route
- `PATCH /api/v1/routes/{id}/reoptimize` - Re-optimize route

### ETA Prediction
- `GET /api/v1/eta/{entity_type}/{id}` - Get ETA
- `POST /api/v1/eta/batch` - Batch ETA predictions

### Tendering
- `POST /api/v1/tenders/create` - Create tender
- `GET /api/v1/tenders/{id}` - Get tender
- `POST /api/v1/tenders/{id}/respond` - Respond to tender

### Analytics
- `GET /api/v1/analytics/kpis` - Get KPIs
- `GET /api/v1/analytics/trends` - Get trends
- `GET /api/v1/analytics/facilities/{id}/dwell-profile` - Get dwell profile

### WebSocket
- `ws://localhost:8000/api/v1/ws` - Real-time updates

## 🔒 Security Considerations

1. **Authentication**: JWT tokens with refresh mechanism
2. **Authorization**: Role-based access control (RBAC)
3. **Input Validation**: Pydantic schemas for all inputs
4. **Rate Limiting**: Implement per-user and per-endpoint limits
5. **CORS**: Configure allowed origins
6. **HTTPS**: Enforce HTTPS in production
7. **Secrets**: Use environment variables for sensitive data

## 📊 Performance Targets

- **API Response Time**: < 300ms (p95)
- **WebSocket Latency**: < 200ms
- **Database Query Time**: < 100ms
- **Cache Hit Rate**: > 90%
- **Uptime**: > 99.9%

## 🧪 Testing Strategy

1. **Unit Tests**: Test individual functions and classes
2. **Integration Tests**: Test API endpoints
3. **Database Tests**: Test database operations
4. **Performance Tests**: Load testing with k6
5. **Security Tests**: Test authentication and authorization

## 📈 Monitoring and Logging

1. **Application Logs**: Structured logging with JSON format
2. **Performance Metrics**: Prometheus metrics
3. **Error Tracking**: Sentry integration
4. **Health Checks**: Health check endpoints
5. **Audit Logs**: Track user actions

## 🔗 Related Files

- `docs/API_SPEC.md` - API documentation
- `docs/CLAUDE.md` - AI collaboration guidelines
- `frontend/` - Frontend application

## 📞 Support

For questions or issues, refer to:
1. `docs/CLAUDE.md` for AI collaboration guidelines
2. `docs/API_SPEC.md` for API documentation
3. Project maintainers for technical questions
