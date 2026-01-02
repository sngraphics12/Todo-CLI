"""In-memory task storage service."""

from typing import Optional

from ..models.task import Task


class TaskStoreError(Exception):
    """Base exception for TaskStore errors."""
    pass


class TaskNotFoundError(TaskStoreError):
    """Raised when a task ID is not found."""

    def __init__(self, task_id: int) -> None:
        """Initialize with the missing task ID."""
        super().__init__(f"Task not found: {task_id}")
        self.task_id = task_id


class EmptyTitleError(TaskStoreError):
    """Raised when a task title is empty or whitespace."""
    pass


class TaskStore:
    """In-memory storage for tasks using a dictionary.

    Attributes:
        _tasks: Dictionary mapping task IDs to Task objects.
        _next_id: Next ID to assign to a new task.
    """

    def __init__(self) -> None:
        """Initialize an empty task store."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, title: str) -> Task:
        """Create a new task with the given title.

        Args:
            title: The task description.

        Returns:
            The newly created Task.

        Raises:
            EmptyTitleError: If title is empty or whitespace-only.
        """
        stripped_title = title.strip()
        if not stripped_title:
            raise EmptyTitleError()

        task = Task(id=self._next_id, title=stripped_title, completed=False)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Task:
        """Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task with the given ID.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        return self._tasks[task_id]

    def list_all(self) -> list[Task]:
        """Return all tasks sorted by ID.

        Returns:
            List of all tasks in ID order.
        """
        return [self._tasks[task_id] for task_id in sorted(self._tasks.keys())]

    def update_title(self, task_id: int, new_title: str) -> Task:
        """Update the title of a task.

        Args:
            task_id: The ID of the task to update.
            new_title: The new title for the task.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
            EmptyTitleError: If new_title is empty or whitespace-only.
        """
        stripped_title = new_title.strip()
        if not stripped_title:
            raise EmptyTitleError()

        task = self.get(task_id)
        task.title = stripped_title
        return task

    def delete(self, task_id: int) -> None:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        del self._tasks[task_id]

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get(task_id)
        task.completed = True
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get(task_id)
        task.completed = False
        return task

    def count(self) -> int:
        """Return the total number of tasks.

        Returns:
            Number of tasks in the store.
        """
        return len(self._tasks)
