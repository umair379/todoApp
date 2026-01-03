"""Command handlers for CLI operations."""

from todo_app.services.todo_service import TodoService
from todo_app.exceptions import ValidationError, TodoNotFoundError, CommandError


def handle_add(service: TodoService, args: list[str]) -> str:
    """
    Handle 'add <title>' command.

    Args:
        service: TodoService instance
        args: Command arguments (title words)

    Returns:
        Success message with the created todo ID

    Raises:
        CommandError: If no title provided
        ValidationError: If title is invalid
    """
    if not args:
        raise CommandError("Usage: add <title>")

    title = " ".join(args)
    todo_id = service.add_todo(title)
    return f"Added todo #{todo_id}: {title}"


def handle_list(service: TodoService, args: list[str]) -> str:
    """
    Handle 'list' command.

    Args:
        service: TodoService instance
        args: Command arguments (should be empty)

    Returns:
        Formatted list of all todos
    """
    todos = service.list_todos()

    if not todos:
        return "No todos yet. Use 'add <title>' to create one."

    lines = ["Your todos:"]
    for todo in todos:
        lines.append(f"  {todo}")

    return "\n".join(lines)


def handle_complete(service: TodoService, args: list[str]) -> str:
    """
    Handle 'complete <id>' command.

    Args:
        service: TodoService instance
        args: Command arguments (todo ID)

    Returns:
        Success message

    Raises:
        CommandError: If ID not provided or invalid
        TodoNotFoundError: If todo doesn't exist
    """
    if not args:
        raise CommandError("Usage: complete <id>")

    try:
        todo_id = int(args[0])
    except ValueError:
        raise CommandError(f"Invalid ID: {args[0]}. Must be a number.")

    service.mark_complete(todo_id)
    todo = service.get_todo(todo_id)
    return f"Marked complete: {todo}"


def handle_update(service: TodoService, args: list[str]) -> str:
    """
    Handle 'update <id> <new_title>' command.

    Args:
        service: TodoService instance
        args: Command arguments (ID and new title words)

    Returns:
        Success message

    Raises:
        CommandError: If ID or title not provided or ID invalid
        TodoNotFoundError: If todo doesn't exist
        ValidationError: If new title is invalid
    """
    if len(args) < 2:
        raise CommandError("Usage: update <id> <new_title>")

    try:
        todo_id = int(args[0])
    except ValueError:
        raise CommandError(f"Invalid ID: {args[0]}. Must be a number.")

    new_title = " ".join(args[1:])
    service.update_todo_title(todo_id, new_title)
    todo = service.get_todo(todo_id)
    return f"Updated: {todo}"


def handle_delete(service: TodoService, args: list[str]) -> str:
    """
    Handle 'delete <id>' command.

    Args:
        service: TodoService instance
        args: Command arguments (todo ID)

    Returns:
        Success message

    Raises:
        CommandError: If ID not provided or invalid
        TodoNotFoundError: If todo doesn't exist
    """
    if not args:
        raise CommandError("Usage: delete <id>")

    try:
        todo_id = int(args[0])
    except ValueError:
        raise CommandError(f"Invalid ID: {args[0]}. Must be a number.")

    todo = service.get_todo(todo_id)  # Get before deleting for message
    service.delete_todo(todo_id)
    return f"Deleted: {todo}"


def handle_help(service: TodoService, args: list[str]) -> str:
    """
    Handle 'help' command.

    Args:
        service: TodoService instance (unused)
        args: Command arguments (unused)

    Returns:
        Help message with available commands
    """
    return """Available commands:
  add <title>       - Add a new todo
  list              - List all todos
  complete <id>     - Mark a todo as complete
  update <id> <new> - Update a todo's title
  delete <id>       - Delete a todo
  help              - Show this help message
  quit              - Exit the application"""


def handle_quit(service: TodoService, args: list[str]) -> str:
    """
    Handle 'quit' command.

    Args:
        service: TodoService instance (unused)
        args: Command arguments (unused)

    Returns:
        Goodbye message
    """
    return "Goodbye!"
