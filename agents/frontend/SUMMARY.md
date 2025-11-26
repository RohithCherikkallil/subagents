# Frontend Architect: Complete System Summary

**Last Updated**: November 27, 2025

---

## 🎯 System Overview

The **Frontend Architect** is a specialized sub-agent for React + Tailwind projects that enforces Feature-Sliced Design (FSD) and Test-Driven Development (TDD). It operates on a **logic-first, never-code** principle with persistent memory.

---

## 📂 File Structure

```
.claude/agents/frontend/
├── frontend-architect.md           # Sub-agent definition (398 lines)
└── reference/                      # Reference materials (4 files)
    ├── checklist.md                # Memory system (208 lines)
    ├── CHECKLIST_GUIDE.md          # Memory usage guide (278 lines)
    ├── fsd-reference.md            # Complete FSD guide (499 lines)
    └── quick-reference.md          # Cheat sheet (214 lines)

Total: ~1,600 lines of documentation
```

---

## ⚡ Key Features

### 1. Logic-First Planning
- **Read-only agent**: Cannot write code, only creates blueprints
- **Structured output**: `<thinking>`, `<tdd_plan>`, `<execution_blueprint>`, `<context_instructions>`, `<checklist_update>`
- **Context isolation**: Analysis stays in sub-agent, only clean blueprint returns to main context

### 2. FSD Lite Enforcement
- **6-layer hierarchy**: `shared/ → entities/ → features/ → widgets/ → pages/ → app/`
- **Unidirectional imports**: Enforces downward dependencies only
- **Anti-pattern detection**: Catches upward imports, cross-layer violations, god components

### 3. Test-Driven Development
- **Tests-first mandate**: Define acceptance criteria before implementation
- **Gherkin format**: Given/When/Then specifications
- **User behavior focus**: Test what users see, not implementation details

### 4. Persistent Memory (NEW)
- **checklist.md**: Context-efficient memory across sessions
- **Tracks**: Active features, architectural decisions, patterns, project structure
- **Auto-updates**: Frontend architect outputs update instructions, main agent executes
- **Context hygiene**: < 500 lines total, memory section < 300 words

---

## 🔄 Complete Workflow

### Step 1: User Invokes
```bash
/frontend "I need a login feature"
```

### Step 2: Frontend Architect Process
```
1. Load Memory
   cat .claude/agents/frontend/reference/checklist.md
   ↓
2. Read Context
   ls src/, grep patterns, read similar code
   ↓
3. Analyze
   <thinking> section (hidden from main context)
   ↓
4. Define Tests
   <tdd_plan> with Given/When/Then specs
   ↓
5. Create Blueprint
   <execution_blueprint> with file structure, logic flow
   ↓
6. Add Instructions
   <context_instructions> for main agent
   ↓
7. Output Checklist Update
   <checklist_update> with status tracking instructions
```

### Step 3: User Reviews & Approves
```
User reviews blueprint (not code), gives feedback if needed
```

### Step 4: Main Agent Implements
```bash
User: "Main agent, implement the blueprint above and update checklist"

Main Agent:
1. Reads blueprint
2. Creates files
3. Writes code
4. Runs tests
5. Updates checklist:
   - Moves feature from Active → Complete
   - Updates Memory section
   - Marks structure map
```

### Step 5: Next Session (Continuity)
```
Next time frontend architect is invoked:
1. Loads checklist (has memory of login feature)
2. Sees established patterns (form validation)
3. Reuses patterns for consistency
4. Faster planning with context
```

---

## 📋 Checklist System (Memory)

### Purpose
- **Persistent memory** across sessions
- **Context-efficient** (no code, just status)
- **Pattern library** (reusable conventions)
- **Architectural continuity** (track decisions)

### Structure
```
🎯 Active Features          → Current work status
✅ Completed Features        → Recently finished
🚫 Blocked/Deferred          → Issues to resolve
📋 Architecture Decisions    → Key choices made
🏗️ Project Structure Map     → What exists vs. planned
⚠️ FSD Violations            → Issues to fix
📝 Pattern Library           → Reusable patterns
🧠 MEMORY Section            → Latest status (< 300 words)
```

### Update Protocol
- **After blueprint**: Add to Active Features
- **After implementation**: Move to Complete, update Memory
- **On decision**: Log in Architecture Decisions
- **On pattern**: Add to Pattern Library
- **Weekly**: Prune old completed features
- **Always**: Keep under 500 lines total

---

## 🚀 Usage Examples

### Example 1: First Feature
```bash
/frontend "Create login form"

Architect:
- Loads checklist (empty, fresh project)
- Creates blueprint for features/auth-login
- Defines TDD specs
- Outputs checklist update: Add to Active Features

User: "Main agent, implement and update checklist"

Main Agent:
- Creates src/features/auth-login/
- Implements LoginForm with Zod validation
- Runs tests
- Updates checklist:
  ✅ Login feature complete
  📝 Pattern: Form validation with Zod
  🧠 Memory: "Login implemented, Zod pattern established"
```

### Example 2: Next Feature (With Memory)
```bash
/frontend "Add signup form"

Architect:
- Loads checklist
- Sees: Login complete, Zod pattern established
- Reuses Zod pattern for signup
- Creates blueprint referencing existing pattern
- Faster planning (no need to re-decide validation approach)

User: "Main agent, implement and update checklist"
```

**Result**: Consistency across features, faster planning with memory

---

## 📊 Benefits

### Context Efficiency
- **Architect analysis**: 10K tokens compressed to 500-token blueprint
- **Checklist memory**: Project state in ~200 lines, not scattered across conversations
- **No code bloat**: Checklist tracks status, not implementation
- **Pruning protocol**: Weekly cleanup prevents memory bloat

### Quality Assurance
- **TDD mandate**: Tests defined before code
- **FSD enforcement**: Architectural violations caught in planning
- **Pattern consistency**: Reuse established conventions
- **Architectural continuity**: Decisions tracked and followed

### Developer Experience
- **Flow maintenance**: Review blueprints, not code diffs
- **Session continuity**: Resume work with full context
- **Faster iteration**: Established patterns speed up planning
- **Transparency**: Checklist shows project status at a glance

---

## 🎓 Best Practices

### For Users:
1. **Always invoke architect first**: `/arch` before asking main agent to code
2. **Review blueprints carefully**: Cheaper to change plans than code
3. **Update checklist consistently**: After every implementation
4. **Prune weekly**: Keep checklist lean (< 500 lines)
5. **Trust the process**: Read → Plan → Blueprint → Implement → Update

### For Maintenance:
- **Weekly**: Prune completed features > 7 days old
- **Monthly**: Archive old architectural decisions
- **Always**: Keep Memory section < 300 words
- **Never**: Add code to checklist (file paths only)

---

## 🔧 Files Reference

### frontend-architect.md (398 lines)
- Sub-agent definition
- FSD rules and layer responsibilities
- TDD requirements
- Workflow (Read → Analyze → Blueprint → Update)
- Memory management instructions
- Example blueprints

### checklist.md (208 lines)
- Active features tracking
- Architecture decisions log
- Project structure map
- Pattern library
- FSD violations tracking
- Memory section (< 300 words)
- Statistics and status

### CHECKLIST_GUIDE.md (278 lines)
- Complete guide to checklist system
- Update protocol
- Context efficiency rules
- Maintenance schedule
- Example session flows
- Key principles

### fsd-reference.md (499 lines)
- Complete FSD Lite guide
- All 6 layers with examples
- Import rules (visual + code)
- Decision trees
- Common violations and fixes
- Feature anatomy
- Checklists

### quick-reference.md (214 lines)
- Ultra-fast lookup
- Layer hierarchy (one-liner)
- "Where does this go?" table
- Feature structure template
- Common patterns
- TDD template
- Red flags
- Memory system summary

---

## 📈 Statistics

- **Total documentation**: ~1,600 lines
- **Context-efficient**: All reference materials < 1,200 lines
- **Checklist capacity**: < 500 lines (with pruning)
- **Memory section**: < 300 words
- **Blueprint output**: ~500 tokens (vs. 10K analysis)

---

## 🎯 Command Usage

```bash
# Invoke frontend architect
/frontend "your request here"

# Examples
/frontend "Create login feature"
/frontend "Review src/ structure for FSD compliance"
/frontend "Plan dark mode toggle for navbar"
/frontend "Break down UserProfile component"
```

---

## ✨ What Makes This Special

1. **Logic-first, never-code**: Plans only, prevents spaghetti
2. **Context isolation**: Analysis stays in sub-agent session
3. **Persistent memory**: Checklist maintains state across sessions
4. **Pattern library**: Reuse established conventions
5. **TDD enforcement**: Tests define "done", not vibes
6. **FSD compliance**: Unidirectional imports, no violations
7. **Vibe coding aligned**: Maintains flow while adding discipline

---

**Result**: A complete architectural system that combines speed (vibe coding) with quality (TDD + FSD) and memory (checklist), all while maintaining context efficiency.
