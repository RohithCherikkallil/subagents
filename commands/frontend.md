# Frontend Architecture Command

Run the Frontend Architect sub-agent to plan and design React/Tailwind features following Feature-Sliced Design (FSD) principles.

**Usage**: `/frontend [your request]`

**Examples**:
- `/frontend I need a user login form`
- `/frontend Review my src/ structure for FSD compliance`
- `/frontend Break down the UserProfile component`
- `/frontend Plan a dark mode toggle for the navbar`

---

**This command will**:
1. Invoke the `frontend-architect` sub-agent
2. Analyze your request in the context of FSD architecture
3. Generate a structured blueprint with:
   - TDD test specifications
   - File structure plan
   - Logic and data flow
   - Implementation instructions

---

Invoke the frontend-architect sub-agent with the user's request:

```
/agent run frontend/frontend-architect "$@"
```

**Note**: The frontend-architect is a **logic-only** agent. It will NOT write code - only create architectural blueprints. Review the blueprint, then ask the main agent to implement it.
