# Data Model: Todo App - Phase I

**Date**: 2025-12-30
**Feature**: Todo App - Phase I CRUD Operations

## Entities

### Task

Represents a single todo item stored in memory.

#### Fields

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | int | Required, Immutable | Unique identifier assigned at creation |
| `title` | str | Required, Non-empty after trimming | Text description of the task |
| `completed` | bool | Required, Default: False | Completion status |

#### Validation Rules

1. **ID Validation**:
   - Must be a positive integer
   - Must exist in the task store
   - Immutable after assignment

2. **Title Validation**:
   - Must be a non-empty string
   - Whitespace is trimmed before validation
   - Empty or whitespace-only titles are rejected

3. **Completion Status**:
   - Boolean value (True or False)
   - Toggled via explicit user commands

#### State Transitions

```
      ┌────────────────────────────────────────┐
      │                                        │
      ▼                                        │
[incomplete] ────── complete ───────► [complete]
      ▲                                     │
      │                                     │
      └────── incomplete ◄──────────────────┘
```

#### Operations by User Story

| Operation | FR Reference | Input | Output |
|-----------|--------------|-------|--------|
| Create | FR-001, FR-002 | title (str) | Task with ID |
| Read | FR-004 | None | List of all Tasks |
| Update Title | FR-007 | id (int), new_title (str) | Updated Task |
| Delete | FR-008 | id (int) | None (task removed) |
| Mark Complete | FR-005 | id (int) | Updated Task |
| Mark Incomplete | FR-006 | id (int) | Updated Task |

#### Data Store Structure

```
TaskStore
├── _tasks: dict[int, Task]
│   └── Keys: task IDs (1, 2, 3, ...)
│   └── Values: Task objects
└── _next_id: int
    └── Next ID to assign (starts at 1)
```

#### Storage Operations

| Method | Complexity | Description |
|--------|------------|-------------|
| `add(title)` | O(1) | Create new task with next available ID |
| `get(id)` | O(1) | Retrieve task by ID |
| `list_all()` | O(n) | Return all tasks |
| `update_title(id, title)` | O(1) | Update task title |
| `delete(id)` | O(1) | Remove task by ID |
| `mark_complete(id)` | O(1) | Set completed=True |
| `mark_incomplete(id)` | O(1) | Set completed=False |

#### Error Conditions

| Condition | Error Type | Message |
|-----------|------------|---------|
| Task ID not found | ValueError | "Task not found: {id}" |
| Empty title | ValueError | "Task title cannot be empty" |
| Invalid ID type | TypeError | "Task ID must be an integer" |

## Key Invariants

1. All task IDs in `_tasks` are unique
2. No task ID is reassigned after deletion
3. `_next_id` is always greater than any existing ID
4. All tasks have non-empty titles after trimming
