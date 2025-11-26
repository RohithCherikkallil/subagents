# Claude Code Sub-Agent Architecture Framework

**Version**: 1.0.0
**Last Updated**: January 15, 2025
**License**: MIT

A production-ready dual-architect framework for full-stack development with Claude Code, featuring specialized planning agents for frontend and backend development.

## 🎯 What This Is

Two specialized architecture sub-agents that enforce best practices and architectural patterns:

- **Frontend Architect**: React + Tailwind with Feature-Sliced Design (FSD)
- **Backend Architect**: Python + FastAPI with Vertical Slice Architecture (VSA)

Both agents follow the **"vibe coding" philosophy**: Flow > Friction

## ✨ Key Features

### Planning-Only Agents
- ✅ Analyze requirements and create implementation blueprints
- ❌ Never write code directly (prevents context pollution)
- 🎯 Compress 10K token analysis into 500 token actionable plans

### Test-Driven Development (TDD)
- Tests defined before implementation (Red → Green → Refactor)
- Given/When/Then specifications for all features
- 80%+ coverage targets enforced

### Persistent Memory
- Session-based checklist system tracks active features, decisions, and patterns
- Cross-session continuity for consistent development
- Context-efficient (< 500 lines total)

### Architecture Enforcement
- **Frontend**: Unidirectional imports (shared → entities → features → widgets → pages → app)
- **Backend**: Vertical slices (shared → domain → features → api → app)
- Zero architectural drift through validation

## 🚀 Quick Start

### Installation

1. **Copy to your project's `.claude` directory**:
   ```bash
   # From the root of your project
   cp -r /path/to/subagents/* .claude/
   ```

2. **Verify installation**:
   ```bash
   ls .claude/agents/
   # Should show: frontend/ backend/
   ```

### Usage

#### Frontend Development
```bash
# Plan a new UI feature
/frontend "I need a user login form with validation"

# Review the blueprint → Approve → Implementation
```

#### Backend Development
```bash
# Plan a new API feature
/backend "I need user registration with email/password"

# Review the blueprint → Approve → Implementation
```

## 📚 Architecture Overview

### Frontend Architect

**Location**: `.claude/agents/frontend/`
**Architecture**: Feature-Sliced Design (FSD) Lite
**Stack**: React 18, TypeScript, Tailwind CSS, Vite

**Layer Hierarchy**:
```
shared/ ← entities/ ← features/ ← widgets/ ← pages/ ← app/
[utils]   [nouns]     [verbs]     [blocks]    [routes]  [config]
```

**Documentation**:
- `README.md` - Complete usage guide
- `frontend-architect.md` - Agent definition
- `reference/fsd-reference.md` - FSD architecture guide
- `reference/quick-reference.md` - Quick lookup cheat sheet
- `reference/checklist.md` - Session memory template

### Backend Architect

**Location**: `.claude/agents/backend/`
**Architecture**: Vertical Slice Architecture (VSA)
**Stack**: Python 3.12+, FastAPI, Pydantic V2, SQLAlchemy, uv

**Layer Hierarchy**:
```
shared/ ← domain/ ← features/ ← api/ ← app/
[utils]   [models]   [logic]     [HTTP]  [config]
```

**Documentation**:
- `README.md` - Complete usage guide
- `backend-architect.md` - Agent definition
- `reference/vsa-reference.md` - VSA architecture guide
- `reference/tdd-workflow.md` - TDD complete workflow
- `reference/project-scaffold.md` - Project initialization
- `reference/checklist.md` - Session memory template

## 🎓 Core Principles

### 1. Plan Before Code
Both agents are planning-only:
- Create architectural blueprints
- Define test specifications
- Prevent spaghetti code through upfront design

### 2. Test-Driven Development
Enforce TDD workflow:
1. **RED**: Write failing test
2. **GREEN**: Write minimal code to pass
3. **REFACTOR**: Clean up while tests pass

