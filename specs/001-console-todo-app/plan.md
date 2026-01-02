# Implementation Plan: In-Memory Python Console Todo App

**Branch**: `001-console-todo-app` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-console-todo-app/spec.md`

## Summary

This plan defines the architecture for Phase I of the AI-Native Todo Application: a console-based Python todo manager with in-memory storage. The system will implement full CRUD operations (Create, Read, Update, Delete, Mark Complete) via a command-line interface with no external dependencies beyond Python stdlib and testing tools.

**Core Capabilities**:
- Add, list, update, delete, and mark todos as complete
- In-memory storage with auto-generated integer IDs
- Interactive CLI with menu and help system
- Deterministic, testable business logic
- Sub-second response times for all operations

**Technical Approach** (from user input):
1. Define core Todo domain model and in-memory storage structure
2. Design CRUD operations as pure, testable business logic
3. Create CLI interaction layer (menu, input, output handling)
4. Wire CLI layer to domain logic with clear control flow
5. Add basic validation and error handling
6. Define entry point and finalize project structure

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (for core app)
**Storage**: In-memory Python data structures (list + dict for ID lookup)
**Testing**: pytest with pytest-cov for coverage reporting
**Target Platform**: Cross-platform (Windows, macOS, Linux) - console application
**Project Type**: Single project (CLI application)
**Performance Goals**: Sub-second response for all operations; support 100+ todos without degradation
**Constraints**:
- < 100ms response time for operations (per constitution Phase I performance standard)
- No external dependencies beyond stdlib for core functionality
- No file I/O, networking, or database access
- Title length capped at 500 characters (per spec assumption A-007)

**Scale/Scope**: Single-user, single-session application; 100+ todos target capacity

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase I Requirements (from Constitution)

✅ **Language**: Python - **COMPLIANT** (Python 3.13+ specified)
✅ **Architecture**: Single-process, in-memory state - **COMPLIANT** (no external storage)
✅ **Console-based interaction**: stdin/stdout only - **COMPLIANT** (no GUI/web interface)
✅ **Deterministic CRUD operations**: All operations testable - **COMPLIANT** (pure functions planned)
✅ **Full unit test coverage**: >90% target - **COMPLIANT** (pytest + coverage tooling)
✅ **Simple data structures**: Lists, dicts - **COMPLIANT** (no complex ORM/db)
✅ **Clear validation and error messages**: - **COMPLIANT** (dedicated validation layer planned)

### Core Principles Compliance

✅ **I. Spec-Driven Development**: Plan follows approved spec.md - **COMPLIANT**
✅ **III. Deterministic Core**: No AI, all logic deterministic - **COMPLIANT**
✅ **IV. Separation of Concerns**: CLI ↔ Business Logic ↔ Data - **COMPLIANT** (3-layer architecture)
✅ **V. Observability**: Console output shows all operations - **COMPLIANT** (all mutations visible)
✅ **VII. Explicit Over Implicit**: Data model, validation rules documented - **COMPLIANT** (see data-model.md)

### Code Quality Standards

✅ **Testing**: Minimum 80% coverage (90% for critical paths) - **TARGET SET** (90% per Phase I)
✅ **Code Style**: PEP 8 compliant - **PLANNED** (ruff linter configured)
✅ **Type Hints**: Required for Phase II+, optional Phase I - **PLANNED** (will use for better testability)
✅ **Docstrings**: Public functions/classes - **PLANNED** (Google style)
✅ **Security**: Input validation, no code injection - **PLANNED** (validation module)

### Performance Standards

✅ **Phase I Performance**: Sub-second response for all operations - **TARGET SET** (< 100ms goal)

**GATE STATUS**: ✅ **PASSED** - No constitutional violations. Proceeding to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file (implementation plan)
├── research.md          # Phase 0 output (technology decisions)
├── data-model.md        # Phase 1 output (domain model)
├── quickstart.md        # Phase 1 output (developer setup guide)
├── contracts/           # Phase 1 output (internal API contracts)
│   └── todo_service.md  # TodoService interface contract
├── checklists/          # Quality validation checklists
│   └── requirements.md  # Spec quality checklist (completed)
└── tasks.md             # Phase 2 output (NOT created by /sp.plan)
```

