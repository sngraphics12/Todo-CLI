# CLI Contracts: Todo App - Phase I

**Date**: 2025-12-30
**Feature**: Todo App - Phase I CRUD Operations

## Menu Structure

```
=== Todo App ===
1. Add task
2. List tasks
3. Update task
4. Delete task
5. Mark complete
6. Mark incomplete
7. Exit

Enter choice:
```

## Command Specifications

### CMD-001: Add Task

**Menu Option**: 1
**Command Name**: `add`

#### Input

| Parameter | Type | Required | Validation |
|-----------|------|----------|------------|
| Task title | string | Yes | Non-empty after trimming |

#### Interaction Flow

```
1. User selects "1. Add task"
2. System prompts: "Enter task title: "
3. User enters title (single line)
4. System creates task and displays confirmation
```

#### Output (Success)

```
Task added: [ID] "Buy groceries"
```

#### Output (Error)

```
Error: Task title cannot be empty.
```

---

### CMD-002: List Tasks

**Menu Option**: 2
**Command Name**: `list`

#### Input

None

#### Interaction Flow

```
1. User selects "2. List tasks"
2. System displays all tasks
```

#### Output (Success - Empty)

```
No tasks yet. Add one!
```

#### Output (Success - With Tasks)

```
=== Tasks ===
1. [ ] Buy groceries
2. [x] Call mom
3. [ ] Finish report

3 tasks
```

#### Format Specification

- `[ ]` = incomplete task
- `[x]` = complete task
- Tasks listed in ID order (ascending)
- Task count displayed at end

---

### CMD-003: Update Task

**Menu Option**: 3
**Command Name**: `update`

#### Input

| Parameter | Type | Required | Validation |
|-----------|------|----------|------------|
| Task ID | integer | Yes | Must exist |
| New title | string | Yes | Non-empty after trimming |

#### Interaction Flow

```
1. User selects "3. Update task"
2. System prompts: "Enter task ID: "
3. User enters ID
4. System prompts: "Enter new title: "
5. User enters new title
6. System updates and displays confirmation
```

#### Output (Success)

```
Task 1 updated: "Buy groceries and milk"
```

#### Output (Error - ID Not Found)

```
Error: Task not found: 99
```

#### Output (Error - Empty Title)

```
Error: Task title cannot be empty.
```

---

### CMD-004: Delete Task

**Menu Option**: 4
**Command Name**: `delete`

#### Input

| Parameter | Type | Required | Validation |
|-----------|------|----------|------------|
| Task ID | integer | Yes | Must exist |

#### Interaction Flow

```
1. User selects "4. Delete task"
2. System prompts: "Enter task ID: "
3. User enters ID
4. System deletes and displays confirmation
```

#### Output (Success)

```
Task 3 deleted.
```

#### Output (Error - ID Not Found)

```
Error: Task not found: 99
```

---

### CMD-005: Mark Complete

**Menu Option**: 5
**Command Name**: `complete`

#### Input

| Parameter | Type | Required | Validation |
|-----------|------|----------|------------|
| Task ID | integer | Yes | Must exist and be incomplete |

#### Interaction Flow

```
1. User selects "5. Mark complete"
2. System prompts: "Enter task ID: "
3. User enters ID
4. System updates and displays confirmation
```

#### Output (Success)

```
Task 2 marked as complete.
```

#### Output (Error - ID Not Found)

```
Error: Task not found: 99
```

#### Output (Error - Already Complete)

```
Error: Task 2 is already complete.
```

---

### CMD-006: Mark Incomplete

**Menu Option**: 6
**Command Name**: `incomplete`

#### Input

| Parameter | Type | Required | Validation |
|-----------|------|----------|------------|
| Task ID | integer | Yes | Must exist and be complete |

#### Interaction Flow

```
1. User selects "6. Mark incomplete"
2. System prompts: "Enter task ID: "
3. User enters ID
4. System updates and displays confirmation
```

#### Output (Success)

```
Task 2 marked as incomplete.
```

#### Output (Error - ID Not Found)

```
Error: Task not found: 99
```

#### Output (Error - Already Incomplete)

```
Error: Task 1 is already incomplete.
```

---

### CMD-007: Exit

**Menu Option**: 7
**Command Name**: `exit`

#### Input

None

#### Interaction Flow

```
1. User selects "7. Exit"
2. System displays goodbye message and terminates
```

#### Output

```
Goodbye!
```

## Error Handling

### Invalid Menu Selection

```
Invalid choice. Please enter a number 1-7.
```

### Invalid ID Input (non-integer)

```
Error: Task ID must be a number.
```

### Unexpected Exceptions

```
An error occurred. Please try again.
```

All error messages go to stderr; normal output goes to stdout.

## Session Lifecycle

```
┌─────────────────────────────────────────────────┐
│                    START                         │
└────────────────────┬────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────┐
│              Display Menu                        │
└────────────────────┬────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         ▼                       ▼
   [Valid choice]         [Invalid choice]
         │                       │
         ▼                       ▼
   [Execute command]      [Show error, repeat]
         │                       │
         └───────────┬───────────┘
                     ▼
              [Check for exit]
                     │
         ┌───────────┴───────────┐
         ▼                       ▼
   [Exit command]          [Continue]
         │                       │
         ▼                       ▼
┌─────────────────────────────────────────────────┐
│                     END                          │
└─────────────────────────────────────────────────┘
```
