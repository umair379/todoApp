# Todo App - Phase I: In-Memory Console Application

A simple, in-memory todo application built with Python 3.13+ following spec-driven development principles.

## Features

- ✅ Add new todos
- ✅ View all todos
- ✅ Mark todos as complete
- ✅ Update todo titles
- ✅ Delete todos
- ✅ Interactive console interface with help

## Requirements

- Python 3.13 or higher
- No external dependencies (stdlib only)

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd todoApp

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"
```

## Usage

```bash
# Run the application
python -m todo_app

# Or use the installed script
todo
```

### Available Commands

- `add <title>` - Create a new todo
- `list` - Show all todos
- `complete <id>` - Mark todo as complete
- `update <id> <new title>` - Update todo title
- `delete <id>` - Remove a todo
- `help` - Show command help
- `quit` - Exit the application

## Development

```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov=todo_app --cov-report=term-missing

# Run linter
ruff check todo_app/

# Format code
ruff format todo_app/

# Type checking (optional for Phase I)
mypy todo_app/
```

## Project Structure

```
todo_app/           # Main application package
├── models/         # Domain models
├── services/       # Business logic
├── storage/        # Data persistence
├── cli/            # Command-line interface
└── validators/     # Input validation

tests/              # Test suite
├── unit/           # Unit tests
├── integration/    # Integration tests
└── fixtures/       # Test fixtures
```

## Architecture

This is Phase I of a multi-phase project following a spec-driven development approach:

- **Language**: Python 3.13+
- **Storage**: In-memory (list + dict hybrid)
- **Interface**: Console/CLI
- **Testing**: pytest with >90% coverage target
- **Style**: PEP 8 compliant

## License

MIT License

## Contributing

This project follows strict TDD (Test-Driven Development):
1. Write tests FIRST
2. Verify tests FAIL
3. Implement minimal code to pass
4. Refactor while keeping tests green

See `specs/001-console-todo-app/` for detailed specifications and tasks.
