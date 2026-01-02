# Research & Technology Decisions: Phase I Console Todo App

**Feature**: In-Memory Python Console Todo App
**Date**: 2026-01-02
**Status**: Final Decisions Documented

## Overview

This document captures technology decisions for Phase I implementation. Since the constitution explicitly requires Python 3.13+ with stdlib-only dependencies, research focuses on selecting optimal patterns within those constraints.

---

## Decision 1: Domain Model Implementation

### Context

Need to represent Todo entities with:
- Immutable fields (id, created_at)
- Mutable field (title, completed)
- Validation on creation and update
- Type safety for better testing

### Options Evaluated

| Option | Pros | Cons |
|--------|------|------|
| **Stdlib dataclasses** | Zero dependencies; built-in; `frozen=True` for immutability; integrates with type hints | Limited validation; requires manual `__post_init__` |
| **attrs library** | Rich features; mature; better validation | External dependency (violates constitution D-002) |
| **pydantic** | Powerful validation; runtime type checking | Heavy dependency; overkill for simple model |
| **Plain classes** | Full control | Verbose boilerplate; no built-in immutability |

### Decision: **Stdlib Dataclasses**

**Rationale**:
- **Constitution Compliance**: No external dependencies for core app (D-002)
- **Sufficient Features**: `frozen=True` handles immutability; `__post_init__` handles validation
- **Type Safety**: Works with mypy for static checking (optional Phase I, required Phase II)
- **Simplicity**: Minimal boilerplate for 4-field entity

**Implementation Pattern**:
```python
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Todo:
    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    def __post_init__(self):
        # Validation logic here (delegated to validator module)
        pass
```

**Validation**: Separate `validators/todo_validator.py` module handles rules, keeping model clean.

---

## Decision 2: Storage Strategy

### Context

Need to support:
- O(1) or near-O(1) lookup by ID (for get/update/delete/complete)
- Chronological ordering for list operation
- 100+ todos without performance degradation
- In-memory only (no persistence)

### Options Evaluated

| Option | Lookup | Ordering | Memory | Complexity |
|--------|--------|----------|--------|------------|
| **List only** | O(n) | Native (insertion order) | 1x | Simple |
| **Dict only** | O(1) | Requires sorting O(n log n) | 1x | Moderate |
| **Hybrid (list + dict)** | O(1) | Native (list order) | ~2x (pointers only) | Moderate |
| **OrderedDict** | O(1) | Native | 1.5x | Simple |

### Decision: **Hybrid (List + Dict)**

**Rationale**:
- **Performance**: O(1) lookup via dict; O(1) append for add; O(n) iteration for list (optimal)
- **Ordering**: List maintains insertion order naturally (Python 3.7+ guarantees this)
- **Memory**: Negligible overhead - dict stores references to same Todo objects in list
- **Encapsulation**: Complexity hidden in InMemoryStore; clean interface for service layer

**Implementation Pattern**:
```python
class InMemoryStore:
    def __init__(self):
        self._todos: List[Todo] = []  # Maintains order
        self._todos_by_id: Dict[int, Todo] = {}  # Fast lookup
        self._next_id: int = 1
```

**Trade-off Accepted**: Must keep list and dict synchronized. This is encapsulated in store methods - callers don't see the complexity.

**Alternative Rejected**: OrderedDict alone would work but doesn't provide clear separation between "storage for lookup" and "storage for ordering" semantics.

---

## Decision 3: CLI Interaction Model

### Context

Spec requirements:
- FR-010: User-friendly command interface
- FR-011: Help information listing commands
- User Story 5: Clear menu, in-app help, no external docs needed
- In-memory model suggests session-based interaction

### Options Evaluated

| Option | UX | Error Recovery | Complexity | Spec Alignment |
|--------|-----|----------------|------------|----------------|
| **REPL loop (interactive menu)** | Excellent (menu always visible) | Graceful (continue on error) | Moderate | Strong |
| **argparse (single command)** | Good (familiar to CLI users) | Exit on error (must re-run) | Simple | Weak |
| **Hybrid (both modes)** | Best | Graceful | High | Overkill |

