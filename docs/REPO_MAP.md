# Repository Map - FreightPilot IQ

This document provides a comprehensive overview of the FreightPilot IQ repository structure, explaining the purpose and organization of each folder and file.

## 📁 Root Directory Structure

```
ai-intelligent-logistics-management-system/
├── frontend/                 # Next.js 14 frontend application
├── backend/                  # FastAPI backend application
├── docs/                     # Project documentation
├── scripts/                  # Development and deployment scripts
├── .github/                  # GitHub Actions CI/CD workflows
├── PROJECT_BRIEF.md          # Complete project requirements and specifications
├── README.md                 # Main project readme
└── docker-compose.yml        # Local development environment
```

## 🎨 Frontend Structure (`frontend/`)

### Core Application Files
- `package.json` - Dependencies and scripts for Next.js application
- `next.config.js` - Next.js configuration with optimizations
- `tailwind.config.js` - Tailwind CSS configuration with custom design tokens
- `tsconfig.json` - TypeScript configuration
- `postcss.config.js` - PostCSS configuration for Tailwind

### App Directory (`app/`)
```
app/
├── globals.css              # Global styles and CSS variables
├── layout.tsx               # Root layout with providers
├── page.tsx                 # Landing page
├── (auth)/                  # Authentication routes group
│   ├── login/
│   ├── register/
│   └── forgot-password/
├── (dashboard)/             # Protected dashboard routes
│   ├── control-tower/       # Main control tower view
│   ├── route-planner/       # Route optimization interface
│   ├── tender-board/        # Carrier tendering interface
│   ├── exception-workbench/ # Exception handling interface
│   ├── analytics/           # Analytics and reporting
│   └── settings/            # User and account settings
└── api/                     # API routes (if needed)
```

### Components Directory (`components/`)
```
components/
├── ui/                      # Reusable UI components (shadcn/ui)
│   ├── button.tsx
│   ├── card.tsx
│   ├── dialog.tsx
│   ├── form.tsx
│   ├── input.tsx
│   ├── select.tsx
│   ├── table.tsx
│   ├── toast.tsx
│   └── ...
├── providers/               # Context providers
│   ├── theme-provider.tsx
│   ├── auth-provider.tsx
│   └── websocket-provider.tsx
├── features/                # Feature-specific components
│   ├── control-tower/
│   ├── route-planner/
│   ├── tender-board/
│   ├── exception-workbench/
│   ├── analytics/
│   └── maps/
├── layout/                  # Layout components
│   ├── header.tsx
│   ├── sidebar.tsx
│   ├── navigation.tsx
│   └── footer.tsx
└── common/                  # Common utility components
    ├── loading.tsx
    ├── error-boundary.tsx
    ├── status-badge.tsx
    └── ...
```

### Utilities and Hooks (`lib/` and `hooks/`)
```
lib/
├── utils.ts                 # Utility functions
├── validations.ts           # Zod validation schemas
├── api.ts                   # API client configuration
├── websocket.ts             # WebSocket client
├── maps.ts                  # Mapbox integration
└── constants.ts             # Application constants

hooks/
├── use-auth.ts              # Authentication hook
├── use-websocket.ts         # WebSocket hook
├── use-maps.ts              # Maps integration hook
├── use-shipments.ts         # Shipment data hook
├── use-routes.ts            # Route data hook
└── ...
```

### Types and Interfaces (`types/`)
```
types/
├── auth.ts                  # Authentication types
├── shipment.ts              # Shipment-related types
├── route.ts                 # Route optimization types
├── tender.ts                # Tendering types
├── analytics.ts             # Analytics types
├── api.ts                   # API response types
└── common.ts                # Common shared types
```

## 🔧 Backend Structure (`backend/`)

### Core Application Files
- `main.py` - FastAPI application entry point
- `requirements.txt` - Python dependencies
- `alembic.ini` - Database migration configuration
- `pyproject.toml` - Python project configuration

