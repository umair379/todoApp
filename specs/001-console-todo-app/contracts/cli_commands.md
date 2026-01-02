# CLI Commands Interface Contract

**Module**: `todo_app.cli.commands`
**Purpose**: Command handlers for CLI user interface
**Date**: 2026-01-02

## Overview

The CLI commands module provides handler functions for each user command (add, list, update, delete, complete, help, quit). Each handler coordinates with the TodoService to execute operations and formats output for console display.

---

## Command Handler Interface

Each command handler follows this signature pattern:

```python
from typing import List
from todo_app.services.todo_service import TodoService

def handle_<command>(service: TodoService, args: List[str]) -> str:
    """
    Handles '<command>' command.

    Args:
        service: TodoService instance for business logic
        args: Command arguments (parsed from user input)

    Returns:
        str: Formatted message for console display (success or error)
    """
```

---

## Commands

### handle_add

```python
def handle_add(service: TodoService, args: List[str]) -> str:
    """
    Handles 'add' command to create a new todo.

    Args:
        service: TodoService instance
        args: List of words forming the title (e.g., ["Buy", "groceries"])

    Returns:
        Success message with ID and title, or error message

    Behavior:
        - Joins args into single title string (space-separated)
        - Calls service.add_todo(title)
        - Formats success/error message

    Examples:
        >>> handle_add(service, ["Buy", "groceries"])
        "✓ Added todo #1: Buy groceries"

        >>> handle_add(service, [])
        "✗ Error: Title cannot be empty"

        >>> handle_add(service, ["a" * 501])
        "✗ Error: Title too long (max 500 chars): got 501"
    """
```

**Input Parsing**:
- `args = ["Buy", "groceries"]` → `title = "Buy groceries"`
- `args = []` → `title = ""` → ValidationError

**Output Format**:
- **Success**: `✓ Added todo #<id>: <title>`
- **Error**: `✗ Error: <error_message>`

---

### handle_list

```python
def handle_list(service: TodoService, args: List[str]) -> str:
    """
    Handles 'list' command to display all todos.

    Args:
        service: TodoService instance
        args: Ignored (list takes no arguments)

    Returns:
        Formatted table of todos, or "No todos found" message

    Behavior:
        - Calls service.list_todos()
        - Formats todos as table
        - Shows ID, status, title for each todo

    Examples:
        >>> handle_list(service, [])
        \"\"\"
        ============================================================
        ID    Status       Title
        ============================================================
        1     [ ] Pending  Buy groceries
        2     [✓] Done     Write tests
        ============================================================
        Total: 2 todos
        \"\"\"

        >>> handle_list(service, [])  # No todos
        "No todos found. Use 'add <title>' to create one."
    """
```

**Output Format** (with todos):
```
============================================================
ID    Status       Title
============================================================
<id>  [✓] Done     <title>  (if completed)
<id>  [ ] Pending  <title>  (if incomplete)
============================================================
Total: <count> todos
```

**Output Format** (empty):
```
No todos found. Use 'add <title>' to create one.
```

---

### handle_complete

```python
def handle_complete(service: TodoService, args: List[str]) -> str:
    """
    Handles 'complete' command to mark a todo as done.

    Args:
        service: TodoService instance
        args: List with single element - todo ID (e.g., ["3"])

    Returns:
        Success message, or error message

    Behavior:
        - Parses first arg as integer ID
        - Calls service.mark_complete(id)
        - Formats success/error message

    Examples:
        >>> handle_complete(service, ["2"])
        "✓ Marked complete: #2 Write tests"

        >>> handle_complete(service, ["999"])
        "✗ Error: Todo #999 not found"

        >>> handle_complete(service, ["abc"])
        "✗ Error: ID must be a number: got 'abc'"

        >>> handle_complete(service, [])
        "✗ Error: Missing ID. Usage: complete <id>"
    """
```

**Input Parsing**:
- `args = ["3"]` → `todo_id = 3`
- `args = ["abc"]` → ValidationError
- `args = []` → CommandError (usage help)

**Output Format**:
- **Success**: `✓ Marked complete: #<id> <title>`
- **Not Found**: `✗ Error: Todo #<id> not found`
- **Invalid ID**: `✗ Error: ID must be a number: got '<input>'`
- **Missing ID**: `✗ Error: Missing ID. Usage: complete <id>`

