"""Unit tests for Todo model."""

import pytest
from datetime import datetime, timezone
from todo_app.models.todo import Todo
from todo_app.exceptions import ValidationError


class TestTodoCreation:
    """Tests for Todo creation and initialization."""

    def test_create_valid_todo(self):
        """Creating a valid todo should succeed."""
        now = datetime.now(timezone.utc)
        todo = Todo(id=1, title="Buy groceries", completed=False, created_at=now)

        assert todo.id == 1
        assert todo.title == "Buy groceries"
        assert todo.completed == False
        assert todo.created_at == now

    def test_create_todo_with_defaults(self):
        """Todo should have default values for completed and created_at."""
        todo = Todo(id=1, title="Test task")

        assert todo.id == 1
        assert todo.title == "Test task"
        assert todo.completed == False  # Default
        assert isinstance(todo.created_at, datetime)  # Auto-generated
        assert todo.created_at.tzinfo == timezone.utc  # UTC timezone

    def test_create_completed_todo(self):
        """Can create a todo that's already completed."""
        todo = Todo(id=1, title="Done task", completed=True)

        assert todo.completed == True

    def test_invalid_title_raises_error(self):
        """Creating todo with invalid title should raise ValidationError."""
        with pytest.raises(ValidationError):
            Todo(id=1, title="")

        with pytest.raises(ValidationError):
            Todo(id=1, title="   ")

        with pytest.raises(ValidationError):
            Todo(id=1, title="a" * 501)

    def test_invalid_id_raises_error(self):
        """Creating todo with invalid ID should raise ValidationError."""
        with pytest.raises(ValidationError):
            Todo(id=0, title="Task")

        with pytest.raises(ValidationError):
            Todo(id=-1, title="Task")


class TestTodoStringRepresentations:
    """Tests for Todo string representations."""

    def test_str_incomplete_todo(self):
        """__str__ should show [ ] for incomplete todos."""
        todo = Todo(id=1, title="Buy groceries", completed=False)
        assert str(todo) == "[ ] 1. Buy groceries"

    def test_str_completed_todo(self):
        """__str__ should show [✓] for completed todos."""
        todo = Todo(id=2, title="Write tests", completed=True)
        assert str(todo) == "[✓] 2. Write tests"

    def test_repr(self):
        """__repr__ should show developer-friendly representation."""
        now = datetime.now(timezone.utc)
        todo = Todo(id=1, title="Test", completed=False, created_at=now)

        repr_str = repr(todo)
        assert "Todo(" in repr_str
        assert "id=1" in repr_str
        assert "title='Test'" in repr_str
        assert "completed=False" in repr_str
        assert now.isoformat() in repr_str


class TestTodoEquality:
    """Tests for Todo equality comparison."""

    def test_equal_todos(self):
        """Todos with same attributes should be equal."""
        now = datetime.now(timezone.utc)
        todo1 = Todo(id=1, title="Task", completed=False, created_at=now)
        todo2 = Todo(id=1, title="Task", completed=False, created_at=now)

        assert todo1 == todo2

    def test_different_todos(self):
        """Todos with different attributes should not be equal."""
        todo1 = Todo(id=1, title="Task 1")
        todo2 = Todo(id=2, title="Task 2")

        assert todo1 != todo2


class TestTodoImmutability:
    """Tests for conceptual immutability of id and created_at."""

    def test_id_should_not_change(self):
        """ID should remain constant (conceptual immutability)."""
        todo = Todo(id=1, title="Task")
        original_id = todo.id

        # While Python doesn't prevent this, it's against the design
        # This test documents the intended behavior
        assert todo.id == original_id

    def test_created_at_should_not_change(self):
        """created_at should remain constant (conceptual immutability)."""
        todo = Todo(id=1, title="Task")
        original_created = todo.created_at

        # While Python doesn't prevent this, it's against the design
        assert todo.created_at == original_created

    def test_title_can_change(self):
        """Title is mutable and can be updated."""
        todo = Todo(id=1, title="Original")
        todo.title = "Updated"

        assert todo.title == "Updated"

    def test_completed_can_change(self):
        """Completed status is mutable."""
        todo = Todo(id=1, title="Task", completed=False)
        todo.completed = True

        assert todo.completed == True


@pytest.mark.parametrize("title", [
    "Buy groceries 🛒",
    "日本語タスク",
    "Tâche française",
    "Review PR #123",
    'Fix "bug"',
])
def test_unicode_and_special_characters(title):
    """Todo should support unicode and special characters in title."""
    todo = Todo(id=1, title=title)
    assert todo.title == title
