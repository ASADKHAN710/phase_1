---
description: "Task list for Phase I – In-Memory Python Console Todo App implementation"
---

# Tasks: Phase I – In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-in-memory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as specified in the functional requirements and success criteria.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/todo_app/
- [x] T002 Initialize Python 3.13+ project with pyproject.toml
- [x] T003 [P] Create directory structure: src/todo_app/models/, src/todo_app/services/, src/todo_app/cli/
- [x] T004 [P] Create __init__.py files in all directories
- [x] T005 Create basic README.md with project description

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create Task data model in src/todo_app/models/task.py
- [x] T007 Create TodoService with in-memory storage in src/todo_app/services/todo_service.py
- [x] T008 Create basic console interface structure in src/todo_app/cli/console_app.py
- [x] T009 Create main entry point in src/todo_app/main.py
- [x] T010 [P] Configure pytest testing framework with conftest.py
- [x] T011 Create base test files for unit and integration tests

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Implement core functionality to add new tasks and view all tasks with their status and index numbers.

**Independent Test**: Can be fully tested by adding multiple tasks and viewing them to confirm they are stored and displayed correctly, delivering the basic value of a todo list.

### Tests for User Story 1 (OPTIONAL - included per requirements) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T012 [P] [US1] Create Task model unit tests in tests/unit/test_task.py
- [x] T013 [P] [US1] Create TodoService add_task unit tests in tests/unit/test_todo_service.py
- [x] T014 [P] [US1] Create TodoService view_tasks unit tests in tests/unit/test_todo_service.py
- [x] T015 [US1] Create integration test for add/view flow in tests/integration/test_console_flow.py

### Implementation for User Story 1

- [x] T016 [P] [US1] Implement Task class with id, description, and completed attributes in src/todo_app/models/task.py
- [x] T017 [US1] Implement TodoService.add_task method in src/todo_app/services/todo_service.py
- [x] T018 [US1] Implement TodoService.get_all_tasks method in src/todo_app/services/todo_service.py
- [x] T019 [US1] Implement console command parsing for 'add' and 'view' in src/todo_app/cli/console_app.py
- [x] T020 [US1] Implement console output formatting for task list in src/todo_app/cli/console_app.py
- [x] T021 [US1] Integrate add/view functionality with main application loop in src/todo_app/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Implement functionality to update existing task descriptions and delete tasks by specifying the task index.

**Independent Test**: Can be tested by adding tasks, then updating or deleting them to confirm the changes persist in the current session.

### Tests for User Story 2 (OPTIONAL - included per requirements) ⚠️

- [x] T022 [P] [US2] Create TodoService update_task unit tests in tests/unit/test_todo_service.py
- [x] T023 [P] [US2] Create TodoService delete_task unit tests in tests/unit/test_todo_service.py
- [x] T024 [US2] Create integration test for update/delete flow in tests/integration/test_console_flow.py

### Implementation for User Story 2

- [x] T025 [US2] Implement TodoService.update_task method in src/todo_app/services/todo_service.py
- [x] T026 [US2] Implement TodoService.delete_task method in src/todo_app/services/todo_service.py
- [x] T027 [US2] Implement console command parsing for 'update' and 'delete' in src/todo_app/cli/console_app.py
- [x] T028 [US2] Integrate update/delete functionality with main application loop in src/todo_app/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks as Completed (Priority: P3)

**Goal**: Implement functionality to mark tasks as completed by specifying the task index.

**Independent Test**: Can be tested by adding tasks, marking them as completed, and viewing the list to confirm the completion status is properly reflected.

### Tests for User Story 3 (OPTIONAL - included per requirements) ⚠️

- [x] T029 [P] [US3] Create TodoService complete_task unit tests in tests/unit/test_todo_service.py
- [x] T030 [US3] Create integration test for complete task flow in tests/integration/test_console_flow.py

### Implementation for User Story 3

- [x] T031 [US3] Implement TodoService.mark_task_completed method in src/todo_app/services/todo_service.py
- [x] T032 [US3] Implement console command parsing for 'complete' in src/todo_app/cli/console_app.py
- [x] T033 [US3] Update task display formatting to show completion status in src/todo_app/cli/console_app.py
- [x] T034 [US3] Integrate complete functionality with main application loop in src/todo_app/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Error Handling and Validation (Cross-cutting concerns)

**Goal**: Implement validation and error handling for all operations to ensure the application handles invalid inputs gracefully.

**Independent Test**: Application should handle edge cases like invalid commands, invalid indices, empty descriptions, and missing parameters without crashing.

- [x] T035 [P] Implement input validation in Task model in src/todo_app/models/task.py
- [x] T036 [P] Implement validation in TodoService methods in src/todo_app/services/todo_service.py
- [x] T037 [P] Add error handling for invalid commands in src/todo_app/cli/console_app.py
- [x] T038 [P] Add error handling for invalid task indices in src/todo_app/cli/console_app.py
- [x] T039 [P] Add error handling for empty descriptions in src/todo_app/cli/console_app.py
- [x] T040 [P] Create comprehensive error handling tests in tests/unit/test_todo_service.py
- [x] T041 [P] Create edge case tests in tests/integration/test_console_flow.py

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T042 [P] Add comprehensive docstrings to all classes and methods
- [x] T043 [P] Update README.md with usage instructions from quickstart.md
- [x] T044 Code cleanup and refactoring based on implementation
- [x] T045 [P] Additional unit tests for edge cases in tests/unit/
- [x] T046 Run all tests and validate functionality per quickstart.md
- [x] T047 Create help command functionality in src/todo_app/cli/console_app.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Error Handling (Phase 6)**: Can start after foundational phase but should integrate with user stories
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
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
Task: "Create Task model unit tests in tests/unit/test_task.py"
Task: "Create TodoService add_task unit tests in tests/unit/test_todo_service.py"
Task: "Create TodoService view_tasks unit tests in tests/unit/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "Implement Task class with id, description, and completed attributes in src/todo_app/models/task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence