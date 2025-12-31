#!/usr/bin/env python3
import sys
import os

print("Current working directory:", os.getcwd())
print("Python path:", sys.path)

# Add the src directory to the Python path to allow imports
src_dir = os.path.join(os.getcwd(), 'src')
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

print("Python path after adding src:", sys.path)

try:
    from services.todo_service import TodoService
    print("Successfully imported TodoService")
except ImportError as e:
    print(f"Failed to import TodoService: {e}")

try:
    from interfaces.cli_interface import CLIInterface
    print("Successfully imported CLIInterface")
except ImportError as e:
    print(f"Failed to import CLIInterface: {e}")