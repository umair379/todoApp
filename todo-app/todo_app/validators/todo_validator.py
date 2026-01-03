"""Validation functions for todo inputs."""

from todo_app.exceptions import ValidationError


def validate_title(title: str) -> None:
    """
    Validates todo title against constraints.

    Args:
        title: The title string to validate

    Raises:
        ValidationError: If title violates any constraint
    """
    if not title:
        raise ValidationError("Title cannot be empty")

    if not title.strip():
        raise ValidationError("Title cannot be whitespace-only")

    if len(title) > 500:
        raise ValidationError(f"Title too long (max 500 chars): got {len(title)}")


def validate_id(todo_id: int) -> None:
    """
    Validates todo ID format.

    Args:
        todo_id: The ID to validate

    Raises:
        ValidationError: If ID is not a positive integer
    """
    if not isinstance(todo_id, int):
        raise ValidationError(f"ID must be an integer: got {type(todo_id).__name__}")

    if todo_id < 1:
        raise ValidationError(f"ID must be positive: got {todo_id}")
