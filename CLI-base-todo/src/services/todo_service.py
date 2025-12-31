"""
TodoService for the in-memory todo console application.

This module provides business logic for CRUD operations on todos,
including validation and error handling.
"""
from typing import List, Optional
import sys
import os

# Determine the directory of this file and add the parent to sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

# Add parent directory to sys.path if not already there
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from models.todo import Todo


class TodoService:
    """
    Service class for managing todos with in-memory storage.
    """

    def __init__(self):
        """
        Initialize the TodoService with an empty in-memory storage dictionary.
        """
        self.todos = {}
        self.next_id = 1  # Sequential ID counter

    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """
        Add a new todo to the in-memory storage.

        Args:
            title (str): Required title of the todo
            description (Optional[str]): Optional description of the todo

        Returns:
            Todo: The newly created Todo instance

        Raises:
            ValueError: If title is empty or None
        """
        # Validate title is not empty
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        # Create new Todo instance with sequential ID
        new_todo = Todo(id=self.next_id, title=title, description=description, completed=False)

        # Increment next ID for the next todo
        self.next_id += 1

        # Add to in-memory storage
        self.todos[new_todo.id] = new_todo

        return new_todo

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todos from in-memory storage.

        Returns:
            List[Todo]: List of all Todo instances
        """
        return list(self.todos.values())

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a specific todo by its ID.

        Args:
            todo_id (int): Sequential ID of the todo to retrieve

        Returns:
            Optional[Todo]: The Todo instance if found, None otherwise
        """
        return self.todos.get(todo_id)

    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Todo]:
        """
        Update an existing todo's title or description.

        Args:
            todo_id (int): Sequential ID of the todo to update
            title (Optional[str]): New title, if provided
            description (Optional[str]): New description, if provided

        Returns:
            Optional[Todo]: Updated Todo instance if successful, None if todo not found
        """
        # Check if todo exists
        todo = self.todos.get(todo_id)
        if not todo:
            return None

        # Update the todo
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            todo.title = title.strip()

        if description is not None:
            todo.description = description.strip() if description else None

        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id (int): Sequential ID of the todo to delete

        Returns:
            bool: True if todo was deleted, False if todo not found
        """
        # Check if todo exists and remove it
        if todo_id in self.todos:
            del self.todos[todo_id]
            return True
        else:
            return False

    def mark_complete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo as complete.

        Args:
            todo_id (int): Sequential ID of the todo to mark complete

        Returns:
            Optional[Todo]: Updated Todo instance if successful, None if todo not found
        """
        # Check if todo exists
        todo = self.todos.get(todo_id)
        if todo:
            todo.completed = True
            return todo
        else:
            return None

    def mark_incomplete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo as incomplete.

        Args:
            todo_id (int): Sequential ID of the todo to mark incomplete

        Returns:
            Optional[Todo]: Updated Todo instance if successful, None if todo not found
        """
        # Check if todo exists
        todo = self.todos.get(todo_id)
        if todo:
            todo.completed = False
            return todo
        else:
            return None