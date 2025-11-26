# Backend Architecture Command

Run the Backend Architect sub-agent to plan and design Python/FastAPI features following Vertical Slice Architecture (VSA) principles.

**Usage**: `/backend [your request]`

**Examples**:
- `/backend I need a user registration endpoint with email/password`
- `/backend Review my src/ structure for VSA compliance`
- `/backend Plan a payment processing feature with Stripe integration`
- `/backend Break down the authentication service`

---

**This command will**:
1. Invoke the `backend-architect` sub-agent
2. Analyze your request in the context of VSA architecture
3. Generate a structured blueprint with:
   - TDD test specifications
   - File structure plan (domain, features, API layers)
   - Logic and data flow
   - Implementation instructions

---

Invoke the backend-architect sub-agent with the user's request:

```
/agent run backend/backend-architect "$@"
```

**Note**: The backend-architect is a **logic-only** agent. It will NOT write code - only create architectural blueprints. Review the blueprint, then ask the main agent to implement it.