### Source Code (repository root)

```text
todo_app/                    # Main application package
├── __init__.py             # Package marker
├── __main__.py             # Entry point for `python -m todo_app`
├── models/                 # Domain models
│   ├── __init__.py
│   └── todo.py             # Todo dataclass with validation
├── services/               # Business logic layer
│   ├── __init__.py
│   └── todo_service.py     # CRUD operations, ID management
├── storage/                # Data access layer
│   ├── __init__.py
│   └── in_memory_store.py  # In-memory list + dict storage
├── cli/                    # User interface layer
│   ├── __init__.py
│   ├── commands.py         # Command handlers (add, list, update, etc.)
│   ├── menu.py             # Interactive menu and input handling
│   └── display.py          # Output formatting and display logic
└── validators/             # Input validation
    ├── __init__.py
    └── todo_validator.py   # Title validation, ID validation

tests/                       # Test suite
├── __init__.py
├── unit/                   # Unit tests (isolated)
│   ├── __init__.py
│   ├── test_todo_model.py
│   ├── test_todo_service.py
│   ├── test_validators.py
│   └── test_storage.py
├── integration/            # Integration tests (multiple components)
│   ├── __init__.py
│   └── test_cli_integration.py
└── fixtures/               # Test data and mocks
    ├── __init__.py
    └── sample_todos.py

pyproject.toml              # Project metadata and dependencies
pytest.ini                  # Pytest configuration
.python-version             # Python version specification (3.13)
README.md                   # Project README with usage instructions
```

**Structure Decision**: Single project structure selected because this is a standalone CLI application with no frontend/backend split. The three-layer architecture (CLI → Services → Storage) ensures separation of concerns while keeping the codebase simple and navigable. Tests mirror the source structure for easy discoverability.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations detected. All architecture decisions align with constitutional requirements for Phase I.

---

## Phase 0: Research & Technology Decisions

### Research Tasks

Since all technical context is well-defined and no "NEEDS CLARIFICATION" markers exist, Phase 0 focuses on validating technology choices and establishing best practices for the specified stack.

**Research Topics**:
1. Python 3.13+ dataclasses vs attrs vs pydantic for domain models
2. In-memory storage patterns (list vs dict vs both) for optimal lookup performance
3. CLI design patterns: REPL loop vs single-command execution
4. Input validation best practices in Python (exceptions vs result types)
5. Pytest fixtures and parametrization for comprehensive test coverage
6. Console output formatting: plain text vs rich library vs tabulate

**Decision Drivers**:
- Minimize external dependencies (constitution requirement)
- Maximize testability (90% coverage target)
- Optimize for developer experience (clear, maintainable code)
- Meet performance goals (sub-second operations)

### Technology Decisions (to be captured in research.md)

The following decisions will be researched and documented:

1. **Domain Model Implementation**: dataclasses (stdlib) vs attrs vs pydantic
   - **Lean toward**: dataclasses (stdlib, zero dependencies)
   - **Research**: Validation capabilities, immutability options

2. **Storage Strategy**: List-only vs Dict-only vs Hybrid (list + dict)
   - **Lean toward**: Hybrid (list for ordering, dict for O(1) ID lookup)
   - **Research**: Memory overhead, performance at 100+ todos

3. **CLI Interaction Model**: REPL loop vs argparse-style single commands
   - **Lean toward**: REPL loop with menu (better UX per spec)
   - **Research**: Input handling, error recovery, exit handling

4. **Validation Approach**: Exceptions vs result types vs inline checks
   - **Lean toward**: Exceptions for validation errors (Pythonic)
   - **Research**: Error message propagation to CLI layer

5. **Testing Strategy**: Fixture-based vs parametrized vs both
   - **Lean toward**: Both (fixtures for setup, parametrize for edge cases)
   - **Research**: Coverage measurement, mocking strategies

6. **Output Formatting**: Plain string formatting vs external library
   - **Lean toward**: Plain f-strings and manual formatting (no dependencies)
   - **Research**: Readability vs dependency trade-off

