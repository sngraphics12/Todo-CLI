---

description: "Task list template for feature implementation"
---

# Tasks: Todo App - Phase I CRUD Operations

**Input**: Design documents from `/specs/001-todo-crud/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/, quickstart.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 Create tests/ directory structure with contract/ and unit/ subdirectories
- [X] T003 [P] Add __init__.py files to all src/ packages

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task data class in src/models/task.py with id, title, completed fields
- [X] T005 [P] Create TaskStore service in src/services/task_store.py with add() method
- [X] T006 [P] Create TaskStore.get() method in src/services/task_store.py
- [X] T007 [P] Create TaskStore.list_all() method in src/services/task_store.py
- [X] T008 [P] Create TaskStore.update_title() method in src/services/task_store.py
- [X] T009 [P] Create TaskStore.delete() method in src/services/task_store.py
- [X] T010 [P] Create TaskStore.mark_complete() method in src/services/task_store.py
- [X] T011 [P] Create TaskStore.mark_incomplete() method in src/services/task_store.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create tasks with unique IDs and titles

**Independent Test**: Can be fully tested by creating a task and verifying it appears in the task list with a unique ID and default incomplete status.

### Implementation for User Story 1

- [X] T012 [US1] Implement add_task command in src/cli/commands.py (calls TaskStore.add)
- [X] T013 [US1] Add input validation for empty titles in src/cli/commands.py
- [X] T014 [US1] Create success/failure output formatting in src/cli/commands.py

**Checkpoint**: User Story 1 complete - users can add tasks

---

## Phase 4: User Story 2 - List All Tasks (Priority: P1)

**Goal**: Users can view all tasks with their IDs, titles, and completion statuses

**Independent Test**: Can be fully tested by adding multiple tasks and verifying all tasks are displayed with their IDs, titles, and completion statuses.

### Implementation for User Story 2

- [X] T015 [US2] Implement list_tasks command in src/cli/commands.py (calls TaskStore.list_all)
- [X] T016 [US2] Create task formatting for display (ID, status icon, title) in src/cli/commands.py
- [X] T017 [US2] Handle empty list case with "No tasks yet" message in src/cli/commands.py
- [X] T018 [US2] Add task count summary in src/cli/commands.py

**Checkpoint**: User Story 2 complete - users can list tasks

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle task completion status

**Independent Test**: Can be fully tested by creating tasks, marking them complete/incomplete, and verifying the status change is reflected in the task list.

### Implementation for User Story 3

- [X] T019 [US3] Implement mark_complete command in src/cli/commands.py (calls TaskStore.mark_complete)
- [X] T020 [US3] Implement mark_incomplete command in src/cli/commands.py (calls TaskStore.mark_incomplete)
- [X] T021 [US3] Add validation for already-complete/incomplete tasks in src/cli/commands.py
- [X] T022 [US3] Add validation for non-existent task IDs in src/cli/commands.py

**Checkpoint**: User Story 3 complete - users can toggle task status

---

## Phase 6: User Story 4 - Update Task Title (Priority: P2)

**Goal**: Users can modify task titles while preserving the task ID

**Independent Test**: Can be fully tested by creating a task, updating its title, and verifying the new title is displayed while the task ID remains the same.

### Implementation for User Story 4

- [X] T023 [US4] Implement update_task command in src/cli/commands.py (calls TaskStore.update_title)
- [X] T024 [US4] Add input validation for empty new titles in src/cli/commands.py
- [X] T025 [US4] Add validation for non-existent task IDs in src/cli/commands.py

**Checkpoint**: User Story 4 complete - users can update task titles

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Users can remove tasks by ID

**Independent Test**: Can be fully tested by creating multiple tasks, deleting one, and verifying it no longer appears in the task list while others remain.

### Implementation for User Story 5

- [X] T026 [US5] Implement delete_task command in src/cli/commands.py (calls TaskStore.delete)
- [X] T027 [US5] Add validation for non-existent task IDs in src/cli/commands.py

**Checkpoint**: User Story 5 complete - users can delete tasks

---

## Phase 8: Integration & Main Application

**Purpose**: Connect CLI menu to commands and provide entry point

- [X] T028 Create main menu display and input handling in src/cli/menu.py
- [X] T029 Create menu command routing logic in src/cli/menu.py
- [X] T030 Add invalid menu choice handling in src/cli/menu.py
- [X] T031 Create application entry point in src/main.py
- [X] T032 Add exit command handler in src/cli/menu.py

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T033 [P] Verify all error messages go to stderr (use sys.stderr)
- [X] T034 [P] Verify all normal output goes to stdout
- [X] T035 [P] Add consistent error message formatting across all commands
- [X] T036 [P] Add input validation for non-integer task IDs
- [X] T037 Run quickstart.md validation sequence to verify all features work
- [X] T038 Test edge cases: whitespace-only titles, very long titles

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2)
- **Integration (Phase 8)**: Depends on all user stories being complete
- **Polish (Phase 9)**: Depends on Integration completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services
- Services before CLI commands
- Core implementation before error handling
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# These tasks can run in parallel:
Task T012: Implement add_task command in src/cli/commands.py
Task T013: Add input validation for empty titles in src/cli/commands.py
Task T014: Create success/failure output formatting in src/cli/commands.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Tasks)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Add Integration + Polish → Final release
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Tasks)
   - Developer B: User Story 2 (List Tasks)
   - Developer C: User Story 3 (Mark Complete/Incomplete)
3. Stories complete and integrate independently

---

## Task Summary

| Phase | Description | Task Count | Blocking |
|-------|-------------|------------|----------|
| 1 | Setup | 3 | None |
| 2 | Foundational | 8 | Phase 1 |
| 3 | US1: Add Tasks | 3 | Phase 2 |
| 4 | US2: List Tasks | 4 | Phase 2 |
| 5 | US3: Mark Complete/Incomplete | 4 | Phase 2 |
| 6 | US4: Update Task Title | 3 | Phase 2 |
| 7 | US5: Delete Tasks | 2 | Phase 2 |
| 8 | Integration | 5 | Phases 3-7 |
| 9 | Polish | 6 | Phase 8 |

**Total Tasks**: 38
**Parallel-capable Tasks**: 18 (marked with [P])

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing (if tests requested)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
