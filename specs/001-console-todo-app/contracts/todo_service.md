# TodoService Interface Contract

**Module**: `todo_app.services.todo_service`
**Purpose**: Business logic layer for todo CRUD operations
**Date**: 2026-01-02

## Overview

The `TodoService` class provides the core business logic for managing todos. It sits between the CLI layer (user interface) and the storage layer (data persistence), enforcing validation rules and coordinating operations.

---

## Class Interface

```python
from typing import List
from todo_app.models.todo import Todo
from todo_app.storage.in_memory_store import InMemoryStore

class TodoService:
    """
    Business logic for todo CRUD operations.

    This service layer:
    - Validates input before creating/updating todos
    - Coordinates with storage layer for persistence
    - Enforces business rules (e.g., title constraints)
    - Provides clean interface for CLI layer

    Attributes:
        _store: Storage implementation (InMemoryStore or future alternatives)
    """

    def __init__(self, store: InMemoryStore):
        """
        Initialize service with a storage backend.

        Args:
            store: Storage implementation for todos
        """
```

---

## Methods

### add_todo

```python
def add_todo(self, title: str) -> Todo:
    """
    Creates a new todo with the given title.

    Validates the title, generates a new ID, creates the Todo instance,
    and persists it to storage.

    Args:
        title: Non-empty string (1-500 chars)

    Returns:
        Todo: Created todo with auto-generated ID and creation timestamp

    Raises:
        ValidationError: If title is empty, whitespace-only, or exceeds 500 chars

    Example:
        >>> service = TodoService(InMemoryStore())
        >>> todo = service.add_todo("Buy groceries")
        >>> print(todo.id, todo.title, todo.completed)
        1 Buy groceries False
    """
```

**Validation**:
- Title must not be empty
- Title must not be whitespace-only
- Title must be ≤ 500 characters
- Delegates to `validators.todo_validator.validate_title()`

**Side Effects**:
- Increments storage ID counter
- Adds todo to storage (list and dict)

**Performance**: O(1) - constant time

---

### list_todos

```python
def list_todos(self) -> List[Todo]:
    """
    Retrieves all todos ordered by creation time (chronological).

    Returns:
        List[Todo]: All todos in creation order (oldest first).
                    Returns empty list if no todos exist.

    Example:
        >>> service = TodoService(InMemoryStore())
        >>> service.add_todo("Task 1")
        >>> service.add_todo("Task 2")
        >>> todos = service.list_todos()
        >>> len(todos)
        2
    """
```

**Validation**: None (listing is always valid)

**Side Effects**: None (read-only operation)

**Performance**: O(n) - iterates all todos

**Empty Case**: Returns `[]` (not an error)

---

### get_todo

```python
def get_todo(self, todo_id: int) -> Todo:
    """
    Retrieves a single todo by ID.

    Args:
        todo_id: Positive integer identifier

    Returns:
        Todo: Todo matching the given ID

    Raises:
        ValidationError: If todo_id is not a positive integer
        TodoNotFoundError: If no todo exists with the given ID

    Example:
        >>> service = TodoService(InMemoryStore())
        >>> todo = service.add_todo("Test")
        >>> retrieved = service.get_todo(todo.id)
        >>> retrieved == todo
        True
    """
```

**Validation**:
- todo_id must be positive integer
- Delegates to `validators.todo_validator.validate_id()`

**Side Effects**: None (read-only operation)

**Performance**: O(1) - dict lookup

**Error Cases**:
- Invalid ID format → `ValidationError`
- ID not found → `TodoNotFoundError`

---

### update_todo_title

```python
def update_todo_title(self, todo_id: int, new_title: str) -> Todo:
    """
    Updates the title of an existing todo.

    Retrieves the todo, validates the new title, updates the title field,
    and returns the updated todo. Does not change completion status.

    Args:
        todo_id: Positive integer identifier
        new_title: New title (1-500 chars, non-empty)

    Returns:
        Todo: Updated todo with new title

    Raises:
        ValidationError: If todo_id is invalid or new_title violates constraints
        TodoNotFoundError: If no todo exists with the given ID

    Example:
        >>> service = TodoService(InMemoryStore())
        >>> todo = service.add_todo("Buy grocries")  # Typo
        >>> updated = service.update_todo_title(todo.id, "Buy groceries")
        >>> updated.title
        'Buy groceries'
    """
```

