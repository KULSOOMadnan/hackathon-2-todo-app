# Implementation Plan: Phase I - Todo In-Memory Python Console Application

**Branch**: `001-phase1-todo-app` | **Date**: 2025-12-31 | **Spec**: specs/phases/001-phase/spec.md
**Input**: Feature specification from `/specs/phases/001-phase/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a menu-based, in-memory todo console application using Python 3.13+. The application will follow clean architecture principles with clear separation of concerns between domain models, business logic, and CLI interface. The system will store all todo items in memory using UUIDs as identifiers and provide menu-driven interaction for all core CRUD operations plus completion toggling.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Built-in Python libraries (uuid, json, sys, os)
**Storage**: In-memory only (no files, databases, or persistence)
**Testing**: pytest for unit and integration tests
**Target Platform**: Linux server environment (WSL 2 for Windows users)
**Project Type**: Single console application
**Performance Goals**: < 5 seconds for all operations
**Constraints**: < 200ms p95 for user interaction, no external dependencies
**Scale/Scope**: Single-user, < 1000 todos in memory

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

1. **Spec-Driven Development**: Every feature must originate from an explicit written specification in `/specs/[feature]/spec.md`
2. **AI-Assisted Implementation**: All implementation must be generated via Claude Code - no manual code writing
3. **Progressive Evolution**: No architectural rewrites during phase transitions
4. **Clear Separation**: Clear separation between governance (constitution), intent (specifications), and implementation
5. **Reusable Intelligence**: Leverage agent skills and subagents where applicable
6. **Specification Traceability**: All system behavior must be traceable to specifications
7. **Constraints**: Manual modification of generated code is prohibited

## Project Structure

### Documentation (this feature)
```text
specs/phases/001-phase/
├── spec.md              # Feature specification
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
```text
src/
├── models/
│   └── todo.py          # Todo data model with UUID, title, description, status
├── services/
│   └── todo_service.py  # Core business logic for CRUD operations and validation
├── interfaces/
│   └── cli_interface.py # Menu-based CLI interface handling user input/output
└── main.py              # Application entry point and main loop

tests/
├── unit/
│   ├── models/
│   ├── services/
│   └── interfaces/
└── integration/
    └── cli_tests.py     # End-to-end tests for CLI interactions
```

**Structure Decision**: Single project with clear separation of concerns following clean architecture principles. Models handle data, services handle business logic, interfaces handle user interaction, and main.py orchestrates the application flow.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

---

## 1. Application Entry & CLI Interaction Flow

### Architecture Sketch
```
[main.py] -> [CLI Interface] -> [Todo Service] -> [Todo Model]
     ↑           ↓                  ↓              ↓
[App Loop] <- [Menu Display] <- [Business Logic] <- [Data]
```

### Responsibilities
- **main.py**: Application entry point, main interaction loop, graceful shutdown
- **CLI Interface**: Menu display, user input processing, error message formatting
- **Todo Service**: Business logic validation, data operations, error handling
- **Todo Model**: Data validation, representation, and state management

### Data Flow
1. Application starts and displays main menu
2. User selects operation (1-6) and provides input
3. CLI interface validates input format and forwards to service
4. Todo service processes operation and returns result
5. CLI interface formats and displays result to user
6. Return to main menu for next operation

## 2. In-Memory Data Model and State Management

### Data Structure
- **Storage**: Dictionary with UUID strings as keys and Todo objects as values
- **Access Pattern**: Direct key-value lookup for O(1) retrieval
- **State Management**: Single global instance (singleton pattern) within application lifetime