**Output**: `specs/001-console-todo-app/research.md` documenting final decisions with rationale

---

## Phase 1: Design & Contracts

### Data Model

**Primary Entity**: Todo

**Attributes**:
- `id: int` - Unique identifier (auto-generated, immutable)
- `title: str` - Task description (1-500 chars, non-empty)
- `completed: bool` - Completion status (default: False)
- `created_at: datetime` - Creation timestamp (auto-generated, immutable)

**Validation Rules**:
- Title: 1 ≤ len(title) ≤ 500, non-whitespace-only
- ID: Positive integer, unique across all todos
- completed: Boolean only (no None/null)
- created_at: UTC timezone, ISO 8601 format

**Invariants**:
- IDs never reused (monotonically increasing counter)
- Todos ordered chronologically by created_at
- Once created, id and created_at cannot be modified

**State Transitions**:
```
[New] --add()--> [Incomplete] --complete()--> [Complete]
                      |                            |
                      +----update_title()----------+
                      |                            |
                      +--------delete()------------+
```

**Output**: `specs/001-console-todo-app/data-model.md` with full entity definition

### API Contracts (Internal)

Since this is a single-process application, "API contracts" define the interface between layers (CLI ↔ Service ↔ Storage) rather than HTTP endpoints.

**TodoService Interface** (`contracts/todo_service.md`):

```python
class TodoService:
    """Business logic for todo CRUD operations."""

    def add_todo(title: str) -> Todo:
        """
        Creates a new todo with the given title.

        Args:
            title: Non-empty string (1-500 chars)

        Returns:
            Todo: Created todo with auto-generated ID

        Raises:
            ValidationError: If title is empty or exceeds 500 chars
        """

    def list_todos() -> List[Todo]:
        """
        Retrieves all todos ordered by creation time.

        Returns:
            List of todos (may be empty)
        """

    def get_todo(todo_id: int) -> Todo:
        """
        Retrieves a single todo by ID.

        Args:
            todo_id: Todo identifier

        Returns:
            Todo matching the ID

        Raises:
            TodoNotFoundError: If todo with given ID doesn't exist
        """

    def update_todo_title(todo_id: int, new_title: str) -> Todo:
        """
        Updates the title of an existing todo.

        Args:
            todo_id: Todo identifier
            new_title: New title (1-500 chars)

        Returns:
            Updated todo

        Raises:
            TodoNotFoundError: If todo doesn't exist
            ValidationError: If new_title is invalid
        """

    def mark_complete(todo_id: int) -> Todo:
        """
        Marks a todo as complete (idempotent).

        Args:
            todo_id: Todo identifier

        Returns:
            Updated todo with completed=True

        Raises:
            TodoNotFoundError: If todo doesn't exist
        """

    def delete_todo(todo_id: int) -> None:
        """
        Removes a todo from the system.

        Args:
            todo_id: Todo identifier

        Raises:
            TodoNotFoundError: If todo doesn't exist
        """
```

**InMemoryStore Interface** (`contracts/in_memory_store.md`):

```python
class InMemoryStore:
    """Low-level storage operations for todos."""

    def save(todo: Todo) -> None:
        """Stores a todo (insert or update)."""

    def find_by_id(todo_id: int) -> Optional[Todo]:
        """Retrieves todo by ID, returns None if not found."""

    def find_all() -> List[Todo]:
        """Returns all todos ordered by creation time."""

    def delete(todo_id: int) -> bool:
        """Removes todo, returns True if existed, False otherwise."""

    def get_next_id() -> int:
        """Returns next available ID (auto-increment)."""
```

**CLI Commands Interface** (`contracts/cli_commands.md`):

Each CLI command handler will follow this signature pattern:

```python
def handle_add(service: TodoService, args: List[str]) -> str:
    """
    Handles 'add' command.

    Args:
        service: TodoService instance
        args: Command arguments (e.g., ["Buy", "groceries"])

    Returns:
        Success message or error message (formatted for console)
    """
```

