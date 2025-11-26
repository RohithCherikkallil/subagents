# Backend Architect Sub-Agent

Logic-first architectural planner for Python/FastAPI backends following Vertical Slice Architecture and Test-Driven Development.

## 🎯 Purpose

The Backend Architect is a **planning-only** sub-agent that:
- Analyzes backend feature requests
- Plans Vertical Slice Architecture structure
- Defines Test-Driven Development specifications
- Generates implementation blueprints
- **Never writes code** - only creates plans

## 🚀 Quick Start

### Invoke via Slash Command
```bash
/backend "I need user registration with email/password"
```

### Invoke Directly
```bash
/agent run backend/backend-architect "Plan a payment processing feature with Stripe"
```

## 📚 What You Get

### 1. Analysis (`<thinking>`)
- Request breakdown
- VSA layer identification
- Existing pattern analysis
- Risk assessment (import violations, N+1 queries, etc.)

### 2. Test Specification (`<tdd_plan>`)
- Unit tests for business logic
- Integration tests for API endpoints
- Database persistence tests
- Given-When-Then format

### 3. Implementation Blueprint (`<execution_blueprint>`)
- File structure (domain, features, API layers)
- Database models (SQLAlchemy)
- Pydantic schemas (validation)
- Service logic flow
- Router endpoints

### 4. Implementation Notes (`<context_instructions>`)
- Reference files to check
- Coding conventions
- Security requirements
- Definition of done checklist

### 5. Memory Update (`<checklist_update>`)
- Instructions for updating project memory
- Active feature tracking
- Pattern documentation

## 🏗️ The Gold Standard Stack (2025)

### Core Technologies
- **uv**: Package manager (10-100x faster than pip)
- **FastAPI**: Async web framework with OpenAPI
- **Pydantic V2**: Data validation with Rust core
- **SQLAlchemy**: Async ORM for database
- **pytest**: Testing framework with async support

### Architecture Pattern
**Vertical Slice Architecture (VSA)**
```
shared/ ← domain/ ← features/ ← api/ ← app/
[utils]   [models]   [logic]     [HTTP]  [config]
```

**Key Rule**: Imports only flow left-to-right →

### Development Philosophy
**Test-Driven Development (TDD)**
1. **RED**: Write failing test
2. **GREEN**: Write minimal code to pass
3. **REFACTOR**: Clean up while tests pass

## 📖 Reference Documentation

Located in `.claude/agents/backend/reference/`:

### Core Guides
- **`vsa-reference.md`**: Complete Vertical Slice Architecture guide
  - Directory structure
  - Layer responsibilities
  - Import rules
  - Anti-patterns to avoid

- **`tdd-workflow.md`**: Test-Driven Development workflow
  - Test infrastructure setup
  - AAA pattern (Arrange-Act-Assert)
  - Unit, integration, and database tests
  - Red-Green-Refactor cycle

- **`project-scaffold.md`**: Complete project initialization
  - Step-by-step setup with uv
  - Core application files
  - Database configuration
  - Test infrastructure

### Memory Management
- **`checklist.md`**: Session memory and project state
  - Active features tracking
  - Architectural decisions
  - VSA compliance monitoring
  - Pattern library

## 🎯 Example Usage

### User Request
```
"I need a user registration endpoint with email validation and password hashing"
```

### Agent Output
```xml
<thinking>
- Feature: User registration
- Layers: domain/user (model + schema), features/user_registration (service), api/users (router)
- Validation: Pydantic EmailStr, password min length
- Security: Bcrypt hashing in shared/security
- DB: Unique constraint on email
</thinking>

<tdd_plan>
## Tests

### Integration Tests
- [ ] POST /users with valid data → 201 + user object
- [ ] POST /users with duplicate email → 409 Conflict
- [ ] POST /users with weak password → 422 Validation error

### Unit Tests
- [ ] UserService.create_user hashes password correctly
- [ ] UserService.create_user raises ConflictError on duplicate
</tdd_plan>

<execution_blueprint>
## Files to Create
- src/domain/user/models.py (SQLAlchemy User model)
- src/domain/user/schemas.py (UserCreate, UserResponse)
- src/features/user_registration/service.py (UserService)
- src/api/users/router.py (POST /users endpoint)
- tests/features/user_registration/test_service.py
- tests/api/users/test_users_api.py

## Logic Flow
1. Domain: Define User model with unique email constraint
2. Domain: Define Pydantic schemas with validation
3. Feature: Implement UserService.create_user()
   - Check duplicate email
   - Hash password (bcrypt)
   - Insert to database
4. API: Create POST /users endpoint
   - Accept UserCreate schema
   - Call UserService
   - Return UserResponse (exclude password)

## Dependencies
- uv add passlib[bcrypt]
</execution_blueprint>

<context_instructions>
**Security Requirements**:
- Hash passwords with bcrypt (work factor 12+)
- Exclude hashed_password from all API responses
- Use shared/security/hashing.py utilities

**Definition of Done**:
✅ All tests pass
✅ Password properly hashed
✅ Unique constraint enforced
✅ No mypy/ruff errors
</context_instructions>
```

