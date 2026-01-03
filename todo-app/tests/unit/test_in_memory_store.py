"""Unit tests for InMemoryStore."""

import pytest
from datetime import datetime, timezone
from todo_app.storage.in_memory_store import InMemoryStore
from todo_app.models.todo import Todo
from todo_app.exceptions import TodoNotFoundError


class TestInMemoryStoreInitialization:
    """Tests for InMemoryStore initialization."""

    def test_initialize_empty_store(self):
        """Store should initialize empty."""
        store = InMemoryStore()
        assert store.find_all() == []

    def test_get_next_id_starts_at_one(self):
        """First ID should be 1."""
        store = InMemoryStore()
        assert store.get_next_id() == 1


class TestSaveTodo:
    """Tests for saving todos."""

    def test_save_new_todo(self):
        """Saving new todo should add it to store."""
        store = InMemoryStore()
        todo = Todo(id=1, title="Buy groceries")

        store.save(todo)

        assert store.find_by_id(1) == todo
        assert len(store.find_all()) == 1

    def test_save_updates_existing_todo(self):
        """Saving todo with existing ID should update it."""
        store = InMemoryStore()
        original = Todo(id=1, title="Original")
        store.save(original)

        updated = Todo(id=1, title="Updated", completed=True, created_at=original.created_at)
        store.save(updated)

        assert store.find_by_id(1).title == "Updated"
        assert store.find_by_id(1).completed == True
        assert len(store.find_all()) == 1  # Should not duplicate

    def test_save_multiple_todos(self):
        """Can save multiple different todos."""
        store = InMemoryStore()
        todo1 = Todo(id=1, title="First")
        todo2 = Todo(id=2, title="Second")
        todo3 = Todo(id=3, title="Third")

        store.save(todo1)
        store.save(todo2)
        store.save(todo3)

        assert len(store.find_all()) == 3


class TestFindById:
    """Tests for finding todo by ID."""

    def test_find_existing_todo(self):
        """Finding existing todo should return it."""
        store = InMemoryStore()
        todo = Todo(id=1, title="Task")
        store.save(todo)

        found = store.find_by_id(1)
        assert found == todo

    def test_find_nonexistent_todo_raises_error(self):
        """Finding nonexistent todo should raise TodoNotFoundError."""
        store = InMemoryStore()

        with pytest.raises(TodoNotFoundError, match="Todo with ID 999 not found"):
            store.find_by_id(999)

    def test_find_after_delete_raises_error(self):
        """Finding deleted todo should raise TodoNotFoundError."""
        store = InMemoryStore()
        todo = Todo(id=1, title="Task")
        store.save(todo)
        store.delete(1)

        with pytest.raises(TodoNotFoundError):
            store.find_by_id(1)


class TestFindAll:
    """Tests for finding all todos."""

    def test_find_all_empty_store(self):
        """Empty store should return empty list."""
        store = InMemoryStore()
        assert store.find_all() == []

    def test_find_all_returns_chronological_order(self):
        """Todos should be returned in insertion order (chronological)."""
        store = InMemoryStore()
        todo1 = Todo(id=1, title="First")
        todo2 = Todo(id=2, title="Second")
        todo3 = Todo(id=3, title="Third")

        store.save(todo1)
        store.save(todo2)
        store.save(todo3)

        todos = store.find_all()
        assert todos == [todo1, todo2, todo3]

    def test_find_all_after_update_preserves_order(self):
        """Updating a todo should preserve chronological order."""
        store = InMemoryStore()
        todo1 = Todo(id=1, title="First")
        todo2 = Todo(id=2, title="Second")
        store.save(todo1)
        store.save(todo2)

        # Update first todo
        updated1 = Todo(id=1, title="Updated First", created_at=todo1.created_at)
        store.save(updated1)

        todos = store.find_all()
        assert len(todos) == 2
        assert todos[0].title == "Updated First"
        assert todos[1].title == "Second"

    def test_find_all_returns_copy(self):
        """find_all should return a new list (not internal reference)."""
        store = InMemoryStore()
        todo = Todo(id=1, title="Task")
        store.save(todo)

        todos1 = store.find_all()
        todos2 = store.find_all()

        assert todos1 == todos2
        assert todos1 is not todos2  # Different list objects


