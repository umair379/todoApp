"""Custom exceptions for the todo application."""


class ValidationError(Exception):
    """
    Raised when input validation fails.

    Examples:
        - Empty or whitespace-only title
        - Title exceeds 500 characters
        - Invalid todo ID (negative, zero, non-integer)
    """
    pass


class TodoNotFoundError(Exception):
    """
    Raised when todo ID doesn't exist in storage.

    Examples:
        - get_todo(999) when max ID is 10
        - delete_todo(5) after todo 5 was already deleted
    """
    pass


class CommandError(Exception):
    """
    Raised for invalid command syntax or unexpected arguments.

    Examples:
        - Missing required arguments
        - Invalid command format
    """
    pass
