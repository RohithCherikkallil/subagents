# FSD Lite: Complete Reference

**Organize by business feature, not file type** • **Imports flow left → right**

---

## The Hierarchy

```
shared/ ← entities/ ← features/ ← widgets/ ← pages/ ← app/
[utils]   [nouns]     [verbs]     [blocks]    [routes]  [config]
```

**Golden Rule**: A layer can ONLY import from layers to its left

---

## Layer Definitions

| Layer | Purpose | Can Import | Business Logic? | Structure |
|-------|---------|-----------|----------------|-----------|
| **shared/** | Reusable primitives | Nothing | ❌ No | `ui/`, `lib/`, `api/`, `config/` |
| **entities/** | Domain models (read-only) | `shared/` | ❌ No | `user/`, `product/` → `ui/`, `model/` |
| **features/** | User interactions (isolated) | `shared/`, `entities/` | ✅ Yes | `auth-login/` → `ui/`, `model/`, `index.ts` |
| **widgets/** | Compositional blocks | `shared/`, `entities/`, `features/` | ⚠️ Orchestration only | `navbar/` → `ui/`, `index.ts` |
| **pages/** | Route components | All below | ❌ Composition only | `home/` → `ui/`, `index.ts` |
| **app/** | Global config | All | ⚠️ Config only | `providers/`, `router/`, `styles/` |

---

## Layer Rules Deep Dive

### `shared/` - Domain-Agnostic Only
- ✅ Can be copy-pasted to any project
- ❌ NO knowledge of User, Product, or any business domain
- Example: Button, Input, formatDate, cn utility

### `entities/` - Read-Only Display
- ✅ Display domain data: UserAvatar, ProductCard
- ❌ NO mutations (no create/update/delete)
- ❌ NO user interactions that change state

### `features/` - Business Logic Lives Here
- ✅ API calls, form logic, state management
- ✅ Each feature is isolated and independent
- ❌ NO cross-feature imports (feature A can't import feature B)

### `widgets/` - Pure Composition
- ✅ Assembles features + entities into UI blocks
- ❌ NO business logic, just orchestration
- ❌ NO widget imports from other widgets

### `pages/` - Route Assembly
- ✅ Composes widgets into full pages
- ❌ NO business logic

### `app/` - Application Setup
- ✅ Providers, Router, global styles
- ✅ Can import from all layers

---

## Import Rules (Visual)

### ✅ ALLOWED
```typescript
// shared/ → Nothing
import { cn } from '@/shared/lib/cn'

// entities/ → shared/
import { Button } from '@/shared/ui/Button'

// features/ → shared/, entities/
import { Input } from '@/shared/ui/Input'
import { UserAvatar } from '@/entities/user'

// widgets/ → shared/, entities/, features/
import { Card } from '@/shared/ui/Card'
import { AddToCartButton } from '@/features/product-add-to-cart'

// pages/ → All below
import { Navbar } from '@/widgets/navbar'

// app/ → All
import { HomePage } from '@/pages/home'
```

### ❌ FORBIDDEN
```typescript
// Upward import
import { AddToCart } from '@/features/product-add-to-cart' // in entities/ ❌

// Cross-layer import
import { LoginForm } from '@/features/auth-login' // in features/signup/ ❌

// Sibling widget import
import { Sidebar } from '@/widgets/sidebar' // in widgets/navbar/ ❌
```

---

## Decision Tree: "Where Does This Go?"

```
Is it reusable EVERYWHERE (Button, formatDate)?
  → shared/ui/ or shared/lib/

Does it DISPLAY business data (UserCard, ProductImage)?
  → entities/[domain]/ui/

Does it HANDLE user action (Login, AddToCart)?
  → features/[action-name]/

Does it COMPOSE features (Navbar with toggle + menu)?
  → widgets/[widget-name]/

Is it a FULL PAGE (Home, Profile)?
  → pages/[route]/

Is it GLOBAL CONFIG (Provider, Router)?
  → app/
```

---

## Feature Structure Pattern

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

## Common Violations & Fixes

### Violation 1: Feature Importing Feature
```typescript
// ❌ BAD: features/user-profile/ui/Profile.tsx
import { LoginForm } from '@/features/auth-login'

// ✅ FIX: Extract shared logic to entities/
// entities/user/model/types.ts
export interface User { ... }
// Both features import from entities/
```

### Violation 2: Entity with Business Logic
```typescript
// ❌ BAD: entities/user/model/useUserUpdate.ts (mutation)

// ✅ FIX: Move to features/user-profile-edit/
```

### Violation 3: God Component
```typescript
// ❌ BAD: pages/dashboard/ui/Dashboard.tsx (500 lines, everything mixed)

// ✅ FIX: Split into layers
// entities/dashboard/model/queries.ts - Data
// features/dashboard-filters/ - Filter logic
// widgets/dashboard-stats/ - Stats composition
// pages/dashboard/ - Assembly only
```

### Violation 4: Upward Import
```typescript
// ❌ BAD: entities/user importing from features/auth

// ✅ FIX: Move common code to shared/ or entities/
```

### Violation 5: Prop Drilling
```typescript
// ❌ BAD: Props passed through 5+ levels

// ✅ FIX: Use Context in app/providers/
```

---

## Anti-Patterns Summary

| Pattern | Problem | Solution |
|---------|---------|----------|
| **Upward Import** | Lower layer imports higher layer | Move to shared/ or lower layer |
| **Cross-Layer** | Feature imports feature | Extract common to entities/ |
| **God Component** | Single file does everything | Split across layers |
| **Magic Strings** | Hardcoded values scattered | Extract to shared/config/ |
| **Prop Drilling** | Props through 5+ levels | Use Context (app/providers/) |
| **Business Logic in Entities** | Mutations in entity layer | Move to features/ |
| **No Public API** | Direct imports from internals | Create index.ts exports |

---

## Path Aliases (tsconfig.json)

```json
{
  "compilerOptions": {
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"],
      "@/shared/*": ["./src/shared/*"],
      "@/entities/*": ["./src/entities/*"],
      "@/features/*": ["./src/features/*"],
      "@/widgets/*": ["./src/widgets/*"],
      "@/pages/*": ["./src/pages/*"],
      "@/app/*": ["./src/app/*"]
    }
  }
}
```

---

## Checklist: Adding a New Feature

- [ ] Determine correct layer (use decision tree above)
- [ ] Create folder: `[layer]/[feature-name]/`
- [ ] Add `ui/` for components + tests
- [ ] Add `model/` for logic (hooks, types, schemas)
- [ ] Add `index.ts` for public API exports
- [ ] Verify imports follow FSD rules (no upward/cross-layer)
- [ ] Add Zod schema if feature has form inputs
- [ ] Co-locate tests with components

---

## Quick Lookup Table

| You're Building... | Layer | Example Path |
|-------------------|-------|--------------|
| Reusable Button | `shared/ui/` | `shared/ui/Button.tsx` |
| Date formatter | `shared/lib/` | `shared/lib/formatDate.ts` |
| User display card | `entities/user/ui/` | `entities/user/ui/UserCard.tsx` |
| Login form | `features/auth-login/` | `features/auth-login/ui/LoginForm.tsx` |
| Navigation bar | `widgets/navbar/` | `widgets/navbar/ui/Navbar.tsx` |
| Home page | `pages/home/` | `pages/home/ui/HomePage.tsx` |
| Theme provider | `app/providers/` | `app/providers/ThemeProvider.tsx` |

---

**Rule of Thumb**: If you're confused about placement, ask: "Can this be used WITHOUT knowing about my business domain?" → `shared/`. "Does it handle a user action?" → `features/`. "Does it just display data?" → `entities/`.