**Validation**:
- todo_id must be positive integer
- new_title must pass same validation as add_todo

**Side Effects**:
- Modifies todo.title in-place
- Storage automatically reflects change (same object reference)

**Performance**: O(1) - dict lookup + field assignment

**Invariants Preserved**:
- `id` and `created_at` remain unchanged
- `completed` status remains unchanged

---

### mark_complete

```python
def mark_complete(self, todo_id: int) -> Todo:
    """
    Marks a todo as complete (idempotent operation).

    Sets the completed field to True. If the todo is already complete,
    the operation succeeds without error (idempotent behavior).

    Args:
        todo_id: Positive integer identifier

    Returns:
        Todo: Updated todo with completed=True

    Raises:
        ValidationError: If todo_id is invalid
        TodoNotFoundError: If no todo exists with the given ID

    Example:
        >>> service = TodoService(InMemoryStore())
        >>> todo = service.add_todo("Task")
        >>> service.mark_complete(todo.id)
        >>> service.mark_complete(todo.id)  # Idempotent, no error
        >>> todo.completed
        True
    """
```

**Validation**:
- todo_id must be positive integer

**Side Effects**:
- Sets todo.completed = True
- Storage automatically reflects change

**Performance**: O(1) - dict lookup + field assignment

**Idempotency**: Calling multiple times has same effect as calling once

---

### delete_todo

```python
def delete_todo(self, todo_id: int) -> None:
    """
    Removes a todo from the system permanently.

    Args:
        todo_id: Positive integer identifier

    Returns:
        None

    Raises:
        ValidationError: If todo_id is invalid
        TodoNotFoundError: If no todo exists with the given ID

    Example:
        >>> service = TodoService(InMemoryStore())
        >>> todo = service.add_todo("Task")
        >>> service.delete_todo(todo.id)
        >>> service.get_todo(todo.id)  # Raises TodoNotFoundError
    """
```

**Validation**:
- todo_id must be positive integer

