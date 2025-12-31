# CLI Todo Application

A simple in-memory command-line todo application built with Python 3.13+.

## Features

- Add, view, update, and delete todo items
- Mark todos as complete/incomplete
- Menu-driven interface
- In-memory storage (no persistence)
- UUID-based identification for todos

## Requirements

- Python 3.13+
- UV package manager (optional, for development)

## Installation

### Using pip:
```bash
pip install -e .
```

### Using UV:
```bash
uv pip install -e .
```

## Usage

After installation, run the application:

```bash
cli-todo
```

Or run directly with Python:

```bash
python -m src.main
```

## Development

To set up the development environment:

1. Clone the repository
2. Install dependencies: `uv sync` or `pip install -e .`
3. Run tests: `pytest`

## Project Structure

```
src/
├── models/
│   └── todo.py          # Todo data model
├── services/
│   └── todo_service.py  # Business logic
├── interfaces/
│   └── cli_interface.py # CLI interface
├── utils/
│   └── errors.py        # Error handling utilities
└── main.py              # Application entry point
```

## License

MIT