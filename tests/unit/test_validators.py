"""Unit tests for todo validators."""

import pytest
from todo_app.exceptions import ValidationError
from todo_app.validators.todo_validator import validate_title, validate_id


class TestValidateTitle:
    """Tests for title validation."""

    def test_valid_title(self):
        """Valid title should not raise an error."""
        validate_title("Buy groceries")
        validate_title("a")  # Single character
        validate_title("a" * 500)  # Max length

    def test_empty_title(self):
        """Empty title should raise ValidationError."""
        with pytest.raises(ValidationError, match="Title cannot be empty"):
            validate_title("")

    def test_whitespace_only_title(self):
        """Whitespace-only title should raise ValidationError."""
        with pytest.raises(ValidationError, match="Title cannot be whitespace-only"):
            validate_title("   ")
        with pytest.raises(ValidationError, match="Title cannot be whitespace-only"):
            validate_title("\t\n")

    def test_title_too_long(self):
        """Title exceeding 500 chars should raise ValidationError."""
        long_title = "a" * 501
        with pytest.raises(ValidationError, match="Title too long"):
            validate_title(long_title)

    def test_unicode_support(self):
        """Titles with unicode characters should be valid."""
        validate_title("Buy groceries 🛒")
        validate_title("日本語のタスク")
        validate_title("Tâche en français")

    def test_special_characters(self):
        """Titles with special characters should be valid."""
        validate_title("Review PR #123")
        validate_title('Fix "login bug"')
        validate_title("Task with\nnewline")  # Newlines allowed


class TestValidateId:
    """Tests for ID validation."""

    def test_valid_id(self):
        """Valid positive integer IDs should not raise an error."""
        validate_id(1)
        validate_id(100)
        validate_id(999999)

    def test_negative_id(self):
        """Negative ID should raise ValidationError."""
        with pytest.raises(ValidationError, match="ID must be positive"):
            validate_id(-1)
        with pytest.raises(ValidationError, match="ID must be positive"):
            validate_id(-999)

    def test_zero_id(self):
        """Zero ID should raise ValidationError."""
        with pytest.raises(ValidationError, match="ID must be positive"):
            validate_id(0)

    def test_non_integer_id(self):
        """Non-integer ID should raise ValidationError."""
        with pytest.raises(ValidationError, match="ID must be an integer"):
            validate_id("5")
        with pytest.raises(ValidationError, match="ID must be an integer"):
            validate_id(3.14)
        with pytest.raises(ValidationError, match="ID must be an integer"):
            validate_id(None)


# Parametrized tests for edge cases
@pytest.mark.parametrize("title,expected_error", [
    ("", "Title cannot be empty"),
    ("   ", "Title cannot be whitespace-only"),
    ("\t\n  ", "Title cannot be whitespace-only"),
    ("a" * 501, "Title too long"),
    ("a" * 1000, "Title too long"),
])
def test_title_validation_edge_cases(title, expected_error):
    """Test various invalid title edge cases."""
    with pytest.raises(ValidationError, match=expected_error):
        validate_title(title)


@pytest.mark.parametrize("todo_id,expected_error", [
    (0, "ID must be positive"),
    (-1, "ID must be positive"),
    (-999, "ID must be positive"),
    ("abc", "ID must be an integer"),
    (3.14, "ID must be an integer"),
    (None, "ID must be an integer"),
])
def test_id_validation_edge_cases(todo_id, expected_error):
    """Test various invalid ID edge cases."""
    with pytest.raises(ValidationError, match=expected_error):
        validate_id(todo_id)