### Decision: **REPL Loop with Interactive Menu**

**Rationale**:
- **Spec Alignment**: FR-010 "user-friendly", FR-011 "help listing commands", User Story 5 "menu of commands"
- **Session Model**: In-memory storage persists during session - REPL makes this obvious
- **Discoverability**: Menu shown after each operation - zero learning curve
- **Error Recovery**: Invalid command doesn't exit app - user can retry immediately

**Implementation Pattern**:
```python
def main():
    print_welcome()
    service = TodoService(InMemoryStore())

    while True:
        print_menu()
        command = input("Enter command: ").strip().lower()

        if command == "quit":
            break
        elif command == "add":
            handle_add(service)
        elif command == "list":
            handle_list(service)
        # ... other commands
        else:
            print("Invalid command. Type 'help' for options.")
```

**Trade-off Accepted**: Slightly more complex than single-command parser, but much better UX for the intended use case.

**Alternative Rejected**: argparse-style CLI would be simpler but violates spec's emphasis on user-friendliness and menu-driven interaction.

---

## Decision 4: Validation Approach

### Context

Need to validate:
- Title: non-empty, 1-500 chars, not just whitespace
- ID: positive integer, exists in storage
- Input: handle non-numeric IDs gracefully

### Options Evaluated

| Option | Pythonic | Error Propagation | Clarity | Testability |
|--------|----------|-------------------|---------|-------------|
| **Exceptions** | ✅ Yes | Easy (try/except) | Explicit | Easy (assertRaises) |
| **Result types** | ❌ No (not stdlib) | Manual unwrap | Explicit | Moderate |
| **None returns** | ✅ Yes | Ambiguous | Implicit | Moderate |
| **Status codes** | ❌ Not Pythonic | Manual checks | Implicit | Moderate |

### Decision: **Exception-Based Validation**

**Rationale**:
- **Pythonic**: "Easier to ask forgiveness than permission" (EAFP) is Python idiom
- **Clean Code**: Happy path not cluttered with error checks
- **Centralized Handling**: CLI layer catches all exceptions, formats user-friendly messages
- **Type Safety**: Custom exceptions make error cases explicit in function signatures

**Custom Exceptions**:
```python
class ValidationError(Exception):
    """Raised when input fails validation rules."""
    pass

class TodoNotFoundError(Exception):
    """Raised when todo ID doesn't exist."""
    pass

class CommandError(Exception):
    """Raised for invalid command syntax."""
    pass
```

**Usage Pattern**:
```python
# Service layer raises
def add_todo(title: str) -> Todo:
    if not validate_title(title):
        raise ValidationError(f"Title must be 1-500 chars: got {len(title)}")
    # ...

# CLI layer catches and formats
try:
    todo = service.add_todo(title)
    print(f"✓ Added: {todo.title}")
except ValidationError as e:
    print(f"✗ Error: {e}")
```

**Trade-off Accepted**: Exceptions are slower than boolean checks (~1000x), but negligible for our < 100ms target.

**Alternative Rejected**: Result types would be more explicit but require external library (returns, result) or significant boilerplate to implement.

---

## Decision 5: Testing Strategy

### Context

Constitution requirements:
- >90% code coverage for Phase I critical paths
- Tests must be deterministic and isolated
- Spec has 20+ acceptance scenarios across 5 user stories
- 8 edge cases explicitly identified

### Options Evaluated

| Option | Coverage | Maintainability | Edge Cases | Clarity |
|--------|----------|-----------------|------------|---------|
| **Fixture-based only** | Good | Good | Manual per test | Clear |
| **Parametrized only** | Excellent | Moderate (table-driven) | Excellent | Dense |
| **Hybrid (both)** | Excellent | Excellent | Excellent | Clear |

### Decision: **Hybrid (Fixtures + Parametrization)**

