# FSD Lite: Quick Reference Cheat Sheet

**Ultra-fast lookup for common patterns**

---

## The 6 Layers (In Order)

```
shared/ → entities/ → features/ → widgets/ → pages/ → app/
[utils]   [nouns]     [verbs]     [blocks]    [routes]  [config]
```

**Rule**: Imports only flow →

---

## "Where Does This Go?" Decision

| You're Building... | Layer | Example |
|-------------------|-------|------------|
| Reusable Button | `shared/ui/` | Button, Input, Card |
| Date formatter | `shared/lib/` | formatDate, cn |
| User display card | `entities/user/ui/` | UserCard, UserAvatar |
| Login form | `features/auth-login/` | LoginForm component |
| Navigation bar | `widgets/navbar/` | Navbar with toggle + menu |
| Home page | `pages/home/` | HomePage assembly |
| Theme provider | `app/providers/` | ThemeProvider context |

---

## Import Rules (One-Liner)

**Can Import**: Only layers to the left
**Can't Import**: Anything to the right, or same layer

```
shared/  ← entities/ ← features/ ← widgets/ ← pages/ ← app/
(nothing)  (shared)   (shared,    (shared,    (all)    (all)
                       entities)   entities,
                                  features)
```

---

## Feature Structure Template

```
features/[feature-name]/
├── ui/
│   ├── Component.tsx
│   └── Component.test.tsx
├── model/
│   ├── useHook.ts
│   ├── types.ts
│   └── schemas.ts      # Zod validation
└── index.ts            # Public API
```

**index.ts Pattern**:
```typescript
export { Component } from './ui/Component'
export { useHook } from './model/useHook'
export type { Type } from './model/types'
```

---

## Common Patterns

### Authentication Feature
```
features/auth-login/
├── ui/LoginForm.tsx          # Form UI
├── model/
│   ├── useLogin.ts           # Login logic
│   ├── types.ts              # LoginCredentials, LoginResponse
│   └── schemas.ts            # Zod: email, password validation
└── index.ts
```

### Domain Entity
```
entities/user/
├── ui/
│   ├── UserAvatar.tsx        # Display only
│   └── UserCard.tsx          # Display only
├── model/
│   ├── types.ts              # User interface
│   └── queries.ts            # React Query hooks (read-only)
└── index.ts
```

### Compositional Widget
```
widgets/navbar/
├── ui/Navbar.tsx             # Composes ThemeToggle + UserMenu
└── index.ts
```

---

## TDD Test Template

```typescript
describe('ComponentName', () => {
  it('shows expected behavior', async () => {
    // Given: Initial state
    const { getByRole } = render(<Component />)

    // When: User action
    await userEvent.click(getByRole('button', { name: /submit/i }))

    // Then: Expected outcome
    expect(getByText(/success/i)).toBeInTheDocument()
  })
})
```

---

## Styling Pattern

**Don't**:
```tsx
<div className="p-4 bg-red-500 text-white rounded-lg" />
```

**Do**:
```tsx
// In blueprint: "Padding: standard, Background: danger-surface, Radius: card"
<div className={cn('p-spacing-md bg-danger-surface rounded-card')} />
```

---

## Path Aliases

```typescript
import { Button } from '@/shared/ui/Button'
import { User } from '@/entities/user'
import { LoginForm } from '@/features/auth-login'
import { Navbar } from '@/widgets/navbar'
import { HomePage } from '@/pages/home'
```

---

## Red Flags 🚨

| You See... | Problem | Fix |
|-----------|---------|-----|
| `entities/user` imports from `features/` | Upward import | Extract to `shared/` |
| `features/login` imports `features/signup` | Cross-layer | Extract shared to `entities/` |
| 500-line component file | God component | Split into layers |
| `className="mt-4 p-8"` | Magic numbers | Use design tokens |
| Props through 5 levels | Prop drilling | Use Context |

---

## Quick Checklist: New Feature

- [ ] Name follows pattern: `[verb]-[noun]` (e.g., `auth-login`, `product-add-to-cart`)
- [ ] Created in `features/[name]/`
- [ ] Has `ui/` and `model/` folders
- [ ] Has `index.ts` public API
- [ ] Tests co-located (`.test.tsx` next to component)
- [ ] Only imports from `shared/` and `entities/`
- [ ] Zod schema for any form inputs

---

## Emergency Reference: Layer Rules

| Layer | Business Logic? | Can Import |
|-------|----------------|------------|
| `shared/` | ❌ | Nothing |
| `entities/` | ❌ (read-only) | `shared/` |
| `features/` | ✅ | `shared/`, `entities/` |
| `widgets/` | ⚠️ (orchestration) | `shared/`, `entities/`, `features/` |
| `pages/` | ❌ (composition) | All below |
| `app/` | ⚠️ (config) | All |

---

## 🧠 Memory System: checklist.md

**Purpose**: Persistent memory across sessions

**What's Tracked**:
- ✅ Active features and status
- 🏗️ Current project structure
- 📋 Architectural decisions
- ⚠️ FSD violations
- 📝 Established patterns
- 🧠 Latest changes (Memory section)

**Update After**:
- Blueprint created → Add to Active Features
- Implementation done → Move to Complete
- Decision made → Log in Decisions
- Pattern established → Add to Pattern Library

**Keep Lean**:
- No code snippets
- No verbose explanations
- Memory section < 300 words
- Total checklist < 500 lines

**Load First**: Always `cat checklist.md` before planning

---

**Bookmark this page. Reference it before creating any new file.**
