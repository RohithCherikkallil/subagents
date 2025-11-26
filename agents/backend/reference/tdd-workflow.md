# TDD Workflow for Backend Development

Complete Test-Driven Development workflow for FastAPI projects.

## 🎯 The TDD Philosophy

**Core Principle**: Write tests BEFORE implementation
**Why**: Tests define the contract, implementation satisfies it

### The Red-Green-Refactor Cycle

```
RED    → Write failing test (proves it's testing something)
GREEN  → Write minimal code to pass test
REFACTOR → Clean up while tests still pass
```

## 🏗️ Test Infrastructure Setup

### Step 1: Configure pytest

```toml
# pyproject.toml
[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
asyncio_mode = "auto"
addopts = [
    "--strict-markers",
    "--strict-config",
    "-ra",
]
```

### Step 2: Test Database Configuration

```python
# tests/conftest.py
import pytest
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from httpx import AsyncClient, ASGITransport
from src.app.main import app
from src.app.db.base import Base
from src.app.db.session import get_db

# Use in-memory SQLite for tests (fast, isolated)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

@pytest.fixture(scope="session")
async def engine():
    """Create test database engine."""
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()

@pytest.fixture
async def async_session(engine) -> AsyncGenerator[AsyncSession, None]:
    """
    Create a fresh database session for each test.
    Uses transaction rollback for isolation.
    """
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
    """
    HTTP client for testing FastAPI endpoints.
    Overrides the DB dependency to use test session.
    """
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

## 📝 Writing Tests: The AAA Pattern

### Arrange-Act-Assert Structure

Every test follows this pattern:

```python
async def test_example(async_client, async_session):
    # ARRANGE: Set up test data and preconditions
    # ...

    # ACT: Perform the action being tested
    # ...

    # ASSERT: Verify the outcome
    # ...
```

## 🎯 Test Types & Examples

### 1. Unit Tests (Service Layer)

**Purpose**: Test business logic in isolation
**No HTTP**: Direct service method calls
**Fast**: No network overhead

```python
# tests/features/users/test_user_service.py
import pytest
from src.features.user_registration.service import UserService
from src.features.user_registration.exceptions import EmailAlreadyExistsError
from src.domain.user.schemas import UserCreate
from src.domain.user.models import User

@pytest.mark.asyncio
async def test_create_user_success(async_session):
    """
    GIVEN: Valid user registration data
    WHEN: UserService.create_user is called
    THEN: User is created in database with hashed password
    """
    # ARRANGE
    service = UserService(async_session)
    user_data = UserCreate(email="test@example.com", password="SecurePass123")

    # ACT
    user = await service.create_user(user_data)

    # ASSERT
    assert user.id is not None
    assert user.email == "test@example.com"
    assert user.hashed_password != "SecurePass123"  # Password is hashed
    assert len(user.hashed_password) > 20  # Bcrypt hash length

@pytest.mark.asyncio
async def test_create_user_duplicate_email_raises_error(async_session):
    """
    GIVEN: Email already exists in database
    WHEN: Attempting to create user with same email
    THEN: EmailAlreadyExistsError is raised
    """
    # ARRANGE
    service = UserService(async_session)
    user_data = UserCreate(email="duplicate@example.com", password="Password123")

    # Create first user
    await service.create_user(user_data)

    # ACT & ASSERT
    with pytest.raises(EmailAlreadyExistsError):
        await service.create_user(user_data)
```

### 2. Integration Tests (API Layer)

**Purpose**: Test full request-response cycle
**HTTP**: Use AsyncClient to call endpoints
**Realistic**: Covers routing, validation, serialization

```python
# tests/api/users/test_users_api.py
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_user_returns_201(async_client: AsyncClient):
    """
    GIVEN: Valid user registration payload
    WHEN: POST /users
    THEN: Returns 201 Created with user data
    AND: Password is excluded from response
    """
    # ARRANGE
    payload = {
        "email": "newuser@example.com",
        "password": "StrongPassword123"
    }

    # ACT
    response = await async_client.post("/users", json=payload)

    # ASSERT
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "newuser@example.com"
    assert data["id"] is not None
    assert "password" not in data  # Sensitive field excluded
    assert "hashed_password" not in data

@pytest.mark.asyncio
async def test_create_user_duplicate_email_returns_409(async_client: AsyncClient):
    """
    GIVEN: User with email already exists
    WHEN: POST /users with same email
    THEN: Returns 409 Conflict
    """
    # ARRANGE
    payload = {"email": "exists@example.com", "password": "Password123"}
    await async_client.post("/users", json=payload)  # Create first user

    # ACT
    response = await async_client.post("/users", json=payload)

    # ASSERT
    assert response.status_code == 409
    assert "already" in response.json()["detail"].lower()

@pytest.mark.asyncio
async def test_create_user_invalid_email_returns_422(async_client: AsyncClient):
    """
    GIVEN: Invalid email format
    WHEN: POST /users
    THEN: Returns 422 Unprocessable Entity
    AND: Error details include validation message
    """
    # ARRANGE
    payload = {"email": "not-an-email", "password": "Password123"}

    # ACT
    response = await async_client.post("/users", json=payload)

    # ASSERT
    assert response.status_code == 422
    errors = response.json()["detail"]
    assert any("email" in str(error).lower() for error in errors)

@pytest.mark.asyncio
async def test_create_user_weak_password_returns_422(async_client: AsyncClient):
    """
    GIVEN: Password shorter than 8 characters
    WHEN: POST /users
    THEN: Returns 422 with validation error
    """
    # ARRANGE
    payload = {"email": "user@example.com", "password": "short"}

    # ACT
    response = await async_client.post("/users", json=payload)

    # ASSERT
    assert response.status_code == 422
    errors = response.json()["detail"]
    assert any("password" in str(error).lower() for error in errors)
```

### 3. Database Tests

**Purpose**: Verify database state changes
**Direct DB Access**: Query database to confirm persistence

```python
# tests/features/users/test_user_persistence.py
import pytest
from sqlalchemy import select
from src.domain.user.models import User
from src.features.user_registration.service import UserService
from src.domain.user.schemas import UserCreate

@pytest.mark.asyncio
async def test_user_persists_in_database(async_session):
    """
    GIVEN: User creation request
    WHEN: Service creates user
    THEN: User exists in database with correct attributes
    """
    # ARRANGE
    service = UserService(async_session)
    user_data = UserCreate(email="persist@example.com", password="Password123")

    # ACT
    created_user = await service.create_user(user_data)

    # ASSERT: Query database directly
    result = await async_session.execute(
        select(User).where(User.id == created_user.id)
    )
    db_user = result.scalar_one()

    assert db_user.email == "persist@example.com"
    assert db_user.is_active is True
    assert db_user.created_at is not None
```

## 🔄 Complete TDD Workflow Example

### Feature: User Login

#### Step 1: RED - Write Failing Tests

```python
# tests/features/auth/test_login.py
import pytest
from httpx import AsyncClient
from src.features.user_registration.service import UserService
from src.domain.user.schemas import UserCreate

@pytest.mark.asyncio
async def test_login_success_returns_access_token(async_client: AsyncClient, async_session):
    """
    GIVEN: Valid user credentials
    WHEN: POST /auth/login
    THEN: Returns 200 with access_token
    """
    # ARRANGE: Create user first
    service = UserService(async_session)
    await service.create_user(UserCreate(email="user@example.com", password="Password123"))

    payload = {"email": "user@example.com", "password": "Password123"}

    # ACT
    response = await async_client.post("/auth/login", json=payload)

    # ASSERT
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

@pytest.mark.asyncio
async def test_login_wrong_password_returns_401(async_client: AsyncClient, async_session):
    """
    GIVEN: Correct email but wrong password
    WHEN: POST /auth/login
    THEN: Returns 401 Unauthorized
    """
    # ARRANGE
    service = UserService(async_session)
    await service.create_user(UserCreate(email="user@example.com", password="CorrectPassword123"))

    payload = {"email": "user@example.com", "password": "WrongPassword"}

    # ACT
    response = await async_client.post("/auth/login", json=payload)

    # ASSERT
    assert response.status_code == 401
    assert "invalid" in response.json()["detail"].lower()
```

**Run tests**: `uv run pytest -v`
**Expected**: ❌ All tests fail (no implementation yet)

#### Step 2: GREEN - Implement Minimal Code

```python
# domain/auth/schemas.py
from pydantic import BaseModel, EmailStr

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
```

```python
# features/user_authentication/service.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.domain.user.models import User
from src.domain.auth.schemas import LoginRequest
from src.shared.security.hashing import verify_password
from src.shared.security.tokens import create_access_token

class AuthenticationError(Exception):
    """Invalid credentials"""
    pass

class AuthService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def authenticate(self, credentials: LoginRequest) -> str:
        # Find user
        result = await self.db.execute(
            select(User).where(User.email == credentials.email)
        )
        user = result.scalar_one_or_none()

        # Verify credentials
        if not user or not verify_password(credentials.password, user.hashed_password):
            raise AuthenticationError("Invalid email or password")

        # Generate token
        token = create_access_token({"sub": str(user.id)})
        return token
```

```python
# api/auth/router.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.app.db.session import get_db
from src.domain.auth.schemas import LoginRequest, TokenResponse
from src.features.user_authentication.service import AuthService, AuthenticationError

router = APIRouter()

@router.post("/login", response_model=TokenResponse)
async def login(
    credentials: LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    try:
        service = AuthService(db)
        token = await service.authenticate(credentials)
        return TokenResponse(access_token=token)
    except AuthenticationError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )
```

**Run tests**: `uv run pytest -v`
**Expected**: ✅ All tests pass

#### Step 3: REFACTOR - Clean Up Code

- Extract token creation to `shared/security/tokens.py`
- Add type hints for return values
- Add docstrings
- Check for code duplication

**Run tests after each refactor**: `uv run pytest -v`
**Expected**: ✅ Tests still pass (no regression)

## 🎯 Test Coverage Best Practices

### What to Test

✅ **Always Test**:
- Happy path (success cases)
- Validation errors (422 responses)
- Business logic errors (409, 404)
- Edge cases (empty strings, max lengths)
- Security (unauthorized access, XSS, SQL injection)

❌ **Don't Test**:
- Framework internals (FastAPI routing)
- Library code (Pydantic validation logic)
- Trivial getters/setters

### Coverage Targets

```bash
# Run with coverage report
uv run pytest --cov=src --cov-report=term-missing
```

**Targets**:
- Features: 80%+ coverage
- Critical paths (auth, payments): 95%+
- Utilities: 100% (they're pure functions)

## 🚦 Running Tests

### All Tests
```bash
uv run pytest
```

### Specific File
```bash
uv run pytest tests/api/users/test_users_api.py
```

### Specific Test
```bash
uv run pytest tests/api/users/test_users_api.py::test_create_user_returns_201
```

### With Coverage
```bash
uv run pytest --cov=src --cov-report=html
open htmlcov/index.html
```

### Watch Mode (auto-rerun on changes)
```bash
uv run pytest-watch
```

## 🐛 Debugging Failed Tests

### 1. Print Output
```python
async def test_debug(async_client):
    response = await async_client.post("/users", json={...})
    print(response.json())  # Enable with: pytest -s
    assert response.status_code == 201
```

### 2. Use pytest Debugger
```bash
uv run pytest --pdb  # Drop into debugger on failure
```

### 3. Verbose Assertions
```python
# Instead of:
assert user.email == "test@example.com"

# Use:
assert user.email == "test@example.com", f"Expected test@example.com, got {user.email}"
```

## 📋 TDD Checklist for New Features

- [ ] Define feature requirements
- [ ] Write test file in `tests/features/[name]/`
- [ ] Write unit tests for service layer
- [ ] Write integration tests for API endpoints
- [ ] Run tests → confirm RED (failing)
- [ ] Implement domain schemas (Pydantic)
- [ ] Implement service logic
- [ ] Implement API router
- [ ] Run tests → confirm GREEN (passing)
- [ ] Refactor code for clarity
- [ ] Run tests → confirm still GREEN
- [ ] Check coverage → aim for 80%+
- [ ] Commit with message: "feat: Add [feature] with tests"

## 🎓 TDD Anti-Patterns to Avoid

### ❌ Writing Tests After Code
**Problem**: Tests become validation of implementation, not requirements
**Fix**: Always write tests first

### ❌ Testing Implementation Details
```python
# BAD: Tests internal method call
assert mock_service.internal_method.called

# GOOD: Tests observable behavior
assert response.status_code == 201
```

### ❌ Overly Complex Tests
**Problem**: Tests are harder to understand than code
**Fix**: Keep tests simple, one assertion per test when possible

### ❌ Shared Test State
```python
# BAD: Global state affects other tests
user = None

async def test_a():
    global user
    user = await create_user()

async def test_b():
    # Depends on test_a running first!
    assert user is not None
```

**Fix**: Use fixtures, ensure test isolation

## 🔍 Quick Reference

**Red-Green-Refactor**:
1. Write failing test (RED)
2. Write minimal code (GREEN)
3. Improve code quality (REFACTOR)

**Test naming**: `test_<action>_<condition>_<expected_result>`
Example: `test_create_user_duplicate_email_returns_409`

**Test structure**: Arrange → Act → Assert (AAA)

**Run tests**: `uv run pytest`
**Coverage**: `uv run pytest --cov=src`
**Watch mode**: `uv run pytest-watch`
