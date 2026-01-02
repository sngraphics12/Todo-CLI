"""Task data model for the Todo application."""


class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier assigned at creation time.
        title: Text description of the task.
        completed: Boolean indicating whether the task is done.
    """

    def __init__(self, id: int, title: str, completed: bool = False) -> None:
        """Initialize a Task.

        Args:
            id: Unique identifier for the task.
            title: Description of the task.
            completed: Completion status, defaults to False.
        """
        self.id = id
        self.title = title
        self.completed = completed

    def __repr__(self) -> str:
        """Return string representation of the Task."""
        return f"Task(id={self.id}, title={self.title!r}, completed={self.completed})"

    def __eq__(self, other: object) -> bool:
        """Check equality based on id, title, and completed status."""
        if not isinstance(other, Task):
            return NotImplemented
        return (self.id == other.id
                and self.title == other.title
                and self.completed == other.completed)
