# AI-Native Todo Application Constitution

## Project Overview

A progressively evolving Todo application that starts as an in-memory, console-based Python app and advances through full-stack, AI-powered, and cloud-native deployments using modern AI, backend, frontend, and DevOps technologies.

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)

**All implementation must strictly follow approved specifications.**

- No code written before spec approval
- Specs define requirements, boundaries, and acceptance criteria
- Implementation deviations require spec amendments
- Each phase must have complete specifications before development begins
- Specs live in `specs/<feature>/spec.md`

### II. Incremental Evolution

**The system evolves through clearly defined phases, each independently functional.**

- Phase boundaries are explicit and documented
- Each phase must be runnable and testable in isolation
- No phase may introduce breaking changes to previous phase contracts
- Forward compatibility considerations documented in advance
- Rollback capability maintained at phase boundaries

### III. Deterministic Core with Bounded AI

**AI is an assistant, not a source of hidden logic.**

- Non-AI components must behave deterministically
- AI behavior bounded by explicit prompts and specifications
- AI mutations only via tool/function calls with strict schemas
- No hallucinated state changes permitted
- All AI actions must be explainable and auditable

### IV. Clear Separation of Concerns

**Architecture enforces boundaries between layers and domains.**

- UI layer separated from business logic
- API contracts explicitly defined and versioned
- Data access layer isolated from presentation
- AI integration separated from core application logic
- Infrastructure as code, separate from application code

### V. Observability and Debuggability

**All system behavior must be observable and traceable.**

- Explicit logging of all state changes
- AI tool invocations and responses logged
- Database queries and mutations tracked
- API requests/responses observable
- Error paths clearly documented and logged
- No silent failures

### VI. Production-Grade Standards Applied Progressively

**Quality increases with each phase, but never degrades.**

- Phase I: Core logic fully tested
- Phase II: API contracts documented, integration tests added
- Phase III: AI guardrails, conversation logging, tool validation
- Phase IV: Container health checks, resource limits, deployment automation
- Phase V: Horizontal scaling, fault tolerance, security hardening

### VII. Explicit Over Implicit

**All contracts, assumptions, and constraints must be documented.**

- Data models explicitly defined (no implicit schema)
- API contracts use OpenAPI/JSON Schema
- Configuration externalized and versioned
- Dependencies declared in requirements/package files
- Assumptions documented in specs and architecture diagrams

## Phase-Specific Constraints

### Phase I — In-Memory Console App

**Language**: Python
**Architecture**: Single-process, in-memory state

**Requirements**:
- No external databases or network calls
- Console-based interaction only (stdin/stdout)
- Deterministic CRUD operations for todos
- Full unit test coverage for core logic
- Simple data structures (lists, dicts)
- Clear input validation and error messages

**Acceptance Criteria**:
- All todo operations (create, read, update, delete, list) functional
- Tests achieve >90% code coverage
- No external dependencies beyond Python standard library (except test framework)
- Application runs on Python 3.11+

### Phase II — Full-Stack Web Application

**Frontend**: Next.js (React)
**Backend**: FastAPI
**ORM/Data Layer**: SQLModel
**Database**: Neon (Postgres)

**Requirements**:
- RESTful API with full OpenAPI documentation
- Frontend consumes API, no direct database access
- Persistent storage replaces in-memory state
- Authentication-ready architecture (even if auth is initially stubbed)
- CORS configured appropriately
- Environment-based configuration (dev/staging/prod)

**Acceptance Criteria**:
- API endpoints fully documented via `/docs`
- Database migrations managed and reversible
- Frontend/backend can be deployed independently
- Integration tests validate API contracts
- No business logic in frontend components

### Phase III — AI-Powered Todo Chatbot

**AI Stack**: OpenAI ChatKit, Agents SDK, Official MCP SDK

**Requirements**:
- AI acts as conversational interface over existing system
- All todo mutations via explicit tool/function calls
- No direct database access from AI layer
- Tool schemas strictly defined and validated
- Conversation memory scoped per user session
- AI responses logged for debugging and compliance

**Guardrails**:
- AI cannot fabricate todo items without user confirmation
- Tool execution requires schema validation
- Rate limiting on AI API calls
- Fallback to direct UI if AI unavailable
- User can always bypass AI and use traditional interface

**Acceptance Criteria**:
- AI can create, update, delete, query todos via natural language
- All AI actions map to existing API endpoints
- Conversation context managed and cleared appropriately
- AI errors gracefully handled with user-friendly messages
- Tool call logs include input/output and timestamp

### Phase IV — Local Kubernetes Deployment

**Containerization**: Docker
**Orchestration**: Minikube, Helm
**Tooling**: kubectl-ai, kagent

**Requirements**:
- Each service (frontend, backend, database, AI layer) in isolated container
- Declarative infrastructure definitions (Helm charts)
- Local-first reproducible deployment
- Health checks for all services
- Resource limits and requests defined
- Service discovery via Kubernetes DNS

**Acceptance Criteria**:
- Full stack deployable via `helm install`
- Services auto-restart on failure
- Logs accessible via `kubectl logs`
- Database persists data across pod restarts (PersistentVolumeClaim)
- Local development environment matches deployment

### Phase V — Advanced Cloud Deployment

**Cloud Platform**: DigitalOcean DOKS
**Messaging/Eventing**: Kafka
**Service Integration**: Dapr

**Requirements**:
- Horizontal scalability for backend and AI services
- Event-driven architecture for async operations
- Fault tolerance with circuit breakers and retries
- Environment-specific configuration management (dev/staging/prod)
- Secure secrets handling (DO secrets, HashiCorp Vault, or equivalent)
- Monitoring and alerting (Prometheus, Grafana)

**Non-Functional Requirements**:
- API latency p95 < 500ms
- Support 100+ concurrent users
- 99.5% uptime SLO
- Automated backups with point-in-time recovery
- Zero-downtime deployments

**Acceptance Criteria**:
- Auto-scaling policies configured and tested
- Disaster recovery runbook documented
- All secrets rotated and managed externally
- Load testing validates performance targets
- Incident response procedures defined

## Code Quality Standards

### Testing Requirements

**Unit Tests**:
- All business logic must have unit tests
- Minimum 80% code coverage (90% for critical paths)
- Tests must be deterministic and isolated
- No skipped or commented-out tests without justification

**Integration Tests**:
- API contracts validated via integration tests
- Database interactions tested with test database
- AI tool execution tested with mocked LLM responses
- External service calls mocked or tested against sandbox environments

**End-to-End Tests**:
- Critical user journeys validated
- Tests run in CI/CD pipeline
- Failures block deployments

### Code Style

**Python (Backend/CLI)**:
- PEP 8 compliant
- Type hints required (mypy strict mode in Phase II+)
- Docstrings for public functions/classes
- No commented-out code in commits

**TypeScript/JavaScript (Frontend)**:
- ESLint + Prettier enforced
- Strict TypeScript mode
- Functional components with hooks (React)
- Props typed with interfaces

**Infrastructure (Kubernetes/Helm)**:
- Declarative YAML only
- Comments explaining non-obvious configurations
- Values files for environment-specific settings

### Security Standards

**Phase I-II**:
- Input validation on all user inputs
- SQL injection prevention (parameterized queries)
- No secrets in code or version control

**Phase III+**:
- Authentication required for AI access
- AI prompt injection mitigations
- Rate limiting on all public endpoints
- HTTPS enforced in production
- Regular dependency vulnerability scans

**Phase V**:
- Network policies isolate services
- Secrets encrypted at rest and in transit
- Audit logs for all mutations
- RBAC configured for Kubernetes access

### Performance Standards

**Phase I**: Sub-second response for all operations
**Phase II**: API responses < 200ms for reads, < 500ms for writes (p95)
**Phase III**: AI responses < 5s for simple queries, < 15s for complex operations
**Phase IV-V**: Maintain Phase II standards under load (100 concurrent users)

## Architecture Principles

### Data Management

**Source of Truth**:
- Phase I: In-memory Python data structures
- Phase II+: PostgreSQL database
- AI layer never stores canonical state

**Schema Evolution**:
- Database migrations versioned and reversible
- API versioning strategy defined before Phase II
- Backward-compatible changes preferred
- Breaking changes require major version bump

**Data Retention**:
- User todos retained until explicitly deleted
- AI conversation logs retained for 30 days (configurable)
- System logs retained per compliance requirements

### API Contracts

**REST API Principles**:
- Resources identified by nouns (`/todos`, `/users`)
- HTTP verbs map to CRUD (GET, POST, PUT, DELETE)
- Idempotent operations where applicable
- Standard HTTP status codes
- Errors include machine-readable codes and human-readable messages

**Versioning**:
- URL-based versioning (`/api/v1/todos`)
- Version introduced in Phase II
- Deprecation policy: 6-month notice, supported for 12 months

### Error Handling

**Taxonomy**:
- Client errors (4xx): Invalid input, unauthorized, not found
- Server errors (5xx): Database failures, external service timeouts
- AI errors: Tool validation failures, LLM API errors, guardrail violations

