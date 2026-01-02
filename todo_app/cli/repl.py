"""REPL (Read-Eval-Print Loop) for interactive console interface."""

import sys
import locale

# Ensure UTF-8 encoding on Windows
if sys.platform == "win32":
    # Try to set console to UTF-8
    try:
        import ctypes
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        ctypes.windll.kernel32.SetConsoleCP(65001)
    except:
        pass

    # Set stdout/stderr to UTF-8 with error handling
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')

from todo_app.services.todo_service import TodoService
from todo_app.storage.in_memory_store import InMemoryStore
from todo_app.cli.commands import (
    handle_add,
    handle_list,
    handle_complete,
    handle_update,
    handle_delete,
    handle_help,
    handle_quit,
)
from todo_app.exceptions import ValidationError, TodoNotFoundError, CommandError


# Command dispatch table
COMMANDS = {
    "add": handle_add,
    "list": handle_list,
    "complete": handle_complete,
    "update": handle_update,
    "delete": handle_delete,
    "help": handle_help,
    "quit": handle_quit,
}


def print_welcome():
    """Print welcome message."""
    print("=" * 50)
    print("Welcome to Todo App - Phase I")
    print("=" * 50)
    print("Type 'help' for available commands")
    print()


def parse_command(user_input: str) -> tuple[str, list[str]]:
    """
    Parse user input into command and arguments.

    Args:
        user_input: Raw input string

    Returns:
        Tuple of (command, arguments)
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []

    command = parts[0].lower()
    args = parts[1:]
    return command, args


def execute_command(service: TodoService, command: str, args: list[str]) -> str | None:
    """
    Execute a command and return the result.

    Args:
        service: TodoService instance
        command: Command name
        args: Command arguments

    Returns:
        Result message, or None if quit

    Raises:
        Various exceptions for error conditions
    """
    if command not in COMMANDS:
        raise CommandError(f"Unknown command: {command}. Type 'help' for available commands.")

    handler = COMMANDS[command]
    result = handler(service, args)

    # Special handling for quit - return None to signal exit
    if command == "quit":
        return None

    return result


def start_repl():
    """
    Start the Read-Eval-Print Loop.

    Initializes the application and runs the interactive loop.
    """
    # Initialize storage and service
    store = InMemoryStore()
    service = TodoService(store)

    # Print welcome
    print_welcome()

    # Main REPL loop
    while True:
        try:
            # Read
            user_input = input("todo> ").strip()

            # Skip empty input
            if not user_input:
                continue

            # Parse
            command, args = parse_command(user_input)

            # Eval
            result = execute_command(service, command, args)

            # Print
            if result is None:
                # Quit command returns None - exit
                print("Goodbye!")
                sys.exit(0)
            else:
                print(result)
                print()

        except (ValidationError, TodoNotFoundError, CommandError) as e:
            print(f"Error: {e}")
            print()

        except KeyboardInterrupt:
            print("\nInterrupted. Type 'quit' to exit.")
            print()

        except EOFError:
            print("\nGoodbye!")
            sys.exit(0)

        except Exception as e:
            print(f"Unexpected error: {e}")
            print("Please report this issue.")
            print()
