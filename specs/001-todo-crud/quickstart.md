# Quickstart: Todo App - Phase I

**Date**: 2025-12-30
**Feature**: Todo App - Phase I CRUD Operations

## Prerequisites

- Python 3.13 or higher
- No external dependencies (standard library only)

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd todo-phase1

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Verify Python version
python --version  # Should show 3.13.x
```

## Running the Application

```bash
python -m src.main
```

Or from the repository root:

```bash
python src/main.py
```

## User Guide

### Main Menu

When you start the application, you'll see:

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

### Adding a Task

1. Enter `1` to select "Add task"
2. When prompted, type your task title
3. Press Enter to confirm

Example:
```
Enter task title: Buy groceries
Task added: 1 "Buy groceries"
```

### Listing Tasks

1. Enter `2` to select "List tasks"
2. All tasks will display with their status

Example:
```
=== Tasks ===
1. [ ] Buy groceries
2. [x] Call mom

2 tasks
```

### Updating a Task

1. Enter `3` to select "Update task"
2. Enter the task ID you want to update
3. Enter the new title

Example:
```
Enter task ID: 1
Enter new title: Buy groceries and milk
Task 1 updated: "Buy groceries and milk"
```

### Deleting a Task

1. Enter `4` to select "Delete task"
2. Enter the task ID to delete

Example:
```
Enter task ID: 1
Task 1 deleted.
```

### Marking Complete

1. Enter `5` to select "Mark complete"
2. Enter the task ID

Example:
```
Enter task ID: 1
Task 1 marked as complete.
```

### Marking Incomplete

1. Enter `6` to select "Mark incomplete"
2. Enter the task ID

Example:
```
Enter task ID: 2
Task 2 marked as incomplete.
```

### Exiting

1. Enter `7` to select "Exit"
2. The application closes

## Common Operations

### Check Task Status

Use "List tasks" (option 2) to see all tasks and their completion status:
- `[ ]` = incomplete
- `[x]` = complete

### Complete Multiple Tasks

Repeat the "Mark complete" operation for each task you want to mark done.

### Clear All Tasks

Delete tasks one by one using "Delete task" (option 4). There is no bulk delete in Phase I.

## Error Messages

| Message | Meaning | Solution |
|---------|---------|----------|
| "Task not found: X" | Task ID X doesn't exist | Use "List tasks" to see valid IDs |
| "Task title cannot be empty" | Title was empty or whitespace | Enter a non-empty title |
| "Task ID must be a number" | Non-numeric ID entered | Enter a number |
| "Task X is already complete" | Trying to complete an already-complete task | Choose a different task |
| "Invalid choice" | Menu number outside 1-7 | Enter a number 1-7 |

## Testing Your Installation

Try this sequence to verify the application works:

```text
1. Add task "First task"
2. Add task "Second task"
3. List tasks (should show 2 tasks)
4. Mark task 1 complete
5. List tasks (task 1 should show [x])
6. Delete task 2
7. List tasks (should show only task 1)
8. Exit
```

If all steps work correctly, your installation is successful.

## Project Structure

```
src/
├── main.py           # Application entry point
├── cli/
│   ├── menu.py       # Command menu and routing
│   └── commands.py   # CLI command implementations
├── models/
│   └── task.py       # Task data class
└── services/
    └── task_store.py # In-memory task storage
```

## Next Steps

1. Review the [Specification](spec.md) for full requirements
2. Review the [Implementation Plan](plan.md) for architecture
3. Review the [Data Model](data-model.md) for entity details
4. Review the [CLI Contracts](contracts/cli-commands.md) for interface details
5. Generate implementation tasks: `/sp.tasks`
