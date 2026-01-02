"""Todo domain model."""

from dataclasses import dataclass, field
from datetime import datetime, timezone

from todo_app.validators.todo_validator import validate_id, validate_title


@dataclass
class Todo:
    """
    Represents a single todo item.

    Attributes:
        id: Unique positive integer identifier (conceptually immutable)
        title: Todo description (max 500 chars, non-empty)
        completed: Whether todo is marked complete (mutable)
        created_at: UTC timestamp when todo was created (conceptually immutable)
    """

    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        """Validate id and title after initialization."""
        validate_id(self.id)
        validate_title(self.title)

    def __str__(self) -> str:
        """Return user-friendly string representation."""
        status = "✓" if self.completed else " "
        return f"[{status}] {self.id}. {self.title}"

    def __repr__(self) -> str:
        """Return developer-friendly representation."""
        return (
            f"Todo(id={self.id}, title={self.title!r}, "
            f"completed={self.completed}, created_at={self.created_at.isoformat()})"
        )