---

### handle_update

```python
def handle_update(service: TodoService, args: List[str]) -> str:
    """
    Handles 'update' command to change a todo's title.

    Args:
        service: TodoService instance
        args: List with ID + new title words (e.g., ["2", "Buy", "milk"])

    Returns:
        Success message, or error message

    Behavior:
        - First arg is todo ID
        - Remaining args joined as new title
        - Calls service.update_todo_title(id, new_title)

    Examples:
        >>> handle_update(service, ["1", "Buy", "groceries", "🛒"])
        "✓ Updated todo #1: Buy groceries 🛒"

        >>> handle_update(service, ["999", "New", "title"])
        "✗ Error: Todo #999 not found"

        >>> handle_update(service, ["1"])
        "✗ Error: Missing new title. Usage: update <id> <new title>"

        >>> handle_update(service, [])
        "✗ Error: Missing arguments. Usage: update <id> <new title>"
    """
```

**Input Parsing**:
- `args = ["2", "Buy", "milk"]` → `id=2, title="Buy milk"`
- `args = ["2"]` → CommandError (missing title)
- `args = []` → CommandError (missing all)

**Output Format**:
- **Success**: `✓ Updated todo #<id>: <new_title>`
- **Not Found**: `✗ Error: Todo #<id> not found`
- **Missing Title**: `✗ Error: Missing new title. Usage: update <id> <new title>`

---

### handle_delete

```python
def handle_delete(service: TodoService, args: List[str]) -> str:
    """
    Handles 'delete' command to remove a todo.

    Args:
        service: TodoService instance
        args: List with single element - todo ID (e.g., ["5"])

    Returns:
        Success message, or error message

    Behavior:
        - Parses first arg as integer ID
        - Calls service.delete_todo(id)
        - Formats success/error message

    Examples:
        >>> handle_delete(service, ["3"])
        "✓ Deleted todo #3"

        >>> handle_delete(service, ["999"])
        "✗ Error: Todo #999 not found"

        >>> handle_delete(service, [])
        "✗ Error: Missing ID. Usage: delete <id>"
    """
```

**Input Parsing**: Same as `handle_complete`

**Output Format**:
- **Success**: `✓ Deleted todo #<id>`
- **Not Found**: `✗ Error: Todo #<id> not found`
- **Invalid ID**: `✗ Error: ID must be a number: got '<input>'`

---

### handle_help

```python
def handle_help(service: TodoService, args: List[str]) -> str:
    """
    Handles 'help' command to display usage information.

    Args:
        service: Ignored (help doesn't need service)
        args: Ignored (help takes no arguments)

    Returns:
        Formatted help text with all commands and examples

    Example:
        >>> handle_help(service, [])
        \"\"\"
        Available Commands:

        add <title>       - Create a new todo
                           Example: add Buy groceries

        list              - Show all todos

        complete <id>     - Mark todo as complete
                           Example: complete 3

        update <id> <new> - Update todo title
                           Example: update 2 Buy milk instead

        delete <id>       - Remove a todo
                           Example: delete 5

        help              - Show this help message

        quit              - Exit the application
        \"\"\"
    """
```

**Output**: Static help text (no dynamic content)

---

### handle_quit

```python
def handle_quit(service: TodoService, args: List[str]) -> str:
    """
    Handles 'quit' command to exit the application.

    Args:
        service: Ignored
        args: Ignored

    Returns:
        Goodbye message

    Behavior:
        - Returns message, then caller terminates loop

    Example:
        >>> handle_quit(service, [])
        "Goodbye! (Note: All todos will be lost - Phase I has no persistence)"
    """
```

**Output**: Goodbye message with persistence warning

**Side Effect**: Caller (menu loop) terminates after this message

---

## Command Registry

### Dispatcher Mapping

```python
# Map command names to handler functions
COMMAND_HANDLERS = {
    "add": handle_add,
    "list": handle_list,
    "complete": handle_complete,
    "update": handle_update,
    "delete": handle_delete,
    "help": handle_help,
    "quit": handle_quit,
}

def dispatch_command(service: TodoService, command: str, args: List[str]) -> str:
    """
    Routes command to appropriate handler.

    Args:
        service: TodoService instance
        command: Command name (lowercase)
        args: Command arguments

    Returns:
        Handler output (success/error message)

    Example:
        >>> dispatch_command(service, "add", ["Task"])
        "✓ Added todo #1: Task"

        >>> dispatch_command(service, "invalid", [])
        "✗ Error: Unknown command 'invalid'. Type 'help' for options."
    """
    handler = COMMAND_HANDLERS.get(command)
    if handler is None:
        return f"✗ Error: Unknown command '{command}'. Type 'help' for options."
    return handler(service, args)
```

