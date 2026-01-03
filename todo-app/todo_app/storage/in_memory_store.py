"""In-memory storage implementation for todos."""

from typing import List
from todo_app.models.todo import Todo
from todo_app.exceptions import TodoNotFoundError


class InMemoryStore:
    """
    In-memory storage using hybrid list+dict structure.

    Uses a list for chronological ordering and a dict for O(1) ID lookups.
    The two structures are kept in sync on all operations.
    """

    def __init__(self):
        """Initialize empty storage."""
        self._todos_list: List[Todo] = []  # Chronological order
        self._todos_dict: dict[int, Todo] = {}  # Fast ID lookup

    def save(self, todo: Todo) -> None:
        """
        Save a todo (insert new or update existing).

        Args:
            todo: The todo to save

        Updates both list and dict. If todo ID exists, updates in place
        to preserve chronological order.
        """
        if todo.id in self._todos_dict:
            # Update existing todo in both structures
            # Find and update in list to preserve order
            for i, existing in enumerate(self._todos_list):
                if existing.id == todo.id:
                    self._todos_list[i] = todo
                    break
            self._todos_dict[todo.id] = todo
        else:
            # New todo - append to both structures
            self._todos_list.append(todo)
            self._todos_dict[todo.id] = todo

    def find_by_id(self, todo_id: int) -> Todo:
        """
        Find a todo by its ID.

        Args:
            todo_id: The ID to search for

        Returns:
            The todo with the given ID

        Raises:
            TodoNotFoundError: If no todo with that ID exists
        """
        todo = self._todos_dict.get(todo_id)
        if todo is None:
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")
        return todo

    def find_all(self) -> List[Todo]:
        """
        Get all todos in chronological order.

        Returns:
            List of all todos, ordered by insertion time
        """
        return self._todos_list.copy()

    def delete(self, todo_id: int) -> None:
        """
        Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Raises:
            TodoNotFoundError: If no todo with that ID exists
        """
        if todo_id not in self._todos_dict:
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")

        # Remove from both structures
        del self._todos_dict[todo_id]
        self._todos_list = [t for t in self._todos_list if t.id != todo_id]

    def get_next_id(self) -> int:
        """
        Get the next available ID.

        Returns:
            Next ID (1 for empty store, max ID + 1 otherwise)
        """
        if not self._todos_dict:
            return 1
        return max(self._todos_dict.keys()) + 1
