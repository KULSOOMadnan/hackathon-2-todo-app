#!/usr/bin/env python3
"""
Main entry point for the Todo In-Memory Python Console Application.

This module initializes the application components and starts the main interaction loop.
"""
import sys
import os

# Add the parent directory to the Python path to allow imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Import using absolute paths since relative imports don't work when running as module
from .services.todo_service import TodoService
from .interfaces.cli_interface import CLIInterface


def main():
    """
    Main function to start the Todo Application.
    """
    print("Welcome to the Todo Application!")
    print("This is a simple console-based todo manager with in-memory storage.")

    # Initialize the TodoService (in-memory storage)
    todo_service = TodoService()

    # Initialize the CLI Interface with the TodoService
    cli_interface = CLIInterface(todo_service)

    # Start the main application loop
    cli_interface.run()


if __name__ == "__main__":
    main()