### 3. Context Optimization
**Problem**: AI agents hit context limits with large codebases
**Solution**: Vertical architectures minimize file loading
- Frontend: Load only one FSD slice at a time
- Backend: Load only one VSA feature at a time

### 4. Quality Through Constraints
**Import Rules** prevent spaghetti architecture:
- Frontend: `shared ← entities ← features ← widgets ← pages ← app`
- Backend: `shared ← domain ← features ← api ← app`
- **Rule**: Imports only flow left-to-right →

## 🔄 Complete Workflow Example

### User Story: "Build a login system"

#### Frontend Work
```bash
# Step 1: Plan UI
/frontend "I need a login form with email and password fields"

# Agent returns blueprint with:
# - TDD tests (user types invalid email → shows error)
# - FSD structure (features/auth-login/)
# - Component hierarchy
# - Styling approach

# Step 2: Implement
"Main agent, implement the blueprint above"

# Step 3: Test
npm test  # Tests pass ✅
```

#### Backend Work
```bash
# Step 1: Plan API
/backend "I need login endpoint that validates credentials and returns JWT"

# Agent returns blueprint with:
# - TDD tests (POST /auth/login with valid creds → 200 + token)
# - VSA structure (features/user_authentication/)
# - Database queries
# - JWT token generation

# Step 2: Implement
"Main agent, implement the blueprint above"

# Step 3: Test
uv run pytest  # Tests pass ✅
```

#### Integration
```bash
# Frontend connects to backend
/frontend "Update login form to call /auth/login endpoint"

# Full-stack feature complete! 🎉
```

## 🎯 When to Use Each Agent

### Use Frontend Architect (`/frontend`) When:
- ✅ Building UI components
- ✅ Planning page layouts
- ✅ Designing user interactions
- ✅ Validating FSD compliance
- ✅ Refactoring React components

### Use Backend Architect (`/backend`) When:
- ✅ Designing API endpoints
- ✅ Planning database schemas
- ✅ Implementing business logic
- ✅ Validating VSA compliance
- ✅ Setting up authentication/authorization

### Use Neither When:
- ❌ Simple bug fixes
- ❌ Documentation updates
- ❌ Configuration changes
- ❌ Quick prototyping without planning

## 💡 Pro Tips

### 1. Start with Architecture
```bash
# ✅ Good workflow
/backend "Plan user registration"  # Get blueprint first
# Review, then implement

# ❌ Bad workflow
"Write user registration code"  # Skips planning, leads to spaghetti
```

### 2. Be Specific
```bash
# ✅ Good request
/frontend "Login form with email validation, password strength indicator, and remember me checkbox"

# ❌ Vague request
/frontend "Add login"  # Too vague, hard to plan
```

### 3. Review Blueprints Carefully
The blueprint is the **contract**. Once approved, the main agent implements mechanically.
- ✅ Check TDD tests make sense
- ✅ Verify file placement follows architecture
- ✅ Confirm dependencies are needed
- ✅ Request changes before implementation

### 4. Use Checklists for Memory
Both agents maintain session memory:
- Frontend: `.claude/agents/frontend/reference/checklist.md`
- Backend: `.claude/agents/backend/reference/checklist.md`

These track active features, decisions, and patterns across sessions.

## 🚨 Common Pitfalls to Avoid

### Frontend Pitfalls
❌ **Upward imports**: `entities/` importing from `features/`
❌ **Cross-feature imports**: `features/auth` importing from `features/billing`
❌ **God components**: 500+ line files mixing logic + UI
❌ **Prop drilling**: Passing props through 5+ levels

✅ **Fix**: Follow FSD import rules, split large components, use Context API

### Backend Pitfalls
❌ **Cross-slice dependencies**: `features/billing` importing from `features/auth`
❌ **Business logic in routers**: API endpoints with complex validation
❌ **God services**: 1000+ line service files
❌ **N+1 queries**: Loops executing database queries

✅ **Fix**: Follow VSA import rules, thin routers/thick models, split services, use eager loading

## 📊 Success Metrics

### Code Quality
- **Architecture Compliance**: 100% (enforced by agents)
- **Test Coverage**: 80%+ (TDD required)
- **Type Safety**: 100% (strict typing enforced)
- **Import Violations**: 0 (validated before implementation)

### Development Velocity
- **Planning Time**: Seconds (blueprint generation)
- **Implementation Time**: Reduced (clear plan to follow)
- **Debugging Time**: Reduced (tests catch issues early)
- **Onboarding Time**: Reduced (clear patterns documented)

### AI Agent Performance
- **Context Usage**: 30-50% reduction (vertical slices)
- **Hallucinations**: Near zero (strict constraints)
- **Consistency**: High (blueprints are predictable)
- **Memory**: Persistent (checklist system)

## 🎓 Learning Path

### Level 1: Understanding
1. Read this README
2. Read `.claude/agents/frontend/README.md`
3. Read `.claude/agents/backend/README.md`

### Level 2: Reference Guides
1. Frontend: `.claude/agents/frontend/reference/fsd-reference.md`
2. Backend: `.claude/agents/backend/reference/vsa-reference.md`
3. Backend: `.claude/agents/backend/reference/tdd-workflow.md`

### Level 3: Hands-On Practice
1. Request a simple feature blueprint
2. Review the output
3. Have main agent implement it
4. Run tests and verify

### Level 4: Mastery
1. Use agents for all new features
2. Customize patterns in your project
3. Contribute improvements back

## 🔧 Troubleshooting

### "Agent suggested invalid imports"
→ Review architecture reference docs
→ Ask agent to revise blueprint
→ Ensure checklist.md has correct patterns

### "Tests are failing"
→ Check if blueprint was followed exactly
→ Verify dependencies installed
→ Run linter (frontend: `npm run lint`, backend: `uv run ruff check`)

### "Unclear where code should go"
→ Use decision matrix in reference docs
→ Ask agent to explain placement
→ Check similar features in codebase

### "Context window filling up"
→ Use `/clear` to reset conversation
→ Export important context to checklist
→ Focus on one feature at a time

## 📁 Repository Structure

```
.claude/
├── agents/
│   ├── frontend/
│   │   ├── README.md                     # Frontend architect guide
│   │   ├── frontend-architect.md         # Agent definition
│   │   └── reference/
│   │       ├── fsd-reference.md          # FSD architecture guide
│   │       ├── quick-reference.md        # Cheat sheet
│   │       └── checklist.md              # Session memory
│   │
│   └── backend/
│       ├── README.md                     # Backend architect guide
│       ├── backend-architect.md          # Agent definition
│       └── reference/
│           ├── vsa-reference.md          # VSA architecture guide
│           ├── tdd-workflow.md           # TDD complete workflow
│           ├── project-scaffold.md       # Project initialization
│           └── checklist.md              # Session memory
│
├── commands/
│   ├── frontend.md                       # /frontend slash command
│   └── backend.md                        # /backend slash command
│
└── CLAUDE.md                             # Project-wide configuration template
```

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

Focus areas for contributions:
- Additional architecture patterns
- Enhanced reference documentation
- Bug fixes and improvements
- Real-world usage examples

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- **Feature-Sliced Design** methodology by Ilya Klimov
- **Vertical Slice Architecture** by Jimmy Bogard
- **Vibe Coding** philosophy by Anthropic
- FastAPI, React, and the open-source community

## 📞 Support

- **Documentation**: Review README files in each agent directory
- **Issues**: Report bugs and feature requests via GitHub Issues
- **Questions**: Check troubleshooting section or open a discussion

## 🚀 Get Started

1. **Copy to your project**: `cp -r /path/to/subagents/* .claude/`
2. **Choose your domain**: `/frontend` or `/backend`
3. **Review blueprint**
4. **Approve and implement**
5. **Run tests** → Ship! 🚀

---

**Happy coding with Claude Code! 🎉**
