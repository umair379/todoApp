"""Unit tests for TodoService."""

import pytest
from datetime import datetime, timezone
from todo_app.services.todo_service import TodoService
from todo_app.storage.in_memory_store import InMemoryStore
from todo_app.models.todo import Todo
from todo_app.exceptions import ValidationError, TodoNotFoundError


class TestAddTodo:
    """Tests for adding todos."""

    def test_add_valid_todo(self):
        """Adding valid todo should succeed."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("Buy groceries")

        assert todo_id == 1
        todos = service.list_todos()
        assert len(todos) == 1
        assert todos[0].title == "Buy groceries"
        assert todos[0].completed == False

    def test_add_todo_auto_generates_id(self):
        """IDs should auto-increment."""
        store = InMemoryStore()
        service = TodoService(store)

        id1 = service.add_todo("First task")
        id2 = service.add_todo("Second task")
        id3 = service.add_todo("Third task")

        assert id1 == 1
        assert id2 == 2
        assert id3 == 3

    def test_add_todo_with_invalid_title_raises_error(self):
        """Adding todo with invalid title should raise ValidationError."""
        store = InMemoryStore()
        service = TodoService(store)

        with pytest.raises(ValidationError, match="Title cannot be empty"):
            service.add_todo("")

        with pytest.raises(ValidationError, match="Title cannot be whitespace-only"):
            service.add_todo("   ")

        with pytest.raises(ValidationError, match="Title too long"):
            service.add_todo("a" * 501)

    def test_add_todo_with_unicode(self):
        """Should support unicode titles."""
        store = InMemoryStore()
        service = TodoService(store)

        service.add_todo("Buy groceries 🛒")
        service.add_todo("日本語タスク")

        todos = service.list_todos()
        assert todos[0].title == "Buy groceries 🛒"
        assert todos[1].title == "日本語タスク"


class TestListTodos:
    """Tests for listing todos."""

    def test_list_empty_todos(self):
        """Empty service should return empty list."""
        store = InMemoryStore()
        service = TodoService(store)

        assert service.list_todos() == []

    def test_list_todos_returns_chronological_order(self):
        """Todos should be returned in chronological order."""
        store = InMemoryStore()
        service = TodoService(store)

        service.add_todo("First")
        service.add_todo("Second")
        service.add_todo("Third")

        todos = service.list_todos()
        assert len(todos) == 3
        assert todos[0].title == "First"
        assert todos[1].title == "Second"
        assert todos[2].title == "Third"

    def test_list_todos_shows_both_complete_and_incomplete(self):
        """Should show all todos regardless of completion status."""
        store = InMemoryStore()
        service = TodoService(store)

        id1 = service.add_todo("Task 1")
        service.add_todo("Task 2")

        service.mark_complete(id1)

        todos = service.list_todos()
        assert len(todos) == 2
        assert todos[0].completed == True
        assert todos[1].completed == False


class TestGetTodo:
    """Tests for getting individual todo."""

    def test_get_existing_todo(self):
        """Getting existing todo should return it."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("My task")
        todo = service.get_todo(todo_id)

        assert todo.id == todo_id
        assert todo.title == "My task"

    def test_get_nonexistent_todo_raises_error(self):
        """Getting nonexistent todo should raise TodoNotFoundError."""
        store = InMemoryStore()
        service = TodoService(store)

        with pytest.raises(TodoNotFoundError, match="Todo with ID 999 not found"):
            service.get_todo(999)