---

## Error Handling

### Error Message Format

All error messages follow this structure:

```
✗ Error: <what went wrong>
  <optional suggestion>
```

**Examples**:
```
✗ Error: Todo #5 not found
  Tip: Use 'list' to see all todos

✗ Error: Title cannot be empty
  Usage: add <title>

✗ Error: Unknown command 'delet'
  Type 'help' for available commands
  Did you mean: 'delete'?
```

### Exception Catching

```python
def handle_add(service: TodoService, args: List[str]) -> str:
    try:
        title = " ".join(args)
        todo = service.add_todo(title)
        return f"✓ Added todo #{todo.id}: {todo.title}"
    except ValidationError as e:
        return f"✗ Error: {e}\n  Usage: add <title>"
    except Exception as e:
        return f"✗ Unexpected error: {e}"
```

**Strategy**: Catch all exceptions, format as user-friendly messages

---

## Input Parsing

### Command Input Format

User input: `<command> [arg1] [arg2] ...`

**Parsing Steps**:
1. Split input by whitespace
2. First token = command (lowercase)
3. Remaining tokens = args list

**Example**:
```
Input: "add Buy groceries"
→ command="add", args=["Buy", "groceries"]

Input: "complete 3"
→ command="complete", args=["3"]

Input: "list"
→ command="list", args=[]
```

### Special Cases

**Empty Input**:
```
Input: ""
→ command="", args=[] → Unknown command error
```

**Extra Whitespace**:
```
Input: "  add   Task  "
→ command="add", args=["Task"] (trimmed and normalized)
```

**Case Insensitivity**:
```
Input: "ADD Task" or "Add Task"
→ command="add" (normalized to lowercase)
```

---

## Output Formatting

### Success Messages

**Pattern**: `✓ <Action>: <details>`

**Examples**:
- `✓ Added todo #1: Buy groceries`
- `✓ Marked complete: #2 Write tests`
- `✓ Updated todo #3: Deploy app`
- `✓ Deleted todo #4`

### Error Messages

**Pattern**: `✗ Error: <message>` + optional `  <suggestion>`

**Examples**:
- `✗ Error: Todo #99 not found`
- `✗ Error: Title cannot be empty\n  Usage: add <title>`

### Lists/Tables

**Pattern**: ASCII table with headers and separators

```
============================================================
ID    Status       Title
============================================================
1     [ ] Pending  Task 1
2     [✓] Done     Task 2
============================================================
Total: 2 todos
```

---

## Testing Strategy

### Unit Tests

**Test File**: `tests/unit/test_commands.py`

**Coverage**:
- ✅ Each command: Valid input → success message
- ✅ Each command: Invalid input → error message
- ✅ Input parsing edge cases (empty, extra whitespace)
- ✅ Output format validation (regex match)

**Mock Service**:
```python
@pytest.fixture
def mock_service():
    return Mock(spec=TodoService)

def test_handle_add_success(mock_service):
    mock_service.add_todo.return_value = Todo(id=1, title="Test")
    result = handle_add(mock_service, ["Test"])
    assert "✓ Added todo #1: Test" in result
```

### Integration Tests

**Test File**: `tests/integration/test_cli_integration.py`

**Coverage**:
- End-to-end command sequences
- Real service + real storage (not mocked)
- Error recovery flows

---

## Contract Guarantees

### Preconditions (caller ensures)

1. `service` is valid TodoService instance
2. `args` is list of strings (may be empty)

### Postconditions (handlers guarantee)

1. Returns non-empty string (never None or empty)
2. String is ready for console display (includes newlines if multi-line)
3. All exceptions caught and formatted as error messages

### Invariants

1. Success messages start with `✓`
2. Error messages start with `✗ Error:`
3. Service state unchanged on error (rollback not needed - exceptions prevent state change)

---

**Status**: CLI commands contract complete.
**Next**: Create quickstart.md developer guide.
