# Vertical Slice Architecture (VSA) Reference Guide

Complete guide to organizing Python backends by feature, not layer.

## 🎯 Core Concept

**Traditional Layered**: Organize by technical concern (all routers together, all models together)
**Vertical Slice**: Organize by business feature (all user code together)

### Why VSA for AI Agents?

**Context Locality**: Agent only loads files for ONE feature at a time
**Reduced Tokens**: No need to scan entire codebase for scattered code
**Clear Boundaries**: Each slice is self-contained and testable

## 📁 Directory Structure

```
src/
├── app/
│   ├── __init__.py
│   ├── main.py              # App entry, lifespan, router registration
│   ├── config.py            # Pydantic Settings (env vars)
│   └── db/
│       ├── session.py       # AsyncEngine, get_db dependency
│       └── base.py          # SQLAlchemy Base class
│
├── shared/                  # Domain-agnostic utilities
│   ├── utils/
│   │   ├── datetime.py
│   │   └── validators.py
│   ├── security/
│   │   ├── hashing.py       # Password hashing
│   │   └── tokens.py        # JWT utilities
│   └── exceptions.py        # Custom exception classes
│
├── domain/                  # Business entities (data models)
│   ├── user/
│   │   ├── __init__.py
│   │   ├── models.py        # SQLAlchemy User model
│   │   └── schemas.py       # Pydantic schemas (UserCreate, UserResponse)
│   ├── product/
│   │   ├── models.py
│   │   └── schemas.py
│   └── ...
│
├── features/                # Business logic (vertical slices)
│   ├── user_registration/
│   │   ├── __init__.py
│   │   ├── service.py       # UserService.create_user()
│   │   └── exceptions.py    # Feature-specific errors
│   ├── user_authentication/
│   │   └── service.py       # AuthService.login()
│   ├── payment_processing/
│   │   ├── service.py
│   │   └── stripe_client.py
│   └── ...
│
└── api/                     # HTTP interface (routers)
    ├── users/
    │   └── router.py        # FastAPI endpoints for users
    ├── products/
    │   └── router.py
    └── health/
        └── router.py        # Health check endpoint
```

## 🔄 Import Flow Rules

### Allowed Imports (Left to Right)
```
shared ← domain ← features ← api ← app
```

### Examples

✅ **ALLOWED**:
```python
# features/user_registration/service.py
from src.shared.security.hashing import hash_password  # shared ← features
from src.domain.user.models import User                 # domain ← features
from src.domain.user.schemas import UserCreate          # domain ← features
```

✅ **ALLOWED**:
```python
# api/users/router.py
from src.features.user_registration.service import UserService  # features ← api
from src.domain.user.schemas import UserResponse                # domain ← api
```

❌ **FORBIDDEN**:
```python
# domain/user/models.py
from src.features.user_registration.service import UserService  # UPWARD IMPORT
```

❌ **FORBIDDEN**:
```python
# features/user_registration/service.py
from src.features.payment_processing.service import PaymentService  # CROSS-SLICE
```

**Fix**: Extract shared logic to `domain/` or `shared/`

## 📦 Layer Responsibilities

### `app/` - Application Entry & Configuration

**Purpose**: Global setup (lifespan, router wiring, database engine)

**Contents**:
- `main.py`: FastAPI app instance, lifespan context
- `config.py`: Environment variables (Pydantic Settings)
- `db/session.py`: Database engine and session factory

**Rules**:
- No business logic
- No data models
- Import everything below it

**Example**:
```python
# app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.app.db.session import init_db, close_db
from src.api.users.router import router as users_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await close_db()

app = FastAPI(lifespan=lifespan)
app.include_router(users_router, prefix="/users", tags=["users"])
```

---

### `shared/` - Domain-Agnostic Utilities

**Purpose**: Code that can be reused ANYWHERE without business context

**Contents**:
- Pure functions (formatters, validators, converters)
- Third-party client wrappers (email, SMS, AWS)
- Security utilities (hashing, JWT)

**Rules**:
- ZERO business logic
- No knowledge of User, Product, Order, etc.
- Cannot import from any other layer

**Example**:
```python
# shared/security/hashing.py
import bcrypt

def hash_password(password: str) -> str:
    """Hash password using bcrypt. Domain-agnostic."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(plain: str, hashed: str) -> bool:
    """Verify password against hash."""
    return bcrypt.checkpw(plain.encode(), hashed.encode())
```

---

### `domain/` - Business Entities (Data Layer)

**Purpose**: Define the "nouns" of your system (User, Product, Order)

**Contents**:
- SQLAlchemy models (database tables)
- Pydantic schemas (validation, serialization)
- Enums, constants

**Rules**:
- NO business logic (no "create user" logic here)
- READ-ONLY operations only
- Can import from `shared/`

**Example**:
```python
# domain/user/models.py
from sqlalchemy.orm import Mapped, mapped_column
from src.app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True, index=True)
    hashed_password: Mapped[str]
    is_active: Mapped[bool] = mapped_column(default=True)
```

```python
# domain/user/schemas.py
from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

class UserResponse(BaseModel):
    id: int
    email: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
```

---

### `features/` - Business Logic (The Vertical Slices)

**Purpose**: Implement the "verbs" (actions) of your system

**Contents**:
- Service classes with business logic
- Feature-specific exceptions
- Use case implementations

**Rules**:
- Each feature is ISOLATED (no cross-feature imports)
- Can import from `shared/` and `domain/`
- All complex logic lives here