class TestMarkComplete:
    """Tests for marking todos complete."""

    def test_mark_incomplete_todo_complete(self):
        """Marking incomplete todo should set completed to True."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("Task")
        service.mark_complete(todo_id)

        todo = service.get_todo(todo_id)
        assert todo.completed == True

    def test_mark_already_complete_todo(self):
        """Marking already complete todo should remain complete."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("Task")
        service.mark_complete(todo_id)
        service.mark_complete(todo_id)  # Mark again

        todo = service.get_todo(todo_id)
        assert todo.completed == True

    def test_mark_nonexistent_todo_raises_error(self):
        """Marking nonexistent todo should raise TodoNotFoundError."""
        store = InMemoryStore()
        service = TodoService(store)

        with pytest.raises(TodoNotFoundError, match="Todo with ID 999 not found"):
            service.mark_complete(999)

    def test_mark_complete_preserves_other_fields(self):
        """Marking complete should only change completed field."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("Original title")
        original_todo = service.get_todo(todo_id)

        service.mark_complete(todo_id)
        updated_todo = service.get_todo(todo_id)

        assert updated_todo.id == original_todo.id
        assert updated_todo.title == original_todo.title
        assert updated_todo.created_at == original_todo.created_at
        assert updated_todo.completed == True


class TestUpdateTitle:
    """Tests for updating todo titles."""

    def test_update_title_with_valid_input(self):
        """Updating with valid title should succeed."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("Original")
        service.update_todo_title(todo_id, "Updated")

        todo = service.get_todo(todo_id)
        assert todo.title == "Updated"

    def test_update_title_with_invalid_input_raises_error(self):
        """Updating with invalid title should raise ValidationError."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("Original")

        with pytest.raises(ValidationError, match="Title cannot be empty"):
            service.update_todo_title(todo_id, "")

        with pytest.raises(ValidationError, match="Title too long"):
            service.update_todo_title(todo_id, "a" * 501)

    def test_update_nonexistent_todo_raises_error(self):
        """Updating nonexistent todo should raise TodoNotFoundError."""
        store = InMemoryStore()
        service = TodoService(store)

        with pytest.raises(TodoNotFoundError, match="Todo with ID 999 not found"):
            service.update_todo_title(999, "New title")

    def test_update_preserves_other_fields(self):
        """Updating title should only change title field."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("Original")
        service.mark_complete(todo_id)
        original_todo = service.get_todo(todo_id)

        service.update_todo_title(todo_id, "Updated")
        updated_todo = service.get_todo(todo_id)

        assert updated_todo.id == original_todo.id
        assert updated_todo.completed == original_todo.completed
        assert updated_todo.created_at == original_todo.created_at
        assert updated_todo.title == "Updated"


class TestDeleteTodo:
    """Tests for deleting todos."""

    def test_delete_existing_todo(self):
        """Deleting existing todo should remove it."""
        store = InMemoryStore()
        service = TodoService(store)

        todo_id = service.add_todo("Task")
        service.delete_todo(todo_id)

        assert len(service.list_todos()) == 0
        with pytest.raises(TodoNotFoundError):
            service.get_todo(todo_id)

    def test_delete_nonexistent_todo_raises_error(self):
        """Deleting nonexistent todo should raise TodoNotFoundError."""
        store = InMemoryStore()
        service = TodoService(store)

        with pytest.raises(TodoNotFoundError, match="Todo with ID 999 not found"):
            service.delete_todo(999)

    def test_delete_preserves_other_todos(self):
        """Deleting one todo should not affect others."""
        store = InMemoryStore()
        service = TodoService(store)

        id1 = service.add_todo("First")
        id2 = service.add_todo("Second")
        id3 = service.add_todo("Third")

        service.delete_todo(id2)

        todos = service.list_todos()
        assert len(todos) == 2
        assert todos[0].id == id1
        assert todos[1].id == id3


class TestServiceIntegration:
    """Integration tests for TodoService."""

    def test_complete_workflow(self):
        """Test a realistic workflow: add, list, update, mark complete, delete."""
        store = InMemoryStore()
        service = TodoService(store)

        # Add some todos
        id1 = service.add_todo("Buy groceries")
        id2 = service.add_todo("Write code")
        id3 = service.add_todo("Review PR")

        # List all todos
        todos = service.list_todos()
        assert len(todos) == 3

        # Update a title
        service.update_todo_title(id2, "Write tests")
        assert service.get_todo(id2).title == "Write tests"

        # Mark one complete
        service.mark_complete(id1)
        assert service.get_todo(id1).completed == True

        # Delete one
        service.delete_todo(id3)
        todos = service.list_todos()
        assert len(todos) == 2

        # Verify remaining todos
        assert todos[0].title == "Buy groceries"
        assert todos[0].completed == True
        assert todos[1].title == "Write tests"
        assert todos[1].completed == False