**Error Taxonomy**:
- `ValidationError`: Invalid input (empty title, too long, etc.)
- `TodoNotFoundError`: Todo ID doesn't exist
- `CommandError`: Invalid command syntax or unexpected arguments

**Output**: Contract files in `specs/001-console-todo-app/contracts/`

### Developer Setup (Quickstart)

**Prerequisites**:
- Python 3.13 or higher
- pip package manager

**Setup Steps**:
1. Clone repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `source venv/bin/activate` (Unix) or `venv\Scripts\activate` (Windows)
4. Install dev dependencies: `pip install -e ".[dev]"`
5. Run tests: `pytest`
6. Run app: `python -m todo_app`

**Development Workflow**:
- Run tests with coverage: `pytest --cov=todo_app --cov-report=term-missing`
- Run linter: `ruff check todo_app/`
- Format code: `ruff format todo_app/`
- Type checking (optional Phase I): `mypy todo_app/`

**Output**: `specs/001-console-todo-app/quickstart.md`

---

## Architecture Decisions

### 1. Three-Layer Architecture

**Decision**: Separate CLI, Service, and Storage layers

**Rationale**:
- **Testability**: Each layer can be tested in isolation
- **Constitution Compliance**: Separation of Concerns (Principle IV)
- **Future-Proofing**: Service layer can be reused in Phase II (web API)
- **Clarity**: Clear boundaries make code easier to understand and maintain

**Alternatives Considered**:
- **Single module**: Simpler but violates separation of concerns, harder to test
- **Two layers (UI + Logic)**: Insufficient separation for future phases

**Trade-offs**:
- More files and packages (but still simple with ~10 Python files total)
- Slightly more boilerplate (but gains in testability and maintainability)

### 2. Hybrid Storage (List + Dict)

**Decision**: Store todos in both a list (for ordering) and a dict (for lookup)

**Rationale**:
- **Performance**: O(1) lookup by ID via dict, O(n) iteration via list
- **Ordering**: List maintains creation order naturally
- **Simplicity**: Both are stdlib, no external dependencies
- **Memory**: Negligible overhead for 100+ todos (pointers only)

**Alternatives Considered**:
- **List only**: O(n) lookup by ID (acceptable but suboptimal)
- **Dict only**: Requires sorting for display (added complexity)
- **SortedDict (external lib)**: Violates zero-dependency requirement

**Trade-offs**:
- Must keep list and dict in sync (encapsulated in InMemoryStore)
- Slightly more memory (but trivial for target scale)

### 3. REPL-Style Interactive Menu

**Decision**: Continuous loop with menu, not single-command execution

**Rationale**:
- **UX**: Better matches spec requirements (FR-010, FR-011, User Story 5)
- **Discoverability**: Users see available commands without external docs
- **Session**: Aligns with in-memory model (data lives during session)
- **Error Recovery**: Invalid commands don't terminate app

**Alternatives Considered**:
- **argparse-style CLI**: Each command is separate invocation (less user-friendly for session-based app)
- **Hybrid**: REPL + command-line args (adds complexity without clear benefit for Phase I)

**Trade-offs**:
- More complex input parsing (but manageable with simple state machine)
- Testing requires simulating input sequences (fixtures handle this)

### 4. Exception-Based Error Handling

**Decision**: Use custom exceptions for validation and not-found errors

**Rationale**:
- **Pythonic**: Exceptions are idiomatic for error conditions in Python
- **Clean Flow**: Happy path code isn't cluttered with error checks
- **Centralized Handling**: CLI layer catches and formats all exceptions
- **Explicit**: Custom exceptions make error cases clear in type signatures

**Alternatives Considered**:
- **Result types** (e.g., `Result[Todo, Error]`): Not idiomatic Python, requires external lib or boilerplate
- **None returns**: Ambiguous (did operation fail or is None valid?)
- **Status codes**: Adds complexity without clear benefit

**Trade-offs**:
- Exceptions are slower than checks (but negligible for < 100ms target)
- Must document exceptions in docstrings (but improves API clarity)

### 5. Dataclasses for Domain Model

**Decision**: Use stdlib dataclasses for Todo model