**Rationale**:
- **Fixtures**: Set up common test data (sample todos, fresh service)
- **Parametrize**: Test edge cases efficiently (long titles, invalid IDs, special chars)
- **Coverage**: Combine for 90%+ coverage without test duplication
- **Clarity**: Each test strategy used where it shines

**Implementation Pattern**:
```python
# Fixtures for setup
@pytest.fixture
def todo_service():
    return TodoService(InMemoryStore())

@pytest.fixture
def sample_todos():
    return [
        ("Buy groceries", False),
        ("Write tests", True),
        ("Deploy app", False),
    ]

# Parametrize for edge cases
@pytest.mark.parametrize("title,expected_error", [
    ("", "Title cannot be empty"),
    ("a" * 501, "Title too long"),
    ("   ", "Title cannot be whitespace"),
])
def test_add_todo_validation(todo_service, title, expected_error):
    with pytest.raises(ValidationError, match=expected_error):
        todo_service.add_todo(title)
```

**Coverage Strategy**:
- Unit tests: Models, validators, storage, service (90%+ target)
- Integration tests: CLI commands end-to-end (80%+ target)
- Overall: >90% combined

**Trade-off Accepted**: More test code upfront, but comprehensive coverage from day one.

---

## Decision 6: Output Formatting

### Context

Requirements:
- FR-015: Display todos in clear, readable format (not raw data)
- FR-016: Distinguish complete vs incomplete visually
- Spec assumption: Basic familiarity with CLI (no need for fancy TUI)
- Constitution: No external dependencies for core app

### Options Evaluated

| Option | Dependencies | Readability | Complexity |
|--------|--------------|-------------|------------|
| **Plain f-strings** | None (stdlib) | Good | Low |
| **rich library** | External | Excellent (colors, tables) | Low (library handles it) |
| **tabulate library** | External | Excellent (ASCII tables) | Low (library handles it) |
| **Manual ASCII art** | None | Good | Moderate |

### Decision: **Plain F-Strings with Manual Formatting**

**Rationale**:
- **Constitution Compliance**: No dependencies (D-002)
- **Sufficient UX**: Spec doesn't require fancy formatting, just "clear and readable"
- **Simplicity**: Direct control over output format
- **Portability**: Works on any terminal without color/unicode issues

**Implementation Pattern**:
```python
def display_todo_list(todos: List[Todo]) -> None:
    if not todos:
        print("\nNo todos found.")
        return

    print("\n" + "=" * 60)
    print(f"{'ID':<5} {'Status':<10} {'Title'}")
    print("=" * 60)

    for todo in todos:
        status = "[✓] Done" if todo.completed else "[ ] Pending"
        print(f"{todo.id:<5} {status:<10} {todo.title}")

    print("=" * 60)
    print(f"\nTotal: {len(todos)} todos\n")
```

**Output Example**:
```
============================================================
ID    Status     Title
============================================================
1     [ ] Pending  Buy groceries
2     [✓] Done     Write tests
3     [ ] Pending  Deploy app
============================================================

Total: 3 todos
```

**Trade-off Accepted**: Less visually impressive than rich/tabulate, but meets spec requirements and avoids dependency.

**Future Consideration**: Phase II could introduce rich formatting as optional dependency for enhanced UX.

---

## Decision 7: ID Management Strategy

### Context

Spec edge case: "How are todo IDs assigned and managed when todos are deleted?"
Spec assumption A-004: "Todo IDs are auto-generated integers starting from 1"

### Options Evaluated

| Option | Simplicity | ID Reuse | Predictability |
|--------|------------|----------|----------------|
| **Monotonic counter (never reuse)** | High | No | High |
| **Fill gaps (reuse deleted IDs)** | Moderate | Yes | Moderate |
| **UUID** | Low | N/A (unique) | Low (non-sequential) |

### Decision: **Monotonic Counter (Never Reuse IDs)**

