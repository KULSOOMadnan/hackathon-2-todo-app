"""
CLI Interface for the in-memory todo console application.

This module handles user input/output and provides the menu-driven interface.
"""
from typing import Optional
import uuid
import sys
import os

# Determine the directory of this file and add the parent to sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

# Add parent directory to sys.path if not already there
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from services.todo_service import TodoService


class CLIInterface:
    """
    Command-Line Interface class for interacting with the TodoService.
    """

    def __init__(self, todo_service: TodoService):
        """
        Initialize the CLI Interface with a TodoService instance.

        Args:
            todo_service (TodoService): Service instance to handle business logic
        """
        self.todo_service = todo_service

    def display_menu(self) -> None:
        """
        Display the main menu options to the user.
        """
        print("\n=== Todo Application ===")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Mark Complete")
        print("5. Mark Incomplete")
        print("6. Delete Todo")
        print("7. Exit")
        print("Choose an option (1-7):", end=" ")

    def get_user_input(self) -> str:
        """
        Get user input from the command line.

        Returns:
            str: User input string
        """
        return input().strip()

    def handle_add_todo(self) -> None:
        """
        Handle the Add Todo functionality.
        """
        print("Enter todo title:", end=" ")
        title = input().strip()

        print("Enter todo description (optional, press Enter to skip):", end=" ")
        description = input().strip()
        if not description:
            description = None

        try:
            new_todo = self.todo_service.add_todo(title, description)
            print(f"✓ Todo added successfully with ID: {new_todo.id}")
        except ValueError as e:
            print(f"E400: {str(e)}")

    def handle_view_todos(self) -> None:
        """
        Handle the View Todos functionality.
        """
        todos = self.todo_service.get_all_todos()

        if not todos:
            print("No todos found")
            return

        print("\nYour Todos:")
        for todo in todos:
            status = "✓" if todo.completed else "○"
            print(f"{status} [{todo.id}] {todo.title}")
            if todo.description:
                print(f"    Description: {todo.description}")

    def handle_update_todo(self) -> None:
        """
        Handle the Update Todo functionality.
        """
        # First, list all todos
        todos = self.todo_service.get_all_todos()
        if not todos:
            print("No todos found to update")
            return

        print("\nCurrent Todos:")
        for todo in todos:
            status = "✓" if todo.completed else "○"
            print(f"{status} [{todo.id}] {todo.title}")
            if todo.description:
                print(f"    Description: {todo.description}")

        print("Enter the ID of the todo to update:", end=" ")
        try:
            todo_id = int(input().strip())
        except ValueError:
            print("E400: Invalid ID format. Please enter a number.")
            return

        # Check if todo exists
        existing_todo = self.todo_service.get_todo_by_id(todo_id)
        if not existing_todo:
            print("E404: Todo not found")
            return

        print(f"Selected todo: {existing_todo.title}")
        print(f"Current title: {existing_todo.title}")
        print("Enter new title (or press Enter to keep current):", end=" ")
        new_title = input().strip()
        if not new_title:
            new_title = None

        print(f"Current description: {existing_todo.description or 'None'}")
        print("Enter new description (or press Enter to keep current):", end=" ")
        new_description = input().strip()
        if not new_description:
            new_description = None

        updated_todo = self.todo_service.update_todo(todo_id, new_title, new_description)
        if updated_todo:
            print(f"✓ Todo updated successfully")
        else:
            print("E400: Failed to update todo")

    def handle_mark_complete(self) -> None:
        """
        Handle the Mark Complete functionality.
        """
        print("Enter todo ID to mark complete:", end=" ")
        try:
            todo_id = int(input().strip())
        except ValueError:
            print("E400: Invalid ID format. Please enter a number.")
            return

        updated_todo = self.todo_service.mark_complete(todo_id)
        if updated_todo:
            print(f"✓ Todo marked as complete")
        else:
            print("E404: Todo not found")

    def handle_mark_incomplete(self) -> None:
        """
        Handle the Mark Incomplete functionality.
        """
        print("Enter todo ID to mark incomplete:", end=" ")
        try:
            todo_id = int(input().strip())
        except ValueError:
            print("E400: Invalid ID format. Please enter a number.")
            return

        updated_todo = self.todo_service.mark_incomplete(todo_id)
        if updated_todo:
            print(f"✓ Todo marked as incomplete")
        else:
            print("E404: Todo not found")

    def handle_delete_todo(self) -> None:
        """
        Handle the Delete Todo functionality.
        """
        print("Enter todo ID to delete:", end=" ")
        try:
            todo_id = int(input().strip())
        except ValueError:
            print("E400: Invalid ID format. Please enter a number.")
            return

        success = self.todo_service.delete_todo(todo_id)
        if success:
            print(f"✓ Todo deleted successfully")
        else:
            print("E404: Todo not found")

    def run(self) -> None:
        """
        Main loop for the CLI interface.
        """
        while True:
            self.display_menu()
            choice = self.get_user_input()

            if choice == "1":
                self.handle_add_todo()
            elif choice == "2":
                self.handle_view_todos()
            elif choice == "3":
                self.handle_update_todo()
            elif choice == "4":
                self.handle_mark_complete()
            elif choice == "5":
                self.handle_mark_incomplete()
            elif choice == "6":
                self.handle_delete_todo()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("E400: Invalid option. Please choose 1-7.")