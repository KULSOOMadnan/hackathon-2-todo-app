"""
Error handling utilities for the Todo CLI application.

This module defines error codes and standardized error message formats.
"""


class TodoError(Exception):
    """
    Base exception class for Todo application errors.
    """
    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


class TodoNotFoundError(TodoError):
    """
    Exception raised when a requested todo is not found.
    """
    def __init__(self, todo_id: str):
        super().__init__("E404", f"Todo with ID {todo_id} not found")


class InvalidInputError(TodoError):
    """
    Exception raised when invalid input is provided.
    """
    def __init__(self, message: str):
        super().__init__("E400", message)


class ValidationError(TodoError):
    """
    Exception raised when validation fails.
    """
    def __init__(self, message: str):
        super().__init__("E422", message)


def format_error_message(code: str, message: str) -> str:
    """
    Format an error message with the standard error code format.

    Args:
        code (str): Error code (e.g., "E404", "E400", "E422")
        message (str): Error message description

    Returns:
        str: Formatted error message in the format "CODE: message"
    """
    return f"{code}: {message}"