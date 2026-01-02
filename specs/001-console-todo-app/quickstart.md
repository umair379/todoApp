# Developer Quickstart: Phase I Console Todo App

**Feature**: In-Memory Python Console Todo App
**Date**: 2026-01-02
**Target Audience**: Developers implementing or contributing to Phase I

## Overview

This guide provides setup instructions and development workflows for the Phase I console todo application. Follow these steps to get your development environment configured and start contributing.

---

## Prerequisites

### Required

- **Python 3.13 or higher**
  - Download from [python.org](https://python.org) or use pyenv
  - Verify: `python --version` should show `Python 3.13.x`

- **pip package manager**
  - Included with Python 3.13+
  - Verify: `pip --version`

### Optional (Recommended)

- **Git** for version control
- **Code editor** with Python support (VS Code, PyCharm, etc.)
- **pyenv** for managing Python versions

---

## Setup Steps

### 1. Clone Repository

```bash
git clone <repository-url>
cd todoApp
```

### 2. Check Out Feature Branch

```bash
git checkout 001-console-todo-app
```

### 3. Create Virtual Environment

**Why**: Isolates project dependencies from system Python

**macOS/Linux**:
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**:
```powershell
python -m venv venv
venv\Scripts\activate
```

**Verify**: Your terminal prompt should show `(venv)` prefix

### 4. Install Dependencies

```bash
# Install in editable mode with dev dependencies
pip install -e ".[dev]"
```

**What this installs**:
- Core app: No runtime dependencies (stdlib only)
- Dev tools: pytest, pytest-cov, ruff, mypy

**Expected output**:
```
Successfully installed pytest-8.x.x pytest-cov-5.x.x ruff-0.x.x mypy-1.x.x
```

### 5. Verify Installation

```bash
# Run tests (should initially fail - no implementation yet)
pytest

# Check linter setup
ruff check todo_app/

# Verify coverage tool
pytest --cov=todo_app
```

---

## Project Structure

```
todoApp/
├── todo_app/                # Main application package
│   ├── __init__.py
│   ├── __main__.py         # Entry point: python -m todo_app
│   ├── models/             # Domain models
│   │   ├── __init__.py
│   │   └── todo.py
│   ├── services/           # Business logic
│   │   ├── __init__.py
│   │   └── todo_service.py
│   ├── storage/            # Data access
│   │   ├── __init__.py
│   │   └── in_memory_store.py
│   ├── cli/                # User interface
│   │   ├── __init__.py
│   │   ├── commands.py
│   │   ├── menu.py
│   │   └── display.py
│   └── validators/         # Input validation
│       ├── __init__.py
│       └── todo_validator.py
│
├── tests/                  # Test suite
│   ├── unit/               # Isolated unit tests
│   │   ├── test_todo_model.py
│   │   ├── test_todo_service.py
│   │   ├── test_validators.py
│   │   └── test_storage.py
│   ├── integration/        # Multi-component tests
│   │   └── test_cli_integration.py
│   └── fixtures/           # Shared test data
│       └── sample_todos.py
│
├── specs/                  # Design documentation
│   └── 001-console-todo-app/
│       ├── spec.md         # Feature specification
│       ├── plan.md         # Implementation plan
│       ├── research.md     # Technology decisions
│       ├── data-model.md   # Domain model
│       ├── contracts/      # Interface contracts
│       └── quickstart.md   # This file
│
├── pyproject.toml          # Project metadata & deps
├── pytest.ini              # Pytest configuration
├── .python-version         # Python version (3.13)
└── README.md               # User-facing documentation
```

---

## Development Workflow

### Running the Application

```bash
# From project root
python -m todo_app
```

**Expected**: Interactive menu with commands (add, list, complete, etc.)

### Running Tests

**All tests**:
```bash
pytest
```

**With coverage**:
```bash
pytest --cov=todo_app --cov-report=term-missing
```

**Coverage target**: >90% overall, 100% for critical paths

**Specific test file**:
```bash
pytest tests/unit/test_todo_service.py
```

**Specific test function**:
```bash
pytest tests/unit/test_todo_service.py::test_add_todo_success
```

**Verbose mode** (see test names):
```bash
pytest -v
```

**Stop on first failure**:
```bash
pytest -x
```

### Code Quality Checks

**Linting** (check for issues):
```bash
ruff check todo_app/
```

**Auto-fix** (fix what can be fixed):
```bash
ruff check --fix todo_app/
```

**Formatting**:
```bash
# Check formatting
ruff format --check todo_app/

# Apply formatting
ruff format todo_app/
```

**Type Checking** (optional for Phase I):
```bash
mypy todo_app/
```

### Pre-Commit Checklist

Before committing code, run:

```bash
# 1. Format code
ruff format todo_app/

# 2. Fix linting issues
ruff check --fix todo_app/

# 3. Run tests
pytest

# 4. Check coverage
pytest --cov=todo_app --cov-report=term-missing

# 5. Verify 90%+ coverage
```

**Expected**: All checks pass, coverage ≥90%

---

## Test-Driven Development (TDD) Cycle

Phase I follows strict TDD per constitution:

### Red-Green-Refactor

1. **Red**: Write failing test first
   ```bash
   # tests/unit/test_todo_service.py
   def test_add_todo_success():
       service = TodoService(InMemoryStore())
       todo = service.add_todo("Test task")
       assert todo.id == 1
       assert todo.title == "Test task"
   ```

   Run test (should fail):
   ```bash
   pytest tests/unit/test_todo_service.py::test_add_todo_success
   ```

2. **Green**: Write minimal code to pass
   ```python
   # todo_app/services/todo_service.py
   def add_todo(self, title: str) -> Todo:
       # Minimal implementation
       pass
   ```

   Run test (should pass):
   ```bash
   pytest tests/unit/test_todo_service.py::test_add_todo_success
   ```

3. **Refactor**: Improve code without breaking tests
   ```python
   # Add validation, error handling, etc.
   ```

   Run all tests:
   ```bash
   pytest
   ```

**Repeat** for each feature/requirement

---

## Common Tasks

### Add a New Feature

1. Write spec acceptance criteria in `specs/001-console-todo-app/spec.md`
2. Add test in appropriate test file
3. Run test (should fail)
4. Implement feature
5. Run test (should pass)
6. Run full test suite
7. Check coverage

### Fix a Bug

1. Write test that reproduces bug
2. Verify test fails
3. Fix bug
4. Verify test passes
5. Run full test suite
6. Update documentation if needed

### Add a New Module

1. Create file in appropriate package (`models/`, `services/`, etc.)
2. Add `__init__.py` if new package
3. Import in parent `__init__.py` if needed
4. Create corresponding test file in `tests/`
5. Write tests
6. Implement module

---

## Debugging

### Print Debugging

```python
# Add print statements
def add_todo(self, title: str) -> Todo:
    print(f"DEBUG: Adding todo with title: {title}")
    # ... rest of code
```

Run with output:
```bash
python -m todo_app
```

### pytest Debugging

**Show print output in tests**:
```bash
pytest -s
```

**Drop into debugger on failure**:
```bash
pytest --pdb
```

**Using built-in debugger**:
```python
def test_something():
    import pdb; pdb.set_trace()  # Breakpoint
    # ... test code
```

### Interactive Python Shell

```bash
python
```

```python
>>> from todo_app.models.todo import Todo
>>> from datetime import datetime, timezone
>>> todo = Todo(id=1, title="Test", created_at=datetime.now(timezone.utc))
>>> print(todo)
[ ] 1. Test
```

---

## Configuration Files

### pyproject.toml

**Purpose**: Project metadata, dependencies, tool configuration

**Key sections**:
```toml
[project]
name = "todo-app"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = []  # No runtime deps

[project.optional-dependencies]
dev = ["pytest", "pytest-cov", "ruff", "mypy"]

[tool.ruff]
line-length = 100
```

### pytest.ini

**Purpose**: Pytest configuration

**Key settings**:
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -ra --strict-markers
```

### .python-version

**Purpose**: Specifies Python version for pyenv

**Content**:
```
3.13
```

---

## Performance Benchmarking

### Timing Operations

```python
import timeit

# Time a function
time = timeit.timeit(
    lambda: service.add_todo("Test"),
    number=1000
)
print(f"Average time: {time/1000*1000:.2f}ms")
```

**Target**: All operations < 100ms

### Load Testing

```python
# Create 1000 todos and verify performance
for i in range(1000):
    service.add_todo(f"Task {i}")

# Time listing
start = time.time()
todos = service.list_todos()
elapsed = time.time() - start

print(f"Listed {len(todos)} todos in {elapsed*1000:.2f}ms")
```

**Target**: 1000 todos list in < 1 second

---

## Troubleshooting

### Virtual Environment Not Activated

**Symptom**: `pip install` installs to system Python

**Fix**:
```bash
# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### Import Errors

**Symptom**: `ModuleNotFoundError: No module named 'todo_app'`

**Fix**: Install in editable mode:
```bash
pip install -e .
```

### Tests Not Found

**Symptom**: `pytest` finds no tests

**Fix**: Ensure you're in project root:
```bash
pwd  # Should show todoApp directory
pytest tests/
```

### Coverage Too Low

**Symptom**: Coverage < 90%

**Fix**: Find missing coverage:
```bash
pytest --cov=todo_app --cov-report=html
open htmlcov/index.html
```

Red lines = not covered

---

## Additional Resources

### Documentation

- **Spec**: `specs/001-console-todo-app/spec.md` - What we're building
- **Plan**: `specs/001-console-todo-app/plan.md` - How we're building it
- **Data Model**: `specs/001-console-todo-app/data-model.md` - Domain entities
- **Contracts**: `specs/001-console-todo-app/contracts/` - Interface definitions
- **Constitution**: `.specify/memory/constitution.md` - Project principles

### External Links

- [Python 3.13 Docs](https://docs.python.org/3.13/)
- [pytest Documentation](https://docs.pytest.org/)
- [ruff Documentation](https://docs.astral.sh/ruff/)
- [PEP 8 Style Guide](https://peps.python.org/pep-0008/)

---

## Getting Help

### Common Questions

**Q: Can I use external libraries?**
A: No runtime dependencies allowed (stdlib only). Dev dependencies OK.

**Q: What Python version exactly?**
A: 3.13 or higher. Use `.python-version` file.

**Q: How strict is 90% coverage?**
A: Hard requirement for critical paths. Overall target is 90%.

**Q: Do I need type hints?**
A: Recommended but not required for Phase I. Required for Phase II+.

### Contact

- Open issue in GitHub repository
- See `CONTRIBUTING.md` (if exists)
- Check constitution: `.specify/memory/constitution.md`

---

**Status**: Quickstart guide complete.
**Ready**: Development environment setup and workflows documented.
**Next**: Proceed to `/sp.tasks` to generate implementation tasks.
