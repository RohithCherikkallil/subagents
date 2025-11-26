# Project Scaffold Guide

Complete guide for initializing a new FastAPI project with the Gold Standard 2025 stack.

## 🚀 Quick Start

```bash
# Initialize project
uv init my-backend-project
cd my-backend-project

# Follow the steps below to scaffold the complete structure
```

## 📦 Step 1: Project Metadata (pyproject.toml)

```toml
[project]
name = "my-backend-project"
version = "0.1.0"
description = "FastAPI backend with Vertical Slice Architecture"
readme = "README.md"
requires-python = ">=3.12"

dependencies = [
    "fastapi[standard]>=0.115.0",
    "uvicorn[standard]>=0.32.0",
    "pydantic>=2.10.0",
    "pydantic-settings>=2.6.0",
    "sqlalchemy[asyncio]>=2.0.36",
    "asyncpg>=0.30.0",
    "alembic>=1.14.0",
    "passlib[bcrypt]>=1.7.4",
    "python-jose[cryptography]>=3.3.0",
    "httpx>=0.28.0",
]

[dependency-groups]
dev = [
    "pytest>=8.3.0",
    "pytest-asyncio>=0.25.0",
    "pytest-cov>=6.0.0",
    "ruff>=0.8.0",
    "mypy>=1.13.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
asyncio_mode = "auto"

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "N", "W", "UP"]
ignore = ["E501"]

[tool.mypy]
python_version = "3.12"
strict = true
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

## 📁 Step 2: Directory Structure

```bash
# Create src layout
mkdir -p src/app/{db,}
mkdir -p src/shared/{utils,security}
mkdir -p src/domain
mkdir -p src/features
mkdir -p src/api

# Create test structure
mkdir -p tests/{unit,integration,features,api}
mkdir -p tests/fixtures

# Create root files
touch src/app/__init__.py
touch src/shared/__init__.py
touch src/domain/__init__.py
touch src/features/__init__.py
touch src/api/__init__.py
touch tests/__init__.py
```

**Final Structure**:
```
my-backend-project/
├── .python-version          # Python 3.12+
├── pyproject.toml
├── uv.lock
├── README.md
├── .env.example
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI app entry
│   │   ├── config.py        # Settings
│   │   └── db/
│   │       ├── __init__.py
│   │       ├── base.py      # SQLAlchemy Base
│   │       └── session.py   # Engine & session factory
│   │
│   ├── shared/              # Domain-agnostic utilities
│   │   ├── __init__.py
│   │   ├── utils/
│   │   │   └── datetime.py
│   │   ├── security/
│   │   │   ├── hashing.py
│   │   │   └── tokens.py
│   │   └── exceptions.py
│   │
│   ├── domain/              # Business entities
│   │   └── __init__.py
│   │
│   ├── features/            # Business logic (vertical slices)
│   │   └── __init__.py
│   │
│   └── api/                 # HTTP routers
│       ├── __init__.py
│       └── health/
│           └── router.py
│
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── unit/
    ├── integration/
    ├── features/
    └── api/
```

## 🔧 Step 3: Core Application Files

### 3.1 Database Base Class

```python
# src/app/db/base.py
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models."""
    pass
```

### 3.2 Database Session Factory

```python
# src/app/db/session.py
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine, async_sessionmaker
from src.app.config import settings

# Global engine instance
engine: AsyncEngine | None = None
SessionLocal: async_sessionmaker[AsyncSession] | None = None

async def init_db() -> None:
    """Initialize database engine and session factory."""
    global engine, SessionLocal

    engine = create_async_engine(
        settings.DATABASE_URL,
        echo=settings.DEBUG,
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=20,
    )

    SessionLocal = async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

async def close_db() -> None:
    """Close database connections."""
    global engine
    if engine:
        await engine.dispose()

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency for getting database session.

    Usage:
        @router.get("/users")
        async def get_users(db: AsyncSession = Depends(get_db)):
            ...
    """
    if SessionLocal is None:
        raise RuntimeError("Database not initialized. Call init_db() first.")

    async with SessionLocal() as session:
        yield session
```

### 3.3 Application Settings

```python
# src/app/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Application
    APP_NAME: str = "My Backend API"
    DEBUG: bool = False
    API_V1_PREFIX: str = "/api/v1"

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://user:password@localhost:5432/dbname"

    # Security
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS
    CORS_ORIGINS: list[str] = ["http://localhost:3000"]

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
    )

# Global settings instance
settings = Settings()
```

### 3.4 Main Application Entry

```python
# src/app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.app.config import settings
from src.app.db.session import init_db, close_db
from src.api.health.router import router as health_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup/shutdown events.

    Startup: Initialize database connections
    Shutdown: Close database connections
    """
    # Startup
    await init_db()
    yield
    # Shutdown
    await close_db()

# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(
    health_router,
    prefix=settings.API_V1_PREFIX,
    tags=["health"]
)
```

### 3.5 Health Check Router (First Vertical Slice)

```python
# src/api/health/router.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from src.app.db.session import get_db

router = APIRouter()

@router.get("/health")
async def health_check(db: AsyncSession = Depends(get_db)):
    """
    Health check endpoint.

    Returns:
        200: Service is healthy and database is connected
        503: Service unavailable (database connection failed)
    """
    try:
        # Test database connection
        await db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }
```

## 🔐 Step 4: Shared Utilities

### 4.1 Password Hashing

```python
# src/shared/security/hashing.py
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)
```

### 4.2 JWT Token Utilities

```python
# src/shared/security/tokens.py
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from src.app.config import settings

def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """
    Create a JWT access token.

    Args:
        data: Payload to encode in token
        expires_delta: Custom expiration time (defaults to settings)

    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )
    return encoded_jwt

