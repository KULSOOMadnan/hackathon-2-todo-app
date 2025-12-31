import sys
import os
# Add the src directory to the path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from models.todo import Todo
from services.todo_service import TodoService


def test_todo_creation():
    """Test that a Todo can be created with required attributes."""
    todo = Todo(title="Test Todo", description="Test Description")

    assert todo.title == "Test Todo"
    assert todo.description == "Test Description"
    assert todo.completed == False
    assert todo.id is not None
    assert len(todo.id) > 0  # UUID should be generated


def test_todo_service_add():
    """Test that TodoService can add todos."""
    service = TodoService()

    todo = service.add_todo("Test Todo", "Test Description")

    assert len(service.get_all_todos()) == 1
    assert todo.title == "Test Todo"
    assert todo.description == "Test Description"


def test_todo_service_update():
    """Test that TodoService can update todos."""
    service = TodoService()

    # Add a todo
    todo = service.add_todo("Original Title", "Original Description")
    original_id = todo.id

    # Update the todo
    updated_todo = service.update_todo(original_id, "Updated Title", "Updated Description")

    assert updated_todo is not None
    assert updated_todo.title == "Updated Title"
    assert updated_todo.description == "Updated Description"


def test_todo_service_mark_complete():
    """Test that TodoService can mark todos as complete."""
    service = TodoService()

    # Add a todo
    todo = service.add_todo("Test Todo")

    # Mark as complete
    completed_todo = service.mark_complete(todo.id)

    assert completed_todo is not None
    assert completed_todo.completed == True


def test_todo_service_delete():
    """Test that TodoService can delete todos."""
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


if __name__ == "__main__":
    # Run the tests
    test_todo_creation()
    test_todo_service_add()
    test_todo_service_update()
    test_todo_service_mark_complete()
    test_todo_service_delete()
    print("All tests passed!")