**Response Format**:
```json
{
  "error": {
    "code": "INVALID_TODO_TITLE",
    "message": "Title must be between 1 and 200 characters",
    "details": { "field": "title", "provided_length": 250 }
  }
}
```

### AI Integration Principles

**Bounded Autonomy**:
- AI suggests actions, user confirms (in critical flows)
- AI executes low-risk actions autonomously (mark complete, list todos)
- High-risk actions (delete all, bulk updates) require confirmation

**Explainability**:
- AI tool calls logged with reasoning
- User can view "why AI did this" for any action
- Prompt engineering documented and versioned

**Fallback Behavior**:
- If AI unavailable, traditional UI remains functional
- Graceful degradation, no feature removal
- Clear messaging: "AI assistant unavailable, using standard interface"

## Development Workflow

### Spec-Driven Cycle

1. **Specify**: Write or update `specs/<feature>/spec.md`
2. **Plan**: Create `specs/<feature>/plan.md` (architecture, decisions, ADRs)
3. **Task**: Generate `specs/<feature>/tasks.md` (testable units)
4. **Implement**: Write code, tests, docs
5. **Validate**: Run tests, review against spec
6. **Document**: Create PHR and ADRs as needed

### Branching Strategy

**Phase I-III**: Feature branches off `main`, PR reviews required
**Phase IV-V**: Gitflow (develop, release, main branches)

### Code Review Requirements

- All code must be reviewed before merge
- Reviews verify spec compliance
- No approval without passing tests
- ADRs referenced for significant decisions

### Quality Gates

**Pre-Commit**:
- Linters pass (Python: ruff, JS: ESLint)
- Type checking passes (mypy, tsc)
- Unit tests pass locally

**Pre-Merge (CI)**:
- All tests pass (unit, integration)
- Code coverage thresholds met
- Security scans clean (Dependabot, Snyk)

**Pre-Deploy**:
- E2E tests pass
- Performance benchmarks within limits
- Deployment plan reviewed and approved

## Documentation Standards

### Required Documentation per Phase

**Each Phase Must Include**:
- Architecture diagram (Mermaid or visual)
- Data flow description (how data moves through system)
- Explicit assumptions (what we're taking for granted)
- Trade-offs and limitations (what we're NOT doing and why)

**Specs** (`specs/<feature>/spec.md`):
- Must exist before implementation begins
- User-facing behavior described
- Acceptance criteria explicit
- Error cases enumerated

**Plans** (`specs/<feature>/plan.md`):
- Architecture decisions documented
- Technology choices justified
- Data models defined
- API contracts specified
- Migration strategy (if changing existing behavior)

**Tasks** (`specs/<feature>/tasks.md`):
- Testable units of work
- Dependencies between tasks explicit
- Acceptance criteria per task

**Prompt History Records** (`history/prompts/`):
- Every user prompt recorded
- Organized by stage and feature
- Full verbatim input preserved

**Architecture Decision Records** (`history/adr/`):
- Significant decisions documented
- Context, options, trade-offs, rationale
- Grouped when appropriate (e.g., "Phase II Tech Stack")

### Inline Documentation

**Python**:
- Module docstrings explaining purpose
- Class docstrings with attributes described
- Function docstrings (Google style: Args, Returns, Raises)

**TypeScript**:
- JSDoc for complex functions
- Interface documentation for public APIs

**Configuration**:
- Comments in Dockerfiles, Helm charts explaining non-obvious choices

## Governance

### Constitution Authority

- This constitution supersedes all other development practices
- Deviations require explicit documentation and rationale
- Amendments require stakeholder approval and migration plan

### Compliance Verification

- All PRs reviewed for constitutional compliance
- Complexity must be justified against "smallest viable change" principle
- Violations trigger discussion, not automatic rejection (learn and adapt)

### Amendment Process

1. Propose amendment via GitHub issue or discussion
2. Document rationale and impact
3. Obtain consensus (project owner + core contributors)
4. Update constitution version
5. Communicate changes to all contributors
6. Update dependent templates and documentation

### Non-Negotiable Principles

The following CANNOT be waived without full project reset:
- **Spec-Driven Development**: No implementation before spec approval
- **Test Coverage**: No untested code in critical paths
- **Observability**: All actions must be loggable and traceable
- **No Breaking Changes**: Without versioning and migration path

---

**Version**: 1.0.0
**Ratified**: 2026-01-02
**Last Amended**: 2026-01-02
**Next Review**: 2026-04-02 (quarterly)
