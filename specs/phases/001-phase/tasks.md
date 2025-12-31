---
description: "Task list for Phase I Todo In-Memory Python Console Application"
---

# Tasks: Phase I - Todo In-Memory Python Console Application

**Input**: Design documents from `/specs/phases/001-phase/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan with src/ directory
- [x] T002 Initialize Python project with requirements.txt for Python 3.13+ dependencies
- [x] T003 [P] Create src/models/, src/services/, src/interfaces/ directories
- [x] T004 [P] Create tests/unit/, tests/integration/ directories

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T005 Create base Todo model in src/models/todo.py with UUID, title, description, completed attributes
- [x] T006 [P] Create TodoService in src/services/todo_service.py with in-memory storage dictionary
- [x] T007 Create CLI interface base structure in src/interfaces/cli_interface.py
- [x] T008 Create main application entry point in src/main.py with basic menu structure
- [x] T009 Set up error handling utilities for error codes with descriptions

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add New Todo (Priority: P1) 🎯 MVP

**Goal**: User can add a new todo with a title and see it appear in the list with a unique ID and incomplete status

**Independent Test**: User selects option 1 (Add Todo), enters title and optional description, sees new todo with UUID and incomplete status

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Unit test for Todo model creation with UUID in tests/unit/models/test_todo.py
- [ ] T011 [P] [US1] Unit test for TodoService.add_todo method in tests/unit/services/test_todo_service.py

### Implementation for User Story 1

- [ ] T012 [P] [US1] Implement Todo model with UUID generation in src/models/todo.py
- [ ] T013 [US1] Implement TodoService.add_todo method in src/services/todo_service.py
- [ ] T014 [US1] Implement CLI add todo functionality in src/interfaces/cli_interface.py
- [ ] T015 [US1] Integrate add todo flow in src/main.py menu option 1
- [ ] T016 [US1] Add validation for required title field in src/services/todo_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View All Todos (Priority: P2)

**Goal**: User can view all todos and see each item's ID, title, and completion status clearly displayed

**Independent Test**: User selects option 2 (View Todos), sees formatted list with ID, title, and status indicator, or "No todos found" message

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T017 [P] [US2] Unit test for TodoService.get_all_todos method in tests/unit/services/test_todo_service.py
- [ ] T018 [P] [US2] Integration test for viewing todos in tests/integration/test_cli.py

### Implementation for User Story 2

- [ ] T019 [P] [US2] Implement TodoService.get_all_todos method in src/services/todo_service.py
- [ ] T020 [US2] Implement CLI view todos functionality in src/interfaces/cli_interface.py
- [ ] T021 [US2] Integrate view todos flow in src/main.py menu option 2
- [ ] T022 [US2] Add "No todos found" message handling when list is empty in src/interfaces/cli_interface.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Update Todo (Priority: P3)

**Goal**: User can update an existing todo's title or description by providing the ID and new information

**Independent Test**: User selects option 3 (Update Todo), enters valid UUID and new title/description, sees updated information preserved

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T023 [P] [US3] Unit test for TodoService.update_todo method in tests/unit/services/test_todo_service.py

### Implementation for User Story 3

- [ ] T024 [P] [US3] Implement TodoService.update_todo method in src/services/todo_service.py
- [ ] T025 [US3] Implement CLI update todo functionality in src/interfaces/cli_interface.py
- [ ] T026 [US3] Integrate update todo flow in src/main.py menu option 3
- [ ] T027 [US3] Add validation for UUID format in src/services/todo_service.py

**Checkpoint**: User Stories 1, 2, AND 3 should all work independently

---
## Phase 6: User Story 4 - Mark Todo Complete/Incomplete (Priority: P4)

**Goal**: User can mark a todo as complete or incomplete by providing its ID

**Independent Test**: User selects option 4 or 5 (Mark Complete/Incomplete), enters valid UUID, sees status change reflected

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US4] Unit test for TodoService.mark_complete/incomplete methods in tests/unit/services/test_todo_service.py

### Implementation for User Story 4

- [ ] T029 [P] [US4] Implement TodoService.mark_complete method in src/services/todo_service.py
- [ ] T030 [P] [US4] Implement TodoService.mark_incomplete method in src/services/todo_service.py
- [ ] T031 [US4] Implement CLI mark complete/incomplete functionality in src/interfaces/cli_interface.py
- [ ] T032 [US4] Integrate mark complete/incomplete flows in src/main.py menu options 4 and 5

**Checkpoint**: User Stories 1, 2, 3, AND 4 should all work independently

---
## Phase 7: User Story 5 - Delete Todo (Priority: P5)

**Goal**: User can delete a todo by providing its ID, and it no longer appears in the list

**Independent Test**: User selects option 6 (Delete Todo), enters valid UUID, sees todo removed from system

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T033 [P] [US5] Unit test for TodoService.delete_todo method in tests/unit/services/test_todo_service.py

### Implementation for User Story 5

- [ ] T034 [P] [US5] Implement TodoService.delete_todo method in src/services/todo_service.py
- [ ] T035 [US5] Implement CLI delete todo functionality in src/interfaces/cli_interface.py
- [ ] T036 [US5] Integrate delete todo flow in src/main.py menu option 6
- [ ] T037 [US5] Add error handling for non-existent todo IDs in src/services/todo_service.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 8: Error Handling & Validation (Cross-User Story)

**Goal**: Implement consistent error handling for all operations with error codes and descriptions

### Implementation for Error Handling

- [ ] T038 [P] Create error handling utilities in src/utils/errors.py for error codes
- [ ] T039 Update all service methods to return appropriate error codes with descriptions
- [ ] T040 Update CLI interface to format error messages with codes (e.g., "E404: Todo not found")
- [ ] T041 Add input validation for all user inputs across CLI interface
- [ ] T042 Implement validation for empty titles when required in src/services/todo_service.py

---
## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T043 [P] Documentation updates in README.md with setup and execution instructions
- [ ] T044 Code cleanup and refactoring across all modules
- [ ] T045 [P] Add help text and clear user prompts in src/interfaces/cli_interface.py
- [ ] T046 [P] Additional unit tests in tests/unit/ to achieve 90%+ coverage
- [ ] T047 Final integration testing and bug fixes
- [ ] T048 Update main.py with complete menu flow and exit functionality

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Error Handling (Phase 8)**: Depends on basic user story implementations
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before interfaces
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Todo model creation with UUID in tests/unit/models/test_todo.py"
Task: "Unit test for TodoService.add_todo method in tests/unit/services/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "Implement Todo model with UUID generation in src/models/todo.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Constitution-Compliant Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories
8. All implementation generated via Claude Code (no manual code writing)
9. Generated code clean, readable, and maintainable per constitution

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently
4. All work must comply with constitution: no manual code modifications, all behavior traceable to specs

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence