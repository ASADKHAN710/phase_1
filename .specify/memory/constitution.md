# AI-Native Todo Application Constitution

## Core Principles

### Simplicity First and Phase Isolation
Each phase must be minimal, focused, and self-contained with no future-phase assumptions or premature abstractions. Every phase has clear scope boundaries, explicit inputs and outputs, and defined success criteria with no hidden state except where explicitly specified.

### Deterministic Behavior and Explicit Specifications
Non-AI phases must have deterministic behavior with specifications written before implementation. Console output must be human-readable and deterministic, errors must be explicit and informative, and naming must be clear, boring, and intention-revealing.

### Progressive Enhancement and Production Mindset
Progressive enhancement over rewrites with a production mindset even for learning phases. Each phase builds upon the previous one without rewrites, maintaining backward compatibility where appropriate and following the philosophy of starting simple with YAGNI principles.

### Claude Code as Sole Implementation Agent
Claude Code serves as the exclusive implementation agent with all implementation following Spec-Kit Plus planning and structure. Every change follows the smallest viable diff principle with no unrelated edits to maintain focus and clarity.

### Phase-wise Development with Strict Constraints
Sequential phase development with no skipping phases and no mixing of infrastructure concerns into application logic. Each phase has specific technology requirements and constraints that must be strictly followed, with no AI behavior before Phase III and no persistence in Phase I.

### Documentation and Specification Discipline
Specifications before code with phase-specific plans only and no undocumented behavior. All assumptions must be written down with README-style clarity even for internal specs, and all external dependencies must be explicitly approved before use.

## Phase-wise Philosophy and Standards

### Phase I: In-Memory Console Application
Language: Python; Runtime: In-memory only (no files, no databases); Interface: Console-based; Frameworks: None unless explicitly approved; Spec-Kit required for planning and structure. Focus on correctness, clarity, and learning over performance with zero external dependencies.

### Phase II: Full-Stack with Real Persistence
Frontend: Next.js; Backend: FastAPI; ORM: SQLModel; Database: Neon (PostgreSQL). Clean architecture with real persistence, API discipline, and working full-stack CRUD with real database functionality.

### Phase III: AI-Powered Application
AI: OpenAI ChatKit; Agents: OpenAI Agents SDK; Protocols: Official MCP SDK. Agentic reasoning and AI-native UX with AI-powered conversational Todo interactions and intelligent task management.

### Phase IV: Reproducible Infrastructure
Containers: Docker; Orchestration: Minikube, Helm; AI Ops: kubectl-ai, kagent. Fully reproducible local Kubernetes deployment with containerized applications and orchestration.

### Phase V: Cloud-Native Systems
Messaging: Kafka; Service orchestration: Dapr; Cloud: DigitalOcean DOKS. Scalable, event-driven, cloud-native systems with production-grade deployment and event-driven architecture.

## Development Constraints and Violation Policy

### Strict Phase Boundaries
No feature creep across phases; No skipping phases; No mixing infrastructure concerns into application logic; No persistence in Phase I; No AI behavior before Phase III; One phase must be fully stable before moving to the next.

### Quality Standards
All outputs must follow user intent precisely; Console output must be human-readable and deterministic; Errors must be explicit and informative; Naming must be clear, boring, and intention-revealing; No hidden state except where explicitly specified.

### Violation Handling
Any deviation from this constitution invalidates the phase; Violations must be corrected before proceeding; Compliance verification required before phase transitions; All changes must reference code precisely with smallest viable diff principle.

## Governance

This constitution supersedes all other practices and development guidelines. Amendments require explicit documentation, approval process, and migration plan when applicable. All development must verify compliance with constitutional principles. Complexity must be justified with clear rationale. The guiding rule remains: "If it is not specified, it does not exist."

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