**Rationale**:
- **Zero Dependencies**: Part of Python 3.7+ stdlib
- **Immutability**: `frozen=True` for id and created_at
- **Validation**: Can add `__post_init__` for validation
- **Simplicity**: Less boilerplate than manual classes
- **Type Hints**: Integrates well with mypy

**Alternatives Considered**:
- **attrs**: More features but external dependency (violates constitution)
- **pydantic**: Powerful validation but heavy dependency (overkill for Phase I)
- **Plain classes**: More boilerplate, no built-in immutability

**Trade-offs**:
- Limited validation compared to pydantic (but sufficient for simple rules)
- No runtime type checking (but Phase I doesn't require it)

### 6. No External Dependencies (Core App)

**Decision**: Use only Python stdlib for application code

**Rationale**:
- **Constitution Requirement**: D-002 specifies stdlib only
- **Simplicity**: No dependency management issues
- **Portability**: Runs anywhere Python 3.13+ is installed
- **Phase I Focus**: Complex libraries not needed for console CRUD app

**Exceptions** (dev dependencies only):
- pytest: Testing framework (industry standard)
- pytest-cov: Coverage reporting (required for 90% target)
- ruff: Linting and formatting (fast, modern Python tooling)

**Trade-offs**:
- More manual work (e.g., formatting output without rich/tabulate)
- Less fancy UX (but meets spec requirements)

---

## Implementation Notes

### Critical Path

1. **Todo Model** (`models/todo.py`): Foundation for all other components
2. **InMemoryStore** (`storage/in_memory_store.py`): Required for service layer
3. **TodoService** (`services/todo_service.py`): Business logic before UI
4. **CLI Commands** (`cli/commands.py`): User-facing functionality
5. **Menu Loop** (`cli/menu.py`): Ties everything together

### Testing Strategy

**Unit Tests** (isolated, fast):
- `test_todo_model.py`: Validation, immutability, state
- `test_validators.py`: Title length, non-empty checks
- `test_storage.py`: CRUD operations, ID generation
- `test_todo_service.py`: Business logic with mocked storage

**Integration Tests** (multiple components):
- `test_cli_integration.py`: End-to-end command execution
- Simulate user input sequences
- Verify output format matches spec

**Coverage Targets**:
- Overall: 90% (Phase I constitution requirement)
- Critical paths (add, list, complete): 100%
- Edge cases: Parametrized tests for long titles, invalid IDs, etc.

### Edge Case Handling

From spec edge cases section:

1. **Long titles (10,000 chars)**: Validation error at 500 char limit
2. **Special characters**: Support unicode (emoji, quotes) with proper escaping
3. **Invalid IDs** (negative, non-numeric): Validation error, clear message
4. **Empty list**: Display "No todos found" message, not error
5. **Extra arguments**: Ignore or warning (to be decided in research)
6. **Ctrl+C**: Graceful exit with cleanup (if any)
7. **Idempotent complete**: Mark as complete even if already complete (no error)
8. **ID management**: Never reuse IDs (monotonic counter persists in storage)

### Performance Considerations

**Target**: < 100ms for all operations

**Optimization**:
- Dict lookup: O(1) for get/update/delete/complete by ID
- List append: O(1) for add
- List iteration: O(n) for list all (acceptable for 100 todos)
- No sorting needed (list maintains insertion order)

**Profiling** (if needed):
- Use `timeit` for microbenchmarks
- Test with 1000 todos to verify no degradation

---

## Next Steps

After this planning phase (`/sp.plan`), the workflow continues with:

1. **Phase 0 Execution**: Create `research.md` documenting technology decisions
2. **Phase 1 Execution**: Create `data-model.md`, `contracts/`, and `quickstart.md`
3. **Agent Context Update**: Run update script to add Python 3.13, pytest, dataclasses to agent context
4. **Task Generation** (`/sp.tasks`): Break down implementation into testable tasks
5. **Implementation** (`/sp.implement`): Execute tasks with TDD cycle

**Current Status**: Plan complete, ready for Phase 0 research.

**Branch**: `001-console-todo-app`
**Next Command**: Continue with Phase 0 and Phase 1 artifacts in this same `/sp.plan` execution.
