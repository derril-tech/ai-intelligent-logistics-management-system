# FreightPilot IQ Backend

The FastAPI backend application for FreightPilot IQ - AI Logistics Command Center.

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- PostgreSQL 14+
- Redis 6+
- Docker (optional)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-intelligent-logistics-management-system/backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   ```
   
   Edit `.env` and configure:
   - `DATABASE_URL` - PostgreSQL connection string
   - `REDIS_URL` - Redis connection string
   - `SECRET_KEY` - JWT secret key
   - Other required environment variables

5. **Set up database**
   ```bash
   # Create database
   createdb freightpilot
   
   # Install pgvector extension
   psql -d freightpilot -c "CREATE EXTENSION IF NOT EXISTS vector;"
   
   # Run migrations
   alembic upgrade head
   ```

6. **Start Redis**
   ```bash
   redis-server
   ```

7. **Start development server**
   ```bash
   uvicorn main:app --reload
   ```

8. **Access the API**
   - API: [http://localhost:8000](http://localhost:8000)
   - Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)
   - Health check: [http://localhost:8000/health](http://localhost:8000/health)

## 📁 Project Structure

```
backend/
├── main.py                   # FastAPI application entry point
├── requirements.txt          # Python dependencies
├── alembic.ini              # Database migration configuration
├── app/                     # Application package
│   ├── core/               # Core application modules
│   │   ├── config.py       # Application settings
│   │   ├── database.py     # Database connection
│   │   ├── redis.py        # Redis connection
│   │   ├── celery.py       # Celery configuration
│   │   ├── logging.py      # Logging configuration
│   │   ├── security.py     # Security utilities
│   │   └── exceptions.py   # Custom exceptions
│   ├── api/                # API routes
│   │   ├── deps.py         # Dependency injection
│   │   └── v1/             # API version 1
│   ├── models/             # SQLAlchemy models
│   ├── schemas/            # Pydantic schemas
│   ├── services/           # Business logic services
│   ├── ai/                 # AI and ML modules
│   ├── integrations/       # External service integrations
│   ├── tasks/              # Background tasks
│   └── utils/              # Utility functions
├── alembic/                # Database migrations
├── tests/                  # Test suite
└── scripts/                # Utility scripts
```

## 🛠️ Available Scripts

- `uvicorn main:app --reload` - Start development server
- `pytest` - Run tests
- `alembic revision --autogenerate` - Create migration
- `alembic upgrade head` - Apply migrations
- `black .` - Format code
- `isort .` - Sort imports
- `flake8 .` - Lint code
- `mypy .` - Type checking

## 🗄️ Database Setup

### PostgreSQL with pgvector

1. **Install PostgreSQL**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install postgresql postgresql-contrib
   
   # macOS
   brew install postgresql
   
   # Windows
   # Download from https://www.postgresql.org/download/windows/
   ```

2. **Install pgvector extension**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install postgresql-14-pgvector
   
   # macOS
   brew install pgvector
   
   # Or build from source
   git clone https://github.com/pgvector/pgvector.git
   cd pgvector
   make
   sudo make install
   ```

3. **Create database and extension**
   ```sql
   CREATE DATABASE freightpilot;
   \c freightpilot
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

### Database Migrations

1. **Initialize Alembic** (if not already done)
   ```bash
   alembic init alembic
   ```

2. **Create migration**
   ```bash
   alembic revision --autogenerate -m "Initial migration"
   ```

3. **Apply migration**
   ```bash
   alembic upgrade head
   ```

## 🔧 Development

### Code Style

1. **Format code**
   ```bash
   black .
   isort .
   ```

2. **Lint code**
   ```bash
   flake8 .
   mypy .
   ```

3. **Pre-commit hooks**
   ```bash
   pre-commit install
   ```

### Testing

1. **Run all tests**
   ```bash
   pytest
   ```

2. **Run with coverage**
   ```bash
   pytest --cov=app --cov-report=html
   ```

3. **Run specific test file**
   ```bash
   pytest tests/test_api/test_auth.py
   ```

4. **Run with verbose output**
   ```bash
   pytest -v
   ```

### API Development

1. **Start development server**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Access interactive documentation**
   - Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
   - ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

3. **Test endpoints**
   ```bash
   # Using curl
   curl -X GET "http://localhost:8000/health"
   
   # Using httpie
   http GET localhost:8000/health
   ```

## 🔐 Authentication

The backend uses JWT authentication:

1. **Login** - `POST /api/v1/auth/login`
2. **Refresh** - `POST /api/v1/auth/refresh`
3. **Logout** - `POST /api/v1/auth/logout`

### JWT Configuration
- **Algorithm**: HS256
- **Access Token Expiry**: 15 minutes
- **Refresh Token Expiry**: 24 hours
- **Secret Key**: Configure in environment variables

## 🗺️ AI Integration

