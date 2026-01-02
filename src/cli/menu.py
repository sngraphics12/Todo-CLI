"""CLI menu and input handling for the Todo application."""

import sys

from .commands import (
    add_task,
    delete_task,
    list_tasks,
    mark_complete,
    mark_incomplete,
    update_task,
)
from ..services.task_store import TaskStore, TaskNotFoundError


MENU = """=== Todo App ===
1. Add task
2. List tasks
3. Update task
4. Delete task
5. Mark complete
6. Mark incomplete
7. Exit

Enter choice: """


def get_valid_choice() -> int:
    """Get a valid menu choice from the user.

    Returns:
        The valid choice number (1-7).
    """
    while True:
        try:
            choice = int(input().strip())
            if 1 <= choice <= 7:
                return choice
            print("Invalid choice. Please enter a number 1-7.", file=sys.stderr)
        except ValueError:
            print("Invalid choice. Please enter a number 1-7.", file=sys.stderr)


def get_task_id(prompt: str) -> int:
    """Get a valid task ID from the user.

    Args:
        prompt: The prompt to display.

    Returns:
        The task ID as an integer.
    """
    while True:
        try:
            task_id = int(input(prompt).strip())
            if task_id > 0:
                return task_id
            print("Task ID must be a positive number.", file=sys.stderr)
        except ValueError:
            print("Error: Task ID must be a number.", file=sys.stderr)


def run_menu() -> None:
    """Run the main menu loop."""
    task_store = TaskStore()

    while True:
        print(MENU)
        choice = get_valid_choice()

        if choice == 1:
            # Add task
            title = input("Enter task title: ").strip()
            result = add_task(task_store, title)
            print(result)

        elif choice == 2:
            # List tasks
            result = list_tasks(task_store)
            print(result)

        elif choice == 3:
            # Update task
            task_id = get_task_id("Enter task ID: ")
            new_title = input("Enter new title: ").strip()
            result = update_task(task_store, task_id, new_title)
            print(result)

        elif choice == 4:
            # Delete task
            task_id = get_task_id("Enter task ID: ")
            result = delete_task(task_store, task_id)
            print(result)

        elif choice == 5:
            # Mark complete
            task_id = get_task_id("Enter task ID: ")
            result = mark_complete(task_store, task_id)
            print(result)

        elif choice == 6:
            # Mark incomplete
            task_id = get_task_id("Enter task ID: ")
            result = mark_incomplete(task_store, task_id)
            print(result)

        elif choice == 7:
            # Exit
            print("Goodbye!")
            break
