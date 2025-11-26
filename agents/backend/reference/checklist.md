# Backend Architecture Checklist

Session memory for the backend-architect agent. Updated after each blueprint creation.

## 🎯 Active Features

*Currently implementing features with status tracking*

<!-- Example:
### User Registration
**Layer**: features/user-registration
**Status**: 🟡 Implementing
**TDD**: ✅ Defined
**VSA**: ✅ Compliant
**Dependencies**: passlib, domain/user
**Notes**: Basic email/password registration with unique constraint
-->

## ✅ Completed Features

*Recently completed features (last 7 days)*

<!-- Archive older entries to keep checklist lean -->

## 🏗️ Project Structure Map

### Current Layers
```
src/
├── app/              [ ] Configured
│   ├── main.py       [ ] Created
│   ├── config.py     [ ] Created
│   └── db/           [ ] Configured
├── shared/           [ ] Configured
│   ├── utils/        [ ] Created
│   └── security/     [ ] Created
├── domain/           [ ] Configured
├── features/         [ ] Configured
└── api/              [ ] Configured
```

### Implemented Features
*Track vertical slices*

- [ ] Health check endpoint

## 📐 Architecture Decisions

*Log important architectural choices*

<!-- Example:
**Date**: 2025-01-15
**Decision**: Use SQLite for tests instead of PostgreSQL
**Rationale**: Faster test execution, no Docker dependency
**Impact**: Test isolation improved, CI/CD simplified
-->

## 🚨 VSA Violations

*Track and resolve import violations*

<!-- Example:
**File**: features/billing/service.py
**Violation**: Imported from features/users
**Status**: 🟡 Pending fix
**Resolution**: Extract shared logic to domain/user/service.py
-->

## 🔧 Pattern Library

*Established coding patterns for consistency*

### Database Queries
- [ ] Use `AsyncSession` for all DB operations
- [ ] Use `select()` over `query()`
- [ ] Add `joinedload()` for eager loading

### Error Handling
- [ ] Raise domain exceptions from services
- [ ] Convert to HTTPException in routers
- [ ] Include error details in response

### Validation
- [ ] Pydantic schemas in `domain/[entity]/schemas.py`
- [ ] Field validators for simple rules
- [ ] Model validators for cross-field logic

### Testing
- [ ] AAA pattern (Arrange-Act-Assert)
- [ ] One assertion focus per test
- [ ] Transaction rollback in fixtures

## 💾 Memory (Session Context)

*Latest changes and next steps*

**Latest Change**: Checklist initialized
**Next Steps**: Create first feature blueprint
**Patterns**: None established yet

---

**Last Updated**: 2025-01-15
**Total Features**: 0
**Test Coverage**: N/A
**VSA Compliance**: ✅

---

## 📝 Usage Notes

**For Backend Architect Agent**:
1. Read this file FIRST before analyzing requests
2. Update after every blueprint creation
3. Keep entries under 50 words each
4. Archive completed features older than 7 days
5. NO code blocks (status only)

**For Main Agent**:
1. Update after implementation complete
2. Move features from Active → Completed
3. Mark structure map items as ✅
4. Add new patterns discovered

**Hygiene Rules**:
- Weekly: Prune old completed features
- Monthly: Archive old architecture decisions
- Always: Keep total under 500 lines