**Side Effects**:
- Removes todo from storage (both list and dict)
- ID is never reused (ID counter doesn't decrement)

**Performance**: O(n) - list.remove() requires scan

**Irreversible**: Cannot undo deletion in Phase I

---

## Error Handling

### Custom Exceptions

```python
class ValidationError(Exception):
    """
    Raised when input validation fails.

    Examples:
        - Empty or whitespace-only title
        - Title exceeds 500 characters
        - Invalid todo ID (negative, zero, non-integer)
    """

class TodoNotFoundError(Exception):
    """
    Raised when todo ID doesn't exist in storage.

    Examples:
        - get_todo(999) when max ID is 10
        - delete_todo(5) after todo 5 was already deleted
    """
```

### Error Propagation

Service layer **raises** exceptions; CLI layer **catches** and formats them for user display.

**Service Layer** (this interface):
```python
def add_todo(self, title: str) -> Todo:
    validate_title(title)  # May raise ValidationError
    # ... create and return todo
```

**CLI Layer** (caller):
```python
try:
    todo = service.add_todo(user_input)
    print(f"✓ Added: {todo.title}")
except ValidationError as e:
    print(f"✗ Error: {e}")
```

---

## Dependencies

### Required Modules

- `todo_app.models.todo.Todo`: Domain model
- `todo_app.storage.in_memory_store.InMemoryStore`: Storage backend
- `todo_app.validators.todo_validator`: Validation functions

### Dependency Injection

Storage is injected via constructor (not hardcoded):

```python
# Good: Flexible, testable
service = TodoService(InMemoryStore())

# Future: Can swap storage implementation
service = TodoService(DatabaseStore())
```

**Rationale**: Enables testing with mock storage, future Phase II database migration

---

## Testing Strategy

### Unit Tests

**Test File**: `tests/unit/test_todo_service.py`

**Coverage**:
- ✅ add_todo: Valid inputs, validation errors
- ✅ list_todos: Empty list, multiple todos, ordering
- ✅ get_todo: Existing ID, non-existent ID
- ✅ update_todo_title: Valid update, validation errors, not found
- ✅ mark_complete: First completion, idempotent behavior, not found
- ✅ delete_todo: Successful deletion, not found, subsequent operations fail

**Mock Strategy**:
```python
@pytest.fixture
def mock_store():
    """Mock storage for isolated service testing."""
    return Mock(spec=InMemoryStore)

def test_add_todo_success(mock_store):
    mock_store.get_next_id.return_value = 1
    service = TodoService(mock_store)

    todo = service.add_todo("Test task")

    assert todo.id == 1
    assert todo.title == "Test task"
    mock_store.save.assert_called_once()
```

### Integration Tests

**Test File**: `tests/integration/test_cli_integration.py`

**Coverage**:
- End-to-end flows (add → list → complete → delete)
- Error recovery (invalid command → retry → success)
- Real storage (not mocked)

---

## Contract Guarantees

### Preconditions (caller must ensure)

None - service validates all inputs internally

### Postconditions (service guarantees)

1. **add_todo**: Returns valid Todo with unique ID and created_at
2. **list_todos**: Returns todos in chronological order (oldest first)
3. **get_todo**: Returns exact todo matching ID (not a copy)
4. **update_todo_title**: Only title changes; id, completed, created_at unchanged
5. **mark_complete**: Only completed changes; id, title, created_at unchanged
6. **delete_todo**: Todo no longer retrievable; ID never reused

### Invariants (always true)

1. No duplicate IDs exist
2. Todos ordered by created_at
3. All todos have valid titles (1-500 chars)
4. All IDs are positive integers
5. completed is always boolean (never None)

---

## Performance Characteristics

| Method | Time Complexity | Space Complexity |
|--------|-----------------|------------------|
| add_todo | O(1) | O(1) |
| list_todos | O(n) | O(1) |
| get_todo | O(1) | O(1) |
| update_todo_title | O(1) | O(1) |
| mark_complete | O(1) | O(1) |
| delete_todo | O(n) | O(1) |

*n = number of todos in storage*

**Target**: All operations < 100ms for up to 100 todos

---

## Usage Examples

### Basic CRUD Flow

```python
from todo_app.services.todo_service import TodoService
from todo_app.storage.in_memory_store import InMemoryStore

# Initialize
service = TodoService(InMemoryStore())

# Add todos
todo1 = service.add_todo("Buy groceries")
todo2 = service.add_todo("Write documentation")
todo3 = service.add_todo("Deploy application")

# List all
todos = service.list_todos()
for todo in todos:
    print(f"{todo.id}. [{('X' if todo.completed else ' ')}] {todo.title}")

# Output:
# 1. [ ] Buy groceries
# 2. [ ] Write documentation
# 3. [ ] Deploy application

# Mark complete
service.mark_complete(todo2.id)

# Update title
service.update_todo_title(todo1.id, "Buy groceries 🛒")

# Delete
service.delete_todo(todo3.id)

# Final list
todos = service.list_todos()
# Output:
# 1. [ ] Buy groceries 🛒
# 2. [X] Write documentation
```

### Error Handling

```python
from todo_app.services.todo_service import TodoService
from todo_app.storage.in_memory_store import InMemoryStore
from todo_app.validators.todo_validator import ValidationError
from todo_app.services.exceptions import TodoNotFoundError

service = TodoService(InMemoryStore())

# Validation error
try:
    service.add_todo("")
except ValidationError as e:
    print(f"Error: {e}")  # "Title cannot be empty"

# Not found error
try:
    service.get_todo(999)
except TodoNotFoundError as e:
    print(f"Error: {e}")  # "Todo #999 not found"
```

---

**Status**: TodoService contract complete.
**Next**: Define InMemoryStore and CLI command contracts.
