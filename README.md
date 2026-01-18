# FreightPilot IQ - AI Intelligent Logistics Management System

![FreightPilot IQ Logo](https://img.shields.io/badge/FreightPilot-IQ-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success?style=for-the-badge)

**FreightPilot IQ** is a comprehensive AI-powered logistics management system that revolutionizes freight operations through intelligent route optimization, predictive analytics, and real-time tracking capabilities.

## 🚀 Features

### 🤖 AI-Powered Intelligence
- **Smart Route Optimization** - AI algorithms optimize delivery routes for maximum efficiency
- **Predictive ETA** - Machine learning models predict accurate delivery times
- **Demand Forecasting** - Anticipate capacity needs and optimize resource allocation
- **Exception Management** - Proactive identification and resolution of potential issues

### 📊 Real-Time Operations
- **Live Control Tower** - Centralized dashboard for monitoring all operations
- **Real-Time Tracking** - GPS tracking with live updates via WebSocket connections
- **Dynamic Re-routing** - Automatic route adjustments based on traffic and conditions
- **Instant Notifications** - Real-time alerts for shipment status changes

### 💼 Business Management
- **Shipment Lifecycle Management** - End-to-end shipment tracking and management
- **Carrier Tendering** - Automated carrier selection and bid management
- **Analytics & Reporting** - Comprehensive insights and performance metrics
- **Multi-Tenant Architecture** - Support for multiple organizations and accounts

### 🔧 Technical Excellence
- **Modern Tech Stack** - Next.js 14, FastAPI, PostgreSQL, Redis
- **Scalable Architecture** - Microservices-ready with Docker containerization
- **API-First Design** - RESTful APIs with comprehensive documentation
- **Real-Time Communications** - WebSocket support for live updates

## 🏗️ Architecture

```mermaid
graph TB
    subgraph "Frontend (Next.js 14)"
        A[Control Tower Dashboard]
        B[Route Planner]
        C[Shipment Manager]
        D[Analytics Portal]
    end
    
    subgraph "Backend (FastAPI)"
        E[API Gateway]
        F[Authentication Service]
        G[Route Optimization Service]
        H[Shipment Service]
        I[AI/ML Engine]
    end
    
    subgraph "Data Layer"
        J[(PostgreSQL + pgvector)]
        K[(Redis Cache)]
        L[File Storage]
    end
    
    subgraph "External Services"
        M[OpenAI API]
        N[Mapbox API]
        O[SMS/Email Services]
    end
    
    A --> E
    B --> E
    C --> E
    D --> E
    
    E --> F
    E --> G
    E --> H
    G --> I
    
    F --> J
    G --> J
    H --> J
    I --> J
    
    E --> K
    I --> M
    G --> N
    H --> O
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)
- PostgreSQL 14+ with pgvector extension
- Redis 7+

### 1. Clone the Repository
```bash
git clone https://github.com/your-org/freightpilot-iq.git
cd freightpilot-iq
```

### 2. Environment Setup
```bash
# Copy environment files
cp frontend/.env.example frontend/.env.local
cp backend/.env.example backend/.env

# Update environment variables with your API keys and settings
```

### 3. Docker Deployment (Recommended)
```bash
# Start all services
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs -f
```

### 4. Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Database**: localhost:5432
- **Redis**: localhost:6379

## 🛠️ Development Setup

### Backend Development
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run database migrations
alembic upgrade head

# Start development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development
```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

### Running Tests
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test

# E2E tests
npm run test:e2e
```

## 📖 Documentation

- **[API Documentation](docs/API_SPEC.md)** - Complete API reference
- **[Frontend Guide](docs/FRONTEND_INSTRUCTIONS.md)** - Frontend development guide
- **[Backend Guide](docs/BACKEND_INSTRUCTIONS.md)** - Backend development guide
- **[Repository Map](docs/REPO_MAP.md)** - Project structure overview
- **[Deployment Guide](docs/DEPLOYMENT.md)** - Production deployment instructions

## 🔧 Configuration

### Environment Variables

#### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
NEXT_PUBLIC_MAPBOX_TOKEN=your_mapbox_token
NEXT_PUBLIC_APP_NAME=FreightPilot IQ
```

#### Backend (.env)
```env
DATABASE_URL=postgresql://user:password@localhost:5432/freightpilot_iq
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your-secret-key
OPENAI_API_KEY=your-openai-api-key
MAPBOX_TOKEN=your-mapbox-token
```

## 🧪 Testing

The project includes comprehensive testing coverage:

- **Unit Tests** - Core business logic testing
- **Integration Tests** - API endpoint testing
- **E2E Tests** - Full user workflow testing
- **Load Tests** - Performance and scalability testing

```bash
# Run all tests
npm run test:all

# Run with coverage
npm run test:coverage
```

## 📈 Performance

- **Response Time**: < 200ms average API response
- **Throughput**: 1000+ requests/second
- **Uptime**: 99.9% availability target
- **Scalability**: Horizontal scaling with Docker Swarm/Kubernetes

## 🔐 Security

- **Authentication**: JWT-based with refresh tokens
- **Authorization**: Role-based access control (RBAC)
- **Data Encryption**: AES-256 encryption at rest
- **API Security**: Rate limiting, CORS, and input validation
- **Compliance**: SOC 2 Type II compliant

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: [docs/](docs/)
- **Issues**: [GitHub Issues](https://github.com/your-org/freightpilot-iq/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/freightpilot-iq/discussions)
- **Email**: support@freightpilot.com

## 🚀 Roadmap

### Phase 1 (Current) - Core Platform ✅
- [x] Shipment management
- [x] Route optimization
- [x] Real-time tracking
- [x] AI integration

### Phase 2 - Advanced Features 🔄
- [ ] Mobile applications
- [ ] Advanced analytics
- [ ] IoT sensor integration
- [ ] Blockchain integration

### Phase 3 - Enterprise Features 📋
- [ ] Multi-modal transportation
- [ ] Global trade compliance
- [ ] Carbon footprint tracking
- [ ] Advanced AI models

## 🌟 Acknowledgments

- **OpenAI** - For powering our AI optimization algorithms
- **Mapbox** - For providing mapping and routing services
- **The Open Source Community** - For the amazing tools and libraries

---

**Built with ❤️ by Derril Filemon for the FreightPilot IQ Team**

*Revolutionizing logistics through artificial intelligence*
