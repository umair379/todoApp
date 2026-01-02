"""Business logic for todo operations."""

from typing import List
from todo_app.models.todo import Todo
from todo_app.storage.in_memory_store import InMemoryStore


class TodoService:
    """
    Business logic layer for todo operations.

    Orchestrates interaction between domain models and storage,
    enforcing business rules and validation.
    """

    def __init__(self, store: InMemoryStore):
        """
        Initialize service with storage backend.

        Args:
            store: The storage implementation to use
        """
        self._store = store

    def add_todo(self, title: str) -> int:
        """
        Create a new todo.

        Args:
            title: The todo description

        Returns:
            ID of the created todo

        Raises:
            ValidationError: If title is invalid
        """
        todo_id = self._store.get_next_id()
        todo = Todo(id=todo_id, title=title)
        self._store.save(todo)
        return todo_id

    def list_todos(self) -> List[Todo]:
        """
        Get all todos in chronological order.

        Returns:
            List of all todos
        """
        return self._store.find_all()

    def get_todo(self, todo_id: int) -> Todo:
        """
        Get a specific todo by ID.

        Args:
            todo_id: The ID to look up

        Returns:
            The todo with the given ID

        Raises:
            TodoNotFoundError: If no todo with that ID exists
        """
        return self._store.find_by_id(todo_id)

    def mark_complete(self, todo_id: int) -> None:
        """
        Mark a todo as completed.

        Args:
            todo_id: The ID of the todo to mark complete

        Raises:
            TodoNotFoundError: If no todo with that ID exists
        """
        todo = self._store.find_by_id(todo_id)
        todo.completed = True
        self._store.save(todo)

    def update_todo_title(self, todo_id: int, new_title: str) -> None:
        """
        Update a todo's title.

        Args:
            todo_id: The ID of the todo to update
            new_title: The new title

        Raises:
            TodoNotFoundError: If no todo with that ID exists
            ValidationError: If new title is invalid
        """
        todo = self._store.find_by_id(todo_id)
        # Create new Todo to trigger validation
        updated_todo = Todo(
            id=todo.id,
            title=new_title,
            completed=todo.completed,
            created_at=todo.created_at
        )
        self._store.save(updated_todo)

    def delete_todo(self, todo_id: int) -> None:
        """
        Delete a todo.

        Args:
            todo_id: The ID of the todo to delete

        Raises:
            TodoNotFoundError: If no todo with that ID exists
        """
        self._store.delete(todo_id)