### App Directory (`app/`)
```
app/
├── __init__.py
├── main.py                  # Application factory
├── core/                    # Core application modules
│   ├── __init__.py
│   ├── config.py            # Application settings
│   ├── database.py          # Database connection and session
│   ├── redis.py             # Redis connection
│   ├── celery.py            # Celery configuration
│   ├── logging.py           # Logging configuration
│   ├── security.py          # Security utilities
│   └── exceptions.py        # Custom exceptions
├── api/                     # API routes
│   ├── __init__.py
│   ├── deps.py              # Dependency injection
│   └── v1/                  # API version 1
│       ├── __init__.py
│       ├── api.py           # Main API router
│       ├── auth.py          # Authentication endpoints
│       ├── shipments.py     # Shipment endpoints
│       ├── routes.py        # Route optimization endpoints
│       ├── tenders.py       # Tendering endpoints
│       ├── analytics.py     # Analytics endpoints
│       └── websocket.py     # WebSocket endpoints
├── models/                  # SQLAlchemy models
│   ├── __init__.py
│   ├── user.py              # User model
│   ├── account.py           # Account model
│   ├── shipment.py          # Shipment model
│   ├── route.py             # Route model
│   ├── facility.py          # Facility model
│   ├── vehicle.py           # Vehicle model
│   ├── driver.py            # Driver model
│   ├── tender.py            # Tender model
│   ├── event.py             # Event model
│   └── embedding.py         # Vector embeddings model
├── schemas/                 # Pydantic schemas
│   ├── __init__.py
│   ├── user.py              # User schemas
│   ├── shipment.py          # Shipment schemas
│   ├── route.py             # Route schemas
│   ├── tender.py            # Tender schemas
│   ├── analytics.py         # Analytics schemas
│   └── common.py            # Common schemas
├── services/                # Business logic services
│   ├── __init__.py
│   ├── auth.py              # Authentication service
│   ├── shipment.py          # Shipment service
│   ├── route_optimization.py # Route optimization service
│   ├── eta_prediction.py    # ETA prediction service
│   ├── tendering.py         # Tendering service
│   ├── tracking.py          # Tracking service
│   ├── playbooks.py         # Autonomous playbooks service
│   ├── analytics.py         # Analytics service
│   └── notifications.py     # Notification service
├── ai/                      # AI and ML modules
│   ├── __init__.py
│   ├── llm.py               # LLM integration
│   ├── embeddings.py        # Vector embeddings
│   ├── optimization.py      # Route optimization algorithms
│   ├── prediction.py        # ETA prediction models
│   └── playbooks.py         # AI playbook execution
├── integrations/            # External service integrations
│   ├── __init__.py
│   ├── mapbox.py            # Mapbox integration
│   ├── telematics.py        # Telematics providers
│   ├── carriers.py          # Carrier APIs
│   ├── weather.py           # Weather service
│   ├── email.py             # Email service
│   └── sms.py               # SMS service
├── tasks/                   # Celery background tasks
│   ├── __init__.py
│   ├── optimization.py      # Route optimization tasks
│   ├── notifications.py     # Notification tasks
│   ├── analytics.py         # Analytics processing tasks
│   └── maintenance.py       # Maintenance tasks
└── utils/                   # Utility functions
    ├── __init__.py
    ├── geospatial.py        # Geospatial utilities
    ├── datetime.py          # Date/time utilities
    ├── validation.py        # Validation utilities
    └── formatting.py        # Data formatting utilities
```

### Database Migrations (`alembic/`)
```
alembic/
├── versions/                # Migration files
├── env.py                   # Alembic environment
├── script.py.mako           # Migration template
└── README                   # Migration documentation
```

### Tests (`tests/`)
```
tests/
├── __init__.py
├── conftest.py              # Test configuration
├── test_api/                # API tests
├── test_services/           # Service tests
├── test_models/             # Model tests
├── test_integrations/       # Integration tests
└── fixtures/                # Test data fixtures
```

## 📚 Documentation (`docs/`)

- `REPO_MAP.md` - This file, repository structure overview
- `API_SPEC.md` - API documentation and specifications
- `CLAUDE.md` - AI collaboration guidelines and rules
- `PROMPT_DECLARATION.md` - Project requirements and specifications
- `DEPLOYMENT.md` - Deployment instructions
- `DEVELOPMENT.md` - Development setup and guidelines

## 🚀 Scripts (`scripts/`)

- `dev.sh` - Development environment startup
- `build.sh` - Production build script
- `deploy.sh` - Deployment script
- `test.sh` - Test execution script
- `migrate.sh` - Database migration script

## 🔄 CI/CD (`.github/`)

- `workflows/ci.yml` - Continuous integration workflow
- `workflows/deploy.yml` - Deployment workflow
- `workflows/test.yml` - Testing workflow

## 🐳 Docker Configuration

- `docker-compose.yml` - Local development environment
- `Dockerfile.frontend` - Frontend container
- `Dockerfile.backend` - Backend container
- `docker-compose.prod.yml` - Production environment

## 📋 Key Files and Their Purposes

### Frontend Key Files
- `frontend/app/layout.tsx` - Root layout with providers and global configuration
- `frontend/app/page.tsx` - Landing page with product information
- `frontend/components/ui/` - Reusable UI components (shadcn/ui)
- `frontend/lib/api.ts` - API client configuration and utilities
- `frontend/types/` - TypeScript type definitions

### Backend Key Files
- `backend/main.py` - FastAPI application entry point
- `backend/app/core/config.py` - Application configuration and settings
- `backend/app/api/v1/api.py` - Main API router configuration
- `backend/app/models/` - SQLAlchemy database models
- `backend/app/services/` - Business logic implementation
- `backend/app/ai/` - AI and machine learning modules

### Configuration Files
- `frontend/.env.example` - Frontend environment variables template
- `backend/.env.example` - Backend environment variables template
- `frontend/tailwind.config.js` - Tailwind CSS configuration
- `backend/alembic.ini` - Database migration configuration

## 🎯 Development Workflow

1. **Frontend Development**: Work in `frontend/` directory
   - Components in `components/`
   - Pages in `app/`
   - Utilities in `lib/`
   - Types in `types/`

2. **Backend Development**: Work in `backend/` directory
   - API endpoints in `app/api/`
   - Business logic in `app/services/`
   - Database models in `app/models/`
   - AI features in `app/ai/`

3. **Database Changes**: Use Alembic migrations
   - Create migrations: `alembic revision --autogenerate`
   - Apply migrations: `alembic upgrade head`

4. **Testing**: Run tests in respective directories
   - Frontend: `npm test`
   - Backend: `pytest`

## 🔒 Security and Best Practices

- Environment variables for sensitive data
- Input validation with Pydantic schemas
- Authentication and authorization middleware
- Rate limiting and CORS configuration
- Secure headers and HTTPS enforcement
- Database connection pooling and optimization

This structure provides a scalable, maintainable foundation for the FreightPilot IQ logistics management system, with clear separation of concerns and modular architecture.
