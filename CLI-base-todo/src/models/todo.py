"""
Todo model for the in-memory todo console application.

This module defines the Todo data model with sequential ID, title, description, and completion status.
"""
from typing import Optional


class Todo:
    """
    Represents a single todo item with a unique identifier and properties.
    """

    def __init__(self, id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a new Todo instance.

        Args:
            id (int): Sequential ID of the todo
            title (str): Required title of the todo
            description (Optional[str]): Optional description of the todo
            completed (bool): Completion status, defaults to False
        """
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        self.id: int = id  # Sequential ID
        self.title: str = title.strip()
        self.description: Optional[str] = description.strip() if description else None
        self.completed: bool = completed

    def __str__(self) -> str:
        """
        String representation of the Todo for display purposes.

        Returns:
            str: Formatted string showing ID, title, and completion status
        """
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id[:8]}...: {self.title}"

    def __repr__(self) -> str:
        """
        Developer-friendly representation of the Todo.

        Returns:
            str: Detailed representation of the Todo instance
        """
        return f"Todo(id='{self.id}', title='{self.title}', completed={self.completed}, description='{self.description}')"

    def to_dict(self) -> dict:
        """
        Convert the Todo to a dictionary representation.

        Returns:
            dict: Dictionary containing all Todo properties
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """
        Update the Todo's title and/or description.

        Args:
            title (Optional[str]): New title, if provided
            description (Optional[str]): New description, if provided
        """
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            self.title = title.strip()

        if description is not None:
            self.description = description.strip() if description else None