def decode_access_token(token: str) -> dict | None:
    """
    Decode and verify JWT token.

    Args:
        token: JWT token string

    Returns:
        Decoded payload dict or None if invalid
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        return None
```

### 4.3 Custom Exceptions

```python
# src/shared/exceptions.py
class DomainException(Exception):
    """Base exception for domain logic errors."""
    pass

class NotFoundError(DomainException):
    """Resource not found."""
    pass

class ConflictError(DomainException):
    """Resource conflict (e.g., duplicate email)."""
    pass

class UnauthorizedError(DomainException):
    """Authentication failed."""
    pass

class ForbiddenError(DomainException):
    """Insufficient permissions."""
    pass
```

## 🧪 Step 5: Test Infrastructure

### 5.1 Test Configuration

```python
# tests/conftest.py
import pytest
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from httpx import AsyncClient, ASGITransport
from src.app.main import app
from src.app.db.base import Base
from src.app.db.session import get_db

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

@pytest.fixture(scope="session")
async def engine():
    """Test database engine."""
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()

@pytest.fixture
async def async_session(engine) -> AsyncGenerator[AsyncSession, None]:
    """Fresh database session with transaction rollback."""
    connection = await engine.connect()
    transaction = await connection.begin()

    SessionLocal = async_sessionmaker(
        bind=connection,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async with SessionLocal() as session:
        yield session

    await transaction.rollback()
    await connection.close()

@pytest.fixture
async def async_client(async_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """HTTP client for API testing."""
    async def override_get_db():
        yield async_session

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as client:
        yield client

    app.dependency_overrides.clear()
```

### 5.2 First Test (Health Check)

```python
# tests/api/test_health.py
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_health_check_returns_200(async_client: AsyncClient):
    """
    GIVEN: Application is running
    WHEN: GET /api/v1/health
    THEN: Returns 200 with healthy status
    """
    response = await async_client.get("/api/v1/health")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["database"] == "connected"
```

## 🔄 Step 6: Database Migrations (Alembic)

### 6.1 Initialize Alembic

```bash
uv run alembic init alembic
```

### 6.2 Configure Alembic

```python
# alembic/env.py
from logging.config import fileConfig
from sqlalchemy import pool
from sqlalchemy.ext.asyncio import create_async_engine
from alembic import context

# Import your models and config
from src.app.db.base import Base
from src.app.config import settings

# Import ALL models here so Alembic can detect them
# from src.domain.user.models import User  # Add as you create models

config = context.config
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

async def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    connectable = create_async_engine(
        config.get_main_option("sqlalchemy.url"),
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()

def do_run_migrations(connection):
    context.configure(connection=connection, target_metadata=target_metadata)

    with context.begin_transaction():
        context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    import asyncio
    asyncio.run(run_migrations_online())
```

## 📝 Step 7: Environment Configuration

### 7.1 .env.example

```bash
# .env.example
APP_NAME=My Backend API
DEBUG=False
API_V1_PREFIX=/api/v1

DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname

SECRET_KEY=change-this-to-a-random-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

CORS_ORIGINS=["http://localhost:3000"]
```

### 7.2 .gitignore

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/

# uv
.python-version
uv.lock

# Environment
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo

# Testing
.pytest_cache/
.coverage
htmlcov/

# Database
*.db
*.sqlite
```

## 🚀 Step 8: Run the Application

### 8.1 Install Dependencies

```bash
uv sync
```

### 8.2 Run Development Server

```bash
uv run uvicorn src.app.main:app --reload
```

### 8.3 Access API

- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Health: http://localhost:8000/api/v1/health

### 8.4 Run Tests

```bash
uv run pytest
```

## ✅ Verification Checklist

- [ ] Project initialized with `uv init`
- [ ] `pyproject.toml` configured with dependencies
- [ ] Directory structure created (src layout)
- [ ] Database session factory implemented
- [ ] Settings loaded from .env
- [ ] FastAPI app with lifespan manager
- [ ] Health check endpoint working
- [ ] Password hashing utilities ready
- [ ] JWT token utilities implemented
- [ ] Test infrastructure configured
- [ ] Alembic initialized for migrations
- [ ] .env.example created
- [ ] .gitignore configured
- [ ] `uv run pytest` passes
- [ ] `uv run uvicorn` starts server
- [ ] Health check returns 200

## 🎯 Next Steps

After scaffolding is complete:

1. **Create First Feature**: User registration
   - Domain: `src/domain/user/` (models, schemas)
   - Feature: `src/features/user_registration/` (service)
   - API: `src/api/users/` (router)
   - Tests: `tests/features/user_registration/`

2. **Run Migrations**:
   ```bash
   uv run alembic revision --autogenerate -m "Add users table"
   uv run alembic upgrade head
   ```

3. **Expand**: Add more features following VSA pattern

This scaffold provides a solid foundation for building a production-ready FastAPI backend with clean architecture and rigorous testing.
