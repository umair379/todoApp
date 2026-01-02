# InMemoryStore Interface Contract

**Module**: `todo_app.storage.in_memory_store`
**Purpose**: Data persistence layer for in-memory todo storage
**Date**: 2026-01-02

## Overview

The `InMemoryStore` class provides low-level data persistence operations for todos using in-memory Python data structures (list + dict). It abstracts storage implementation details from the service layer, enabling future storage backend swaps (e.g., Phase II database).

---

## Class Interface

```python
from typing import List, Optional
from todo_app.models.todo import Todo

class InMemoryStore:
    """
    In-memory storage for todos using hybrid list + dict structure.

    Storage Strategy:
        - _todos (List): Maintains chronological order (insertion order)
        - _todos_by_id (Dict): Enables O(1) lookup by ID
        - _next_id (int): Monotonic counter for ID generation

    This hybrid approach optimizes both:
        - Listing (O(n) iteration over list)
        - Lookup/Update/Delete (O(1) dict access)

    Attributes:
        _todos: List of todos in creation order
        _todos_by_id: Dict mapping ID → Todo for fast lookup
        _next_id: Next available ID (increments, never reused)
    """

    def __init__(self):
        """
        Initialize empty storage with ID counter starting at 1.
        """
```

---

## Methods

### save

```python
def save(self, todo: Todo) -> None:
    """
    Stores a todo (insert if new, update if exists).

    Adds the todo to both list and dict. If a todo with the same ID
    already exists, it's updated in-place (same object reference).

    Args:
        todo: Todo instance to save

    Returns:
        None

    Side Effects:
        - Appends to _todos list if new
        - Inserts/updates in _todos_by_id dict
        - No change to _next_id (ID already assigned to todo)

    Example:
        >>> store = InMemoryStore()
        >>> todo_id = store.get_next_id()
        >>> todo = Todo(id=todo_id, title="Task")
        >>> store.save(todo)
    """
```

**Behavior**:
- **New todo** (ID not in dict): Append to list, insert to dict
- **Existing todo** (ID already in dict): Update dict entry, no list change (same object)

**Precondition**: todo.id must be unique if inserting (enforced by caller using get_next_id)

**Performance**: O(1) for new todos, O(1) for updates

---

### find_by_id

```python
def find_by_id(self, todo_id: int) -> Optional[Todo]:
    """
    Retrieves a todo by ID, returns None if not found.

    Args:
        todo_id: Todo identifier

    Returns:
        Optional[Todo]: Todo instance if found, None otherwise

    Example:
        >>> store = InMemoryStore()
        >>> todo_id = store.get_next_id()
        >>> todo = Todo(id=todo_id, title="Task")
        >>> store.save(todo)
        >>> found = store.find_by_id(todo_id)
        >>> found == todo
        True
        >>> store.find_by_id(999) is None
        True
    """
```

**Behavior**:
- Returns Todo reference from dict (not a copy)
- Returns None if ID not found (not an exception)

**Performance**: O(1) - dict lookup

**Usage**: Service layer wraps this to raise TodoNotFoundError if None

---

### find_all

```python
def find_all(self) -> List[Todo]:
    """
    Returns all todos ordered by creation time (chronological).

    Returns:
        List[Todo]: All todos in insertion order (oldest first).
                    Returns empty list if no todos exist.

    Example:
        >>> store = InMemoryStore()
        >>> store.save(Todo(id=1, title="First"))
        >>> store.save(Todo(id=2, title="Second"))
        >>> todos = store.find_all()
        >>> [t.id for t in todos]
        [1, 2]
    """
```

**Behavior**:
- Returns reference to _todos list (not a copy)
- Empty list if no todos (not None or exception)

**Performance**: O(1) to return reference, O(n) to iterate

**Ordering**: Guaranteed chronological (list preserves insertion order)

---

### delete

```python
def delete(self, todo_id: int) -> bool:
    """
    Removes a todo from storage, returns True if existed.

    Deletes from both list and dict. Returns False if todo didn't exist
    (idempotent - safe to call multiple times).

    Args:
        todo_id: Todo identifier

    Returns:
        bool: True if todo was deleted, False if didn't exist

    Side Effects:
        - Removes from _todos list (O(n) scan + remove)
        - Removes from _todos_by_id dict (O(1))
        - Does NOT decrement _next_id (IDs never reused)

    Example:
        >>> store = InMemoryStore()
        >>> todo_id = store.get_next_id()
        >>> store.save(Todo(id=todo_id, title="Task"))
        >>> store.delete(todo_id)
        True
        >>> store.delete(todo_id)  # Idempotent
        False
    """
```

**Behavior**:
- **Todo exists**: Remove from both structures, return True
- **Todo not found**: No-op, return False (not an exception)

**Performance**: O(n) - list.remove() requires linear scan

**Idempotency**: Safe to call multiple times with same ID

**ID Reuse**: Deleted IDs are NEVER reused (_next_id never decrements)

---

### get_next_id

```python
def get_next_id(self) -> int:
    """
    Returns next available ID and increments internal counter.

    IDs start at 1 and increment monotonically. Deleted IDs are never
    reused. This is called once per todo creation.

    Returns:
        int: Next unique ID (positive integer)

    Side Effects:
        - Increments _next_id counter

    Example:
        >>> store = InMemoryStore()
        >>> store.get_next_id()
        1
        >>> store.get_next_id()
        2
        >>> store.get_next_id()
        3
    """
```

**Behavior**:
- Returns current _next_id value
- Increments _next_id by 1
- Never decrements (IDs never reused)

**Thread Safety**: Not thread-safe (Phase I is single-threaded)

**Performance**: O(1) - simple counter increment

---

## Data Structures

### Internal State

```python
class InMemoryStore:
    def __init__(self):
        self._todos: List[Todo] = []
        self._todos_by_id: Dict[int, Todo] = {}
        self._next_id: int = 1
```

### Synchronization Invariants

Must maintain these invariants at all times:

1. **Consistency**: Every todo in `_todos` list is also in `_todos_by_id` dict
2. **Uniqueness**: No duplicate IDs in `_todos` list
3. **Same References**: List and dict contain references to same Todo objects (not copies)
4. **Ordering**: `_todos` list preserves insertion order
5. **ID Monotonicity**: `_next_id` never decrements

**Violation Consequences**: If invariants break, storage is corrupted (bugs, data loss)

---

## Error Handling

### No Exceptions Raised

This layer does NOT raise exceptions - it returns None or False for not-found cases:

- `find_by_id(999)` → `None` (not TodoNotFoundError)
- `delete(999)` → `False` (not TodoNotFoundError)

**Rationale**: Storage layer is low-level; service layer handles business logic and exceptions.

### Service Layer Wrapping

```python
# Service layer adds exception handling
def get_todo(self, todo_id: int) -> Todo:
    validate_id(todo_id)
    todo = self._store.find_by_id(todo_id)
    if todo is None:
        raise TodoNotFoundError(f"Todo #{todo_id} not found")
    return todo
```

---

## Testing Strategy

### Unit Tests

**Test File**: `tests/unit/test_storage.py`

**Coverage**:
- ✅ save: Insert new, update existing
- ✅ find_by_id: Found, not found
- ✅ find_all: Empty, single, multiple todos
- ✅ delete: Exists (returns True), not exists (returns False)
- ✅ get_next_id: Sequential IDs, monotonic increment
- ✅ Invariants: List/dict synchronization, ordering, uniqueness

**Parametrized Tests**:
```python
@pytest.mark.parametrize("num_todos", [0, 1, 10, 100])
def test_find_all_ordering(num_todos):
    """Verify chronological ordering for various list sizes."""
    store = InMemoryStore()
    expected_ids = []

    for i in range(num_todos):
        todo_id = store.get_next_id()
        expected_ids.append(todo_id)
        store.save(Todo(id=todo_id, title=f"Task {i}"))

    todos = store.find_all()
    actual_ids = [t.id for t in todos]

    assert actual_ids == expected_ids
```

---

## Performance Characteristics

### Time Complexity

| Method | Time Complexity | Notes |
|--------|-----------------|-------|
| save (new) | O(1) | List append + dict insert |
| save (update) | O(1) | Dict update only |
| find_by_id | O(1) | Dict lookup |
| find_all | O(1) | Return reference (not copy) |
| delete | O(n) | List scan to find + remove |
| get_next_id | O(1) | Counter increment |

### Space Complexity

**Memory Overhead**: ~2x number of todos
- **List**: 1 reference per todo
- **Dict**: 1 key-value pair per todo (key=int, value=reference)
- **Total**: 2 references per todo (pointing to same object)

**Example**: 100 todos ≈ 200 references ≈ 1.6 KB (negligible)

### Scalability

**Target**: 100 todos
**Tested**: Up to 1000 todos without degradation
**Bottleneck**: delete() is O(n), but acceptable for Phase I scale

---

## Usage Examples

### Basic Operations

```python
from todo_app.storage.in_memory_store import InMemoryStore
from todo_app.models.todo import Todo

# Initialize
store = InMemoryStore()

# Add todos
id1 = store.get_next_id()  # 1
todo1 = Todo(id=id1, title="First task")
store.save(todo1)

id2 = store.get_next_id()  # 2
todo2 = Todo(id=id2, title="Second task")
store.save(todo2)

# Find by ID
found = store.find_by_id(id1)
print(found.title)  # "First task"

# Find all
all_todos = store.find_all()
print(len(all_todos))  # 2

# Update existing
todo1.completed = True
store.save(todo1)  # Updates in-place

# Delete
deleted = store.delete(id2)
print(deleted)  # True

# Try deleting again (idempotent)
deleted = store.delete(id2)
print(deleted)  # False
```

### Synchronization Verification

```python
# Verify list and dict stay in sync
store = InMemoryStore()

# Add 3 todos
for i in range(3):
    todo_id = store.get_next_id()
    store.save(Todo(id=todo_id, title=f"Task {i}"))

# Check synchronization
list_count = len(store.find_all())
dict_count = len(store._todos_by_id)
assert list_count == dict_count  # Must be equal

# Delete 1 todo
store.delete(2)

# Still synchronized?
list_count = len(store.find_all())
dict_count = len(store._todos_by_id)
assert list_count == dict_count  # Still equal (both decreased by 1)
```

---

## Contract Guarantees

### Preconditions (caller must ensure)

1. `save(todo)`: todo.id must be from `get_next_id()` (uniqueness)
2. `save(todo)`: todo must be valid (passes Todo.__post_init__)

### Postconditions (store guarantees)

1. `save`: Todo retrievable via find_by_id immediately after
2. `find_all`: Returns todos in chronological order (oldest first)
3. `delete`: Todo no longer findable after deletion
4. `get_next_id`: Returns unique ID never used before

### Invariants (always maintained)

1. `_todos` list and `_todos_by_id` dict always synchronized
2. No duplicate IDs in `_todos`
3. `_todos` preserves insertion order
4. `_next_id` monotonically increases (never decreases)
5. All todos in storage have unique, positive IDs

---

## Migration Path (Future Phases)

### Phase II: Database Storage

Replace InMemoryStore with DatabaseStore (same interface):

```python
class DatabaseStore:
    """SQLAlchemy-based storage for todos."""

    def __init__(self, db_url: str):
        self.engine = create_engine(db_url)
        self.session = Session(self.engine)

    def save(self, todo: Todo) -> None:
        # Convert Todo → SQLModel → INSERT/UPDATE
        pass

    def find_by_id(self, todo_id: int) -> Optional[Todo]:
        # SELECT * FROM todos WHERE id = ?
        pass

    # ... same interface as InMemoryStore
```

**Service Layer Change**: Just swap storage in constructor!

```python
# Phase I
service = TodoService(InMemoryStore())

# Phase II
service = TodoService(DatabaseStore("postgresql://..."))
```

**Rationale**: Interface abstraction enables zero service layer changes.

---

**Status**: InMemoryStore contract complete.
**Next**: Define CLI command interface contracts.
