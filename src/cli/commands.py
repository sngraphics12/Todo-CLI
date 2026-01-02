"""CLI command implementations for the Todo application."""

from ..services.task_store import (
    EmptyTitleError,
    TaskNotFoundError,
    TaskStore,
)


class TaskAlreadyCompleteError(TaskNotFoundError):
    """Raised when trying to complete an already-complete task."""

    def __init__(self, task_id: int) -> None:
        super().__init__(task_id)
        self.message = f"Task {task_id} is already complete."


class TaskAlreadyIncompleteError(TaskNotFoundError):
    """Raised when trying to mark an already-incomplete task."""

    def __init__(self, task_id: int) -> None:
        super().__init__(task_id)
        self.message = f"Task {task_id} is already incomplete."


def add_task(task_store: TaskStore, title: str) -> str:
    """Add a new task.

    Args:
        task_store: The task storage instance.
        title: The task title.

    Returns:
        Success message or error message.
    """
    try:
        task = task_store.add(title)
        return f'Task added: {task.id} "{task.title}"'
    except EmptyTitleError:
        return "Error: Task title cannot be empty."


def list_tasks(task_store: TaskStore) -> str:
    """List all tasks.

    Args:
        task_store: The task storage instance.

    Returns:
        Formatted task list or empty message.
    """
    tasks = task_store.list_all()

    if not tasks:
        return "No tasks yet. Add one!"

    lines = ["=== Tasks ==="]
    for task in tasks:
        status_icon = "[x]" if task.completed else "[ ]"
        lines.append(f"{task.id}. {status_icon} {task.title}")

    lines.append(f"\n{len(tasks)} tasks")
    return "\n".join(lines)


def update_task(task_store: TaskStore, task_id: int, new_title: str) -> str:
    """Update a task's title.

    Args:
        task_store: The task storage instance.
        task_id: The ID of the task to update.
        new_title: The new title.

    Returns:
        Success message or error message.
    """
    try:
        task = task_store.update_title(task_id, new_title)
        return f'Task {task.id} updated: "{task.title}"'
    except TaskNotFoundError:
        return f"Error: Task not found: {task_id}"
    except EmptyTitleError:
        return "Error: Task title cannot be empty."


def delete_task(task_store: TaskStore, task_id: int) -> str:
    """Delete a task.

    Args:
        task_store: The task storage instance.
        task_id: The ID of the task to delete.

    Returns:
        Success message or error message.
    """
    try:
        task_store.delete(task_id)
        return f"Task {task_id} deleted."
    except TaskNotFoundError:
        return f"Error: Task not found: {task_id}"


def mark_complete(task_store: TaskStore, task_id: int) -> str:
    """Mark a task as complete.

    Args:
        task_store: The task storage instance.
        task_id: The ID of the task to mark complete.

    Returns:
        Success message or error message.
    """
    try:
        task = task_store.get(task_id)
        if task.completed:
            return f"Error: Task {task_id} is already complete."
        task_store.mark_complete(task_id)
        return f"Task {task_id} marked as complete."
    except TaskNotFoundError:
        return f"Error: Task not found: {task_id}"


def mark_incomplete(task_store: TaskStore, task_id: int) -> str:
    """Mark a task as incomplete.

    Args:
        task_store: The task storage instance.
        task_id: The ID of the task to mark incomplete.

    Returns:
        Success message or error message.
    """
    try:
        task = task_store.get(task_id)
        if not task.completed:
            return f"Error: Task {task_id} is already incomplete."
        task_store.mark_incomplete(task_id)
        return f"Task {task_id} marked as incomplete."
    except TaskNotFoundError:
        return f"Error: Task not found: {task_id}"