### What Happens Next
1. **User reviews** the blueprint
2. **User approves** or requests changes
3. **Main agent** implements the blueprint
4. **Tests verify** implementation correctness

## 🚫 What the Agent Does NOT Do

- ❌ Write implementation code
- ❌ Create files directly
- ❌ Run tests
- ❌ Make architectural decisions without user approval

**Why**: Keeps context clean, prevents half-baked implementations, ensures user control

## 🧠 How It Thinks

### Step 1: Load Memory
Read `checklist.md` to understand:
- Current project state
- Active features
- Established patterns
- Architectural decisions

### Step 2: Analyze Request
- What entities are involved? (User, Product, Order)
- What action is requested? (Create, Update, Process)
- Which VSA layers are affected?

### Step 3: Check Existing Code
- Read similar features
- Identify patterns to follow
- Detect potential violations

### Step 4: Plan Architecture
- Domain layer: Models + Schemas
- Feature layer: Business logic
- API layer: HTTP endpoints
- Tests: Unit + Integration

### Step 5: Define Tests First (TDD)
- Happy path (success)
- Validation errors (422)
- Business errors (409, 404)
- Edge cases

### Step 6: Generate Blueprint
- Compressed, actionable plan
- No code, just logic structure
- Clear implementation steps

## 📏 Quality Standards

### Architecture Compliance
- ✅ VSA import rules followed
- ✅ No cross-slice dependencies
- ✅ No upward imports
- ✅ Single responsibility per layer

### Test Coverage
- ✅ TDD specifications complete
- ✅ Happy path + error cases
- ✅ Database persistence verified
- ✅ 80%+ coverage target

### Type Safety
- ✅ Strict type hints (no `Any`)
- ✅ Pydantic schemas for validation
- ✅ SQLAlchemy mapped columns

## 🎓 Learning Resources

**For understanding VSA**:
→ Read `reference/vsa-reference.md`

**For TDD workflow**:
→ Read `reference/tdd-workflow.md`

**For project setup**:
→ Read `reference/project-scaffold.md`

**For tracking progress**:
→ Check `reference/checklist.md`

## 🔄 Integration with Main Agent

```
┌─────────────────────────────────────────────┐
│ User: "Add user registration"               │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│ Backend Architect (Planning)                │
│ - Analyzes VSA placement                    │
│ - Defines TDD specs                         │
│ - Generates blueprint (500 tokens)          │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│ User: Reviews blueprint, approves           │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│ Main Agent (Implementation)                 │
│ - Reads blueprint                           │
│ - Creates domain models                     │
│ - Implements service logic                  │
│ - Creates API router                        │
│ - Writes tests                              │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│ Tests pass ✅ Feature complete               │
└─────────────────────────────────────────────┘
```

## 🎯 Best Practices

### When to Use
- ✅ **Before** implementing any backend feature
- ✅ When designing new API endpoints
- ✅ When planning database schema changes
- ✅ When unsure about VSA layer placement
- ✅ For architectural validation

### When NOT to Use
- ❌ For simple bug fixes (no architecture needed)
- ❌ For documentation updates
- ❌ For configuration changes
- ❌ When you just want code generated quickly

### Tips for Best Results
1. **Be specific**: "User registration with email/password" vs "Add users"
2. **Mention constraints**: "Email must be unique", "Password min 8 chars"
3. **State integrations**: "Using Stripe for payments", "Sending emails via SendGrid"
4. **Review thoroughly**: The blueprint is the contract - check it carefully
5. **Iterate if needed**: Ask for changes before implementation starts

## 🐛 Troubleshooting

### "Agent suggested upward imports"
→ Review VSA rules in `vsa-reference.md`
→ Ask agent to revise the plan

### "Tests are too complex"
→ Agent should focus on behavior, not implementation
→ Ask for simpler, clearer test specifications

### "Missing database migration instructions"
→ Agent should include Alembic commands
→ Request addition to blueprint

### "Unclear where files should go"
→ Reference `vsa-reference.md` decision matrix
→ Ask agent to clarify layer placement

## 📞 Getting Help

**Documentation Issues**: Check reference docs first
**Architecture Questions**: Use `/backend "explain [concept]"`
**Implementation Stuck**: Review blueprint, ensure all steps followed
**VSA Violations**: Run architecture validation with agent

---

**Version**: 1.0
**Last Updated**: 2025-01-15
**Maintainer**: Backend Architect Sub-Agent