### LLM Integration
- **OpenAI GPT-4** - Primary LLM for reasoning
- **Anthropic Claude** - Alternative LLM
- **LangChain** - LLM orchestration framework

### Vector Database
- **pgvector** - PostgreSQL vector extension
- **Embedding Dimension**: 768
- **Index Type**: HNSW for fast similarity search

### AI Features
1. **Route Optimization** - Multi-stop optimization with constraints
2. **ETA Prediction** - AI-powered arrival time predictions
3. **Anomaly Detection** - Identify exceptions and delays
4. **Autonomous Playbooks** - Automated exception handling

## 🔄 Background Tasks

### Celery Setup

1. **Start Celery worker**
   ```bash
   celery -A app.core.celery worker --loglevel=info
   ```

2. **Start Celery beat** (for scheduled tasks)
   ```bash
   celery -A app.core.celery beat --loglevel=info
   ```

3. **Monitor tasks**
   ```bash
   celery -A app.core.celery flower
   ```

### Background Task Types
- **Route Optimization** - Heavy computation tasks
- **Notification Sending** - Email/SMS notifications
- **Analytics Processing** - Data aggregation and analysis
- **Maintenance Tasks** - Database cleanup, cache invalidation

## 📊 Monitoring and Logging

### Logging Configuration
- **Format**: JSON structured logging
- **Level**: Configurable (DEBUG, INFO, WARNING, ERROR)
- **Output**: Console and file logging

### Health Checks
- **Endpoint**: `GET /health`
- **Database**: Connection status
- **Redis**: Connection status
- **External Services**: API availability

### Metrics
- **Prometheus**: Application metrics
- **Custom Metrics**: Business KPIs
- **Performance**: Response times, error rates

## 🔒 Security

### Security Features
1. **JWT Authentication** - Secure token-based auth
2. **Password Hashing** - bcrypt for password security
3. **CORS Configuration** - Cross-origin request handling
4. **Rate Limiting** - API rate limiting
5. **Input Validation** - Pydantic schema validation
6. **SQL Injection Protection** - SQLAlchemy ORM

### Environment Security
- Use environment variables for secrets
- Never commit sensitive data
- Use different keys for different environments
- Rotate secrets regularly

## 🚀 Deployment

### Production Setup

1. **Environment Variables**
   ```bash
   ENVIRONMENT=production
   DEBUG=false
   SECRET_KEY=your-production-secret-key
   DATABASE_URL=postgresql://user:pass@host:port/db
   REDIS_URL=redis://host:port/0
   ```

2. **Database Setup**
   ```bash
   # Run migrations
   alembic upgrade head
   
   # Create indexes
   psql -d freightpilot -f scripts/create_indexes.sql
   ```

3. **Start Production Server**
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

### Docker Deployment

1. **Build image**
   ```bash
   docker build -t freightpilot-backend .
   ```

2. **Run container**
   ```bash
   docker run -p 8000:8000 freightpilot-backend
   ```

### Deployment Platforms
- **AWS ECS/Fargate**
- **Google Cloud Run**
- **Azure Container Instances**
- **Heroku**
- **DigitalOcean App Platform**

## 🧪 Testing Strategy

### Test Types
1. **Unit Tests** - Test individual functions
2. **Integration Tests** - Test API endpoints
3. **Database Tests** - Test database operations
4. **Performance Tests** - Load testing
5. **Security Tests** - Authentication and authorization

### Test Database
- Use separate test database
- Reset database between tests
- Use fixtures for test data
- Mock external services

## 📈 Performance

### Optimization Techniques
1. **Database Indexing** - Proper indexes for queries
2. **Connection Pooling** - SQLAlchemy connection pooling
3. **Caching** - Redis for frequently accessed data
4. **Background Tasks** - Heavy operations in Celery
5. **Query Optimization** - Efficient database queries

### Performance Targets
- **API Response Time**: < 300ms (p95)
- **Database Query Time**: < 100ms
- **Cache Hit Rate**: > 90%
- **Uptime**: > 99.9%

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Errors**
   - Check `DATABASE_URL` in `.env`
   - Verify PostgreSQL is running
   - Check network connectivity

2. **Redis Connection Errors**
   - Check `REDIS_URL` in `.env`
   - Verify Redis is running
   - Check Redis configuration

3. **Migration Errors**
   - Check database schema
   - Verify pgvector extension
   - Review migration files

4. **Import Errors**
   - Check virtual environment
   - Verify dependencies are installed
   - Check Python path

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org)
- [Alembic Documentation](https://alembic.sqlalchemy.org)
- [Pydantic Documentation](https://pydantic-docs.helpmanual.io)
- [Celery Documentation](https://docs.celeryproject.org)

## 🤝 Contributing

1. Follow the coding standards
2. Write tests for new features
3. Update documentation
4. Use conventional commits
5. Create pull requests for changes

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
1. Check the documentation in `docs/`
2. Review the frontend README
3. Open an issue on GitHub
4. Contact the development team