### Todo Model
- **id**: UUID string (auto-generated using Python's uuid4())
- **title**: Non-empty string (required)
- **description**: Optional string (can be empty)
- **completed**: Boolean (default False)

### Implementation Approach
- Use Python's built-in `uuid` module for UUID generation
- Store todos in a class attribute within the TodoService
- Implement proper data validation in the model constructor

## 3. Core Todo Operations (CRUD + Completion Toggle)

### Available Operations
1. **Add Todo**: Create new todo with UUID, title, optional description, completed=False
2. **View Todos**: List all todos with ID, title, and completion status
3. **Update Todo**: Modify existing todo's title or description by UUID
4. **Delete Todo**: Remove todo by UUID
5. **Mark Complete**: Set completed=True for todo by UUID
6. **Mark Incomplete**: Set completed=False for todo by UUID

### Operation Flow
- Each operation follows the same pattern: validate input → find todo → perform action → return result
- Use UUID for all identification to ensure uniqueness
- Return appropriate success/error messages based on operation outcome

## 4. Input Validation and Error Handling

### Validation Strategy
- **UUID Format**: Validate that provided IDs are valid UUIDs
- **Required Fields**: Ensure title is not empty when adding/updating
- **Range Validation**: Ensure menu selection is within valid range
- **Type Validation**: Ensure numeric inputs are properly formatted

### Error Handling Approach
- **Error Codes**: Use structured error codes with descriptions (e.g., "E404: Todo not found")
- **Graceful Degradation**: Return to main menu after error, don't crash application
- **Input Sanitization**: Handle invalid input without application failure
- **Specific Error Messages**: Provide clear feedback about what went wrong

### Error Scenarios
- Invalid UUID format
- Non-existent todo ID
- Empty title when required
- Invalid menu selection
- Malformed input

## 5. User Feedback and Output Formatting

### Menu Structure
```
=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Mark Incomplete
7. Exit
Choose an option (1-7):
```

### Output Formats
- **View Todos**: Display as numbered list with ID, title, and status indicator
- **Success Messages**: Clear confirmation of completed action
- **Error Messages**: Error code followed by description
- **Empty State**: "No todos found" message

### User Experience Considerations
- Clear prompts and instructions
- Consistent formatting across all operations
- Return to main menu after each operation
- Clear error messages that guide user to correct action

## 6. Application Lifecycle (Startup → Interaction Loop → Exit)

### Startup Process
1. Initialize TodoService with empty in-memory storage
2. Display welcome message and main menu
3. Enter interaction loop

### Interaction Loop
1. Display menu options
2. Wait for user input
3. Process selected option
4. Execute corresponding operation
5. Display result
6. Return to step 1 (unless exit selected)

### Shutdown Process
1. User selects "Exit" option
2. Display goodbye message
3. Cleanly terminate application

## Decisions Documented

### CLI Interaction Style
- **Options**: Menu-driven vs command-driven
- **Selected**: Menu-driven (as specified in clarification)
- **Tradeoffs**: More user-friendly for beginners, but slightly more verbose for power users
- **Justification**: Aligns with user specification and provides clear guidance for all operations

### Todo ID Generation Strategy
- **Options**: Sequential integers vs UUIDs vs timestamps
- **Selected**: UUIDs (as specified in clarification)
- **Tradeoffs**: More complex to remember than integers, but guarantees uniqueness
- **Justification**: Provides globally unique identifiers without collision risk

### Data Structure for In-Memory Storage
- **Options**: Dictionary vs List vs Custom class
- **Selected**: Dictionary with UUID keys and Todo objects as values
- **Tradeoffs**: Slight memory overhead vs O(1) lookup performance
- **Justification**: Enables fast retrieval by ID and maintains data integrity

### Error Handling Approach
- **Options**: Simple messages vs error codes with descriptions vs exception-based
- **Selected**: Error codes with descriptions (as specified in clarification)
- **Tradeoffs**: More verbose than simple messages, but more informative
- **Justification**: Provides clear, structured feedback that can be parsed if needed

### File/Module Organization Strategy
- **Options**: Single file vs modular approach vs package structure
- **Selected**: Modular approach with clear separation of concerns
- **Tradeoffs**: More files to manage vs better maintainability and testability
- **Justification**: Follows clean architecture principles and enables independent testing

## Testing & Validation Strategy

### Acceptance Checks for Core Features

#### Add Task
- **Validation**: User can add a todo with title and optional description
- **Expected**: New todo appears in list with generated UUID and incomplete status
- **Edge Cases**: Empty title should be rejected, duplicate titles allowed

#### View Task List
- **Validation**: User can see all todos with ID, title, and status
- **Expected**: Formatted list displayed, or "No todos found" message
- **Edge Cases**: Empty list behavior as specified

#### Update Task
- **Validation**: User can modify existing todo's title or description
- **Expected**: Todo updated while other properties remain unchanged
- **Edge Cases**: Invalid ID should return error message

#### Delete Task
- **Validation**: User can remove a todo by ID
- **Expected**: Todo removed from list, no longer appears in view
- **Edge Cases**: Invalid ID should return error message

#### Mark Complete/Incomplete
- **Validation**: User can toggle completion status of a todo
- **Expected**: Status changed while other properties remain unchanged
- **Edge Cases**: Invalid ID should return error message

### Validation Behavior for Specific Cases

#### Empty Task List
- **Validation**: When no todos exist, "No todos found" message displayed and return to menu
- **Expected**: User-friendly message, no error state

#### Invalid User Input
- **Validation**: Malformed input handled gracefully with error codes
- **Expected**: Error message displayed, return to menu, no application crash

#### Non-Existent Task IDs
- **Validation**: Operations on invalid IDs return appropriate error messages
- **Expected**: Error code with description, return to menu

### Reviewer Verification Steps

1. **Application Launch**: Verify app starts and displays main menu
2. **Add Operation**: Add a todo and verify it appears in the list
3. **View Operation**: Verify all todos display with correct format
4. **Update Operation**: Update a todo and verify changes persist
5. **Delete Operation**: Delete a todo and verify it's removed
6. **Toggle Operations**: Mark todos as complete/incomplete and verify status changes
7. **Error Handling**: Attempt operations with invalid IDs and verify error messages
8. **Empty State**: Verify "No todos found" behavior
9. **Exit Function**: Verify clean application shutdown
10. **UUID Validation**: Confirm UUIDs are used as identifiers