class TestDeleteTodo:
    """Tests for deleting todos."""

    def test_delete_existing_todo(self):
        """Deleting existing todo should remove it."""
        store = InMemoryStore()
        todo = Todo(id=1, title="Task")
        store.save(todo)

        store.delete(1)

        assert len(store.find_all()) == 0
        with pytest.raises(TodoNotFoundError):
            store.find_by_id(1)

    def test_delete_nonexistent_todo_raises_error(self):
        """Deleting nonexistent todo should raise TodoNotFoundError."""
        store = InMemoryStore()

        with pytest.raises(TodoNotFoundError, match="Todo with ID 999 not found"):
            store.delete(999)

    def test_delete_preserves_other_todos(self):
        """Deleting one todo should not affect others."""
        store = InMemoryStore()
        todo1 = Todo(id=1, title="First")
        todo2 = Todo(id=2, title="Second")
        todo3 = Todo(id=3, title="Third")

        store.save(todo1)
        store.save(todo2)
        store.save(todo3)

        store.delete(2)

        todos = store.find_all()
        assert len(todos) == 2
        assert todos[0] == todo1
        assert todos[1] == todo3


class TestGetNextId:
    """Tests for ID generation."""

    def test_get_next_id_increments(self):
        """get_next_id should increment after each save."""
        store = InMemoryStore()

        id1 = store.get_next_id()
        store.save(Todo(id=id1, title="First"))

        id2 = store.get_next_id()
        store.save(Todo(id=id2, title="Second"))

        id3 = store.get_next_id()

        assert id1 == 1
        assert id2 == 2
        assert id3 == 3

    def test_get_next_id_after_delete(self):
        """get_next_id should continue incrementing after delete."""
        store = InMemoryStore()

        store.save(Todo(id=1, title="First"))
        store.save(Todo(id=2, title="Second"))
        store.delete(1)

        next_id = store.get_next_id()
        assert next_id == 3  # Should not reuse deleted ID

    def test_get_next_id_handles_gaps(self):
        """get_next_id should handle non-sequential IDs."""
        store = InMemoryStore()

        store.save(Todo(id=1, title="First"))
        store.save(Todo(id=5, title="Fifth"))  # Gap in IDs

        next_id = store.get_next_id()
        assert next_id == 6  # Should be max + 1


class TestHybridStorageConsistency:
    """Tests for hybrid list+dict storage consistency."""

    def test_list_and_dict_stay_in_sync(self):
        """List and dict should always contain same todos."""
        store = InMemoryStore()
        todo1 = Todo(id=1, title="First")
        todo2 = Todo(id=2, title="Second")

        store.save(todo1)
        store.save(todo2)

        # Verify both structures contain same todos
        all_todos = store.find_all()
        assert len(all_todos) == 2

        for todo in all_todos:
            assert store.find_by_id(todo.id) == todo

    def test_update_syncs_both_structures(self):
        """Updating todo should update both list and dict."""
        store = InMemoryStore()
        original = Todo(id=1, title="Original")
        store.save(original)

        updated = Todo(id=1, title="Updated", created_at=original.created_at)
        store.save(updated)

        # Verify both structures show updated version
        assert store.find_by_id(1).title == "Updated"
        assert store.find_all()[0].title == "Updated"

    def test_delete_syncs_both_structures(self):
        """Deleting todo should remove from both list and dict."""
        store = InMemoryStore()
        store.save(Todo(id=1, title="First"))
        store.save(Todo(id=2, title="Second"))

        store.delete(1)

        # Verify removed from both structures
        assert len(store.find_all()) == 1
        with pytest.raises(TodoNotFoundError):
            store.find_by_id(1)
