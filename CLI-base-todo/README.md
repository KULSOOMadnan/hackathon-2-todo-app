# CLI Todo Application

A simple in-memory CLI todo application built with Python. This application provides basic todo management functionality through a menu-driven interface.

## Features

- **Add Todo**: Create new todo items with titles and optional descriptions
- **View Todos**: Display all todos with their completion status
- **Update Todo**: Modify existing todo titles and descriptions (lists all todos first for selection)
- **Mark Complete/Incomplete**: Update the completion status of todos
- **Delete Todo**: Remove todos from the list
- **Sequential IDs**: Uses integer IDs starting from 1 instead of UUIDs
- **Error Handling**: Proper validation and error messages

## Requirements

- Python 3.13+
- UV package manager

## Installation

1. Clone the repository
2. Navigate to the `CLI-base-todo` directory
3. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Usage

Run the application using UV:

```bash
uv run python -m src.main
```

The application will present a menu with the following options:

```
=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Mark Complete
5. Mark Incomplete
6. Delete Todo
7. Exit
Choose an option (1-7):
```

### Add Todo
- Enter a title (required)
- Optionally enter a description
- The todo will be assigned the next sequential ID

### View Todos
- Displays all todos with their status (✓ for complete, ○ for incomplete)
- Shows ID, title, and description for each todo

### Update Todo
- Lists all current todos with their IDs and status
- Prompts for the ID of the todo to update
- Allows updating the title and description

### Mark Complete/Incomplete
- Prompts for the todo ID to update
- Changes the completion status accordingly

### Delete Todo
- Prompts for the todo ID to delete
- Removes the todo from the list

## Data Model

The `Todo` class has the following properties:
- `id`: Integer, sequential ID starting from 1
- `title`: String, required title of the todo
- `description`: String (optional), description of the todo
- `completed`: Boolean, completion status (defaults to False)

## Architecture

The application follows a clean architecture pattern with separation of concerns:

- **Models**: `src/models/todo.py` - Defines the Todo data model
- **Services**: `src/services/todo_service.py` - Contains business logic and in-memory storage
- **Interfaces**: `src/interfaces/cli_interface.py` - Handles user interaction
- **Main**: `src/main.py` - Application entry point

## Sequential ID System

The application uses a sequential ID system instead of UUIDs:
- IDs start from 1 and increment with each new todo
- The `TodoService` maintains a `next_id` counter
- IDs are never reused after deletion

## Error Handling

The application provides error codes and descriptions:
- `E400`: Bad request - invalid input format or empty required fields
- `E404`: Not found - requested todo does not exist

## Development

The application is structured to support easy testing and extension. All business logic is contained in the `TodoService` class, making it easy to add new features or modify existing behavior.

To run the test suite:
```bash
uv run python test_functionality.py
```

## Project Structure

```
src/
├── models/
│   └── todo.py          # Todo data model with sequential ID support
├── services/
│   └── todo_service.py  # Business logic with sequential ID management
├── interfaces/
│   └── cli_interface.py # CLI interface with updated functionality
└── main.py              # Application entry point with proper imports
```

## License

MIT