**Example**:
```python
# features/user_registration/service.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.domain.user.models import User
from src.domain.user.schemas import UserCreate
from src.shared.security.hashing import hash_password
from src.features.user_registration.exceptions import EmailAlreadyExistsError

class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_user(self, data: UserCreate) -> User:
        # Check for duplicate email
        result = await self.db.execute(
            select(User).where(User.email == data.email)
        )
        if result.scalar_one_or_none():
            raise EmailAlreadyExistsError(f"Email {data.email} already registered")

        # Hash password
        hashed_pw = hash_password(data.password)

        # Create user
        user = User(email=data.email, hashed_password=hashed_pw)
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user
```

```python
# features/user_registration/exceptions.py
class EmailAlreadyExistsError(Exception):
    """Raised when attempting to register with existing email."""
    pass
```

---

### `api/` - HTTP Interface (Routers)

**Purpose**: Expose features as REST/GraphQL endpoints

**Contents**:
- FastAPI routers
- HTTP-specific logic (status codes, headers)
- Request/response handling

**Rules**:
- Thin routers (orchestration only)
- Import services from `features/`
- Import schemas from `domain/`
- NO business logic here

**Example**:
```python
# api/users/router.py
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.app.db.session import get_db
from src.domain.user.schemas import UserCreate, UserResponse
from src.features.user_registration.service import UserService
from src.features.user_registration.exceptions import EmailAlreadyExistsError

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
async def create_user(
    data: UserCreate,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    """
    Register a new user.

    - **email**: Must be valid email format
    - **password**: Minimum 8 characters
    """
    try:
        service = UserService(db)
        user = await service.create_user(data)
        return user
    except EmailAlreadyExistsError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
```

## 🚫 Common Anti-Patterns

### ❌ Anti-Pattern 1: Cross-Slice Dependencies
```python
# features/billing/service.py
from src.features.user_authentication.service import AuthService  # WRONG
```

**Why Bad**: Creates tight coupling between features. If auth changes, billing breaks.

**Fix**: Extract shared logic to `domain/` or use events/messages
```python
# domain/user/service.py (shared user operations)
class UserQueryService:
    async def get_user_by_id(self, user_id: int) -> User:
        ...

# features/billing/service.py
from src.domain.user.service import UserQueryService  # CORRECT
```

---

### ❌ Anti-Pattern 2: Business Logic in Routers
```python
# api/users/router.py
@router.post("/")
async def create_user(data: UserCreate, db: AsyncSession):
    # Duplicate check (BUSINESS LOGIC - WRONG PLACE)
    existing = await db.execute(select(User).where(User.email == data.email))
    if existing.scalar_one_or_none():
        raise HTTPException(409, "Email exists")

    # Hashing (BUSINESS LOGIC - WRONG PLACE)
    hashed = hash_password(data.password)
    user = User(email=data.email, hashed_password=hashed)
    ...
```

**Fix**: Move to service layer
```python
# api/users/router.py
@router.post("/")
async def create_user(data: UserCreate, db: AsyncSession):
    service = UserService(db)
    return await service.create_user(data)  # Clean!
```

---

### ❌ Anti-Pattern 3: God Services
```python
# features/user_management/service.py
class UserService:
    async def create_user(self, ...): ...
    async def login(self, ...): ...
    async def reset_password(self, ...): ...
    async def update_profile(self, ...): ...
    async def delete_account(self, ...): ...
    async def send_verification_email(self, ...): ...
    # 500+ lines...
```

**Fix**: Split by use case
```
features/
├── user_registration/service.py    # create_user
├── user_authentication/service.py  # login
├── password_reset/service.py       # reset_password
└── profile_update/service.py       # update_profile
```

## 🎯 Decision Matrix

| Scenario | Layer | Reason |
|----------|-------|--------|
| SQLAlchemy `User` model | `domain/user/models.py` | Data entity |
| Pydantic `UserCreate` schema | `domain/user/schemas.py` | Data validation |
| Hash password function | `shared/security/hashing.py` | Domain-agnostic utility |
| "Create User" logic | `features/user_registration/service.py` | Business use case |
| POST /users endpoint | `api/users/router.py` | HTTP interface |
| JWT token generation | `shared/security/tokens.py` | Reusable utility |
| Stripe payment logic | `features/payment_processing/service.py` | Business feature |
| Database session factory | `app/db/session.py` | Global infrastructure |

## 📊 Benefits for AI Agents

| Benefit | Impact |
|---------|--------|
| **Context Locality** | Agent loads 3-5 files instead of 20+ |
| **Clear Boundaries** | Agent knows exactly where to place code |
| **Reduced Hallucination** | Strict import rules prevent invalid architectures |
| **Easier Testing** | Each slice is independently testable |
| **Faster Debugging** | Bug in "billing" → only check `features/billing/` |

## 🔍 Quick Reference

**When planning a new feature**:
1. **Domain**: What entities are involved? (User, Product, Order)
2. **Feature**: What action is being performed? (Create, Update, Process)
3. **API**: What HTTP endpoint exposes this?

**File creation order**:
1. Domain models & schemas
2. Feature service logic
3. API router
4. Tests
5. Register router in `app/main.py`

**Import check**:
- Can I draw an arrow **LEFT** from my file to the import? → ✅ Allowed
- Would I need to draw arrow **RIGHT** or **CIRCULAR**? → ❌ Forbidden