**Rationale**:
- **Simplicity**: Just increment counter on each add
- **Predictability**: IDs always increase, easy to reason about
- **Safety**: No risk of confusing old/new todos with same ID
- **Spec Alignment**: A-004 implies simple incrementing integers

**Implementation**:
```python
class InMemoryStore:
    def __init__(self):
        self._next_id: int = 1

    def get_next_id(self) -> int:
        current_id = self._next_id
        self._next_id += 1
        return current_id
```

**Trade-off Accepted**: IDs may become large if many todos created/deleted. Acceptable for in-memory Phase I (resets on app restart).

**Alternative Rejected**: Gap-filling would require tracking deleted IDs and finding smallest available - added complexity without clear benefit.

---

## Decision 8: Error Message Format

### Context

Requirements:
- FR-008: Clear error messages for invalid operations
- SC-004: 100% of invalid operations provide actionable error messages
- User Story 5: Helpful messages suggesting valid commands

### Decision: **Structured Error Messages with Context**

**Format**:
```
✗ Error: [What went wrong]
  Reason: [Why it happened]
  Suggestion: [What to do instead]
```

**Examples**:
```python
# Todo not found
✗ Error: Todo #5 not found
  Reason: No todo exists with ID 5
  Suggestion: Use 'list' to see available todos

# Invalid title
✗ Error: Title cannot be empty
  Reason: Todos must have a description
  Suggestion: Provide a title, e.g., 'add Buy groceries'

# Invalid command
✗ Error: Unknown command 'delet'
  Reason: Command not recognized
  Suggestion: Type 'help' to see available commands
  Did you mean: 'delete'?
```

**Rationale**:
- **Actionable**: Every error explains what to do next
- **Educational**: Users learn correct usage from error messages
- **Friendly**: Positive tone, offer help rather than just rejection

---

## Summary of Decisions

| Area | Decision | Key Reason |
|------|----------|------------|
| **Domain Model** | Stdlib dataclasses | Zero dependencies, sufficient features |
| **Storage** | Hybrid list + dict | O(1) lookup + natural ordering |
| **CLI Model** | REPL loop with menu | Spec requirements, better UX |
| **Validation** | Custom exceptions | Pythonic, clean error propagation |
| **Testing** | Fixtures + parametrize | Comprehensive coverage, clear tests |
| **Output** | Plain f-strings | No dependencies, meets spec |
| **ID Management** | Monotonic counter | Simple, predictable, never reuse |
| **Error Messages** | Structured with suggestions | Actionable, educational, friendly |

---

## Risks & Mitigations

### Risk 1: Manual Formatting Readability

**Risk**: Plain text output may be harder to read than library-formatted tables

**Mitigation**:
- Use consistent spacing and separators
- Test output with sample data during implementation
- User testing with spec acceptance scenarios

**Likelihood**: Low (spec acceptance criteria don't require fancy formatting)

### Risk 2: REPL Complexity

**Risk**: Input parsing in REPL loop more complex than argparse

**Mitigation**:
- Keep command handlers simple (one responsibility each)
- Comprehensive integration tests for command sequences
- Clear state machine for input handling

**Likelihood**: Low (REPL pattern well-established in Python)

### Risk 3: Test Coverage Target

**Risk**: 90% coverage may be challenging with manual testing

**Mitigation**:
- Use pytest-cov to track coverage continuously
- Parametrize edge cases to cover many paths with few tests
- Focus on critical paths first (add, list, complete)

**Likelihood**: Low (architecture designed for testability)

---

## Technology Stack Summary

**Runtime**:
- Python 3.13+
- stdlib only (dataclasses, datetime, typing, etc.)

**Development**:
- pytest (testing framework)
- pytest-cov (coverage reporting)
- ruff (linting and formatting)
- mypy (optional type checking)

**No External Runtime Dependencies** - Constitution compliant ✅

---

**Status**: All research complete. Ready to proceed to Phase 1 (data model and contracts).
**Next**: Generate data-model.md and contracts/
