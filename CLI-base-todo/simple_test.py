#!/usr/bin/env python3
"""
Simple test to verify the CLI Todo application components work correctly.
"""

import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import the modules directly
from models.todo import Todo
from services.todo_service import TodoService


def test_todo_creation():
    """Test that a Todo can be created with required attributes."""
    print("Testing Todo creation...")
    todo = Todo(title="Test Todo", description="Test Description")

    assert todo.title == "Test Todo"
    assert todo.description == "Test Description"
    assert todo.completed == False
    assert todo.id is not None
    assert len(todo.id) > 0  # UUID should be generated
    print("PASS: Todo creation test passed")


def test_todo_service_add():
    """Test that TodoService can add todos."""
    print("Testing TodoService add functionality...")
    service = TodoService()

    todo = service.add_todo("Test Todo", "Test Description")

    assert len(service.get_all_todos()) == 1
    assert todo.title == "Test Todo"
    assert todo.description == "Test Description"
    print("PASS: TodoService add test passed")


def test_todo_service_update():
    """Test that TodoService can update todos."""
    print("Testing TodoService update functionality...")
    service = TodoService()

    # Add a todo
    todo = service.add_todo("Original Title", "Original Description")
    original_id = todo.id

    # Update the todo
    updated_todo = service.update_todo(original_id, "Updated Title", "Updated Description")

    assert updated_todo is not None
    assert updated_todo.title == "Updated Title"
    assert updated_todo.description == "Updated Description"
    print("PASS: TodoService update test passed")


def test_todo_service_mark_complete():
    """Test that TodoService can mark todos as complete."""
    print("Testing TodoService mark complete functionality...")
    service = TodoService()

    # Add a todo
    todo = service.add_todo("Test Todo")

    # Mark as complete
    completed_todo = service.mark_complete(todo.id)

    assert completed_todo is not None
    assert completed_todo.completed == True
    print("PASS: TodoService mark complete test passed")


def test_todo_service_delete():
    """Test that TodoService can delete todos."""
    print("Testing TodoService delete functionality...")
    service = TodoService()

    # Add a todo
    todo = service.add_todo("Test Todo")
    todo_id = todo.id

    # Verify it exists
    assert len(service.get_all_todos()) == 1

    # Delete the todo
    success = service.delete_todo(todo_id)

    assert success == True
    assert len(service.get_all_todos()) == 0
    print("PASS: TodoService delete test passed")


def main():
    """Run all tests."""
    print("Running CLI Todo Application tests...\n")

    test_todo_creation()
    test_todo_service_add()
    test_todo_service_update()
    test_todo_service_mark_complete()
    test_todo_service_delete()

    print("\nAll tests passed! SUCCESS")
    print("The CLI Todo Application is working correctly.")


if __name__ == "__main__